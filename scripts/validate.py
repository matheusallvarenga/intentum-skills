#!/usr/bin/env python3
"""Validate catalog structure; deliberately not a general YAML or agent validator."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
VERSION = r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)"
STATUSES = {"not-tested", "structural-only", "manual-verified", "automated-verified"}
TEXT_SUFFIXES = {".md", ".mmd", ".json", ".yaml", ".yml", ".py", ".txt", ".sh", ".toml", ".csv", ".html"}
OPERATIONAL_SUFFIXES = (".log", ".jsonl", ".zip", ".tar.gz", ".pem", ".key")
PRIVATE_REFERENCE = re.compile(r"/(?:Users|home)/[A-Za-z0-9_][A-Za-z0-9_.-]*(?=/|\s|$|[\"'`)\]])|events\.jsonl")


def exact_case_exists(path):
    """Check directory entry spelling even on case-insensitive filesystems."""
    current = Path(path.anchor)
    try:
        for part in path.parts[1:]:
            if part == "..":
                current = current.parent
                continue
            if part not in {entry.name for entry in current.iterdir()}:
                return False
            current = current / part
        return current.exists()
    except OSError:
        return False


def plain_string(value):
    """Restrict plain scalars to unambiguous text, not YAML implicit types."""
    if not value or value[0] in "@`%#?:,-" or value.endswith(":"):
        return False
    if re.search(r"[\[\]{}&*!|>\"']|: |\s#", value):
        return False
    if value.lower() in {"null", "true", "false", "yes", "no", "on", "off", "~", ".nan", ".inf", "+.inf", "-.inf"}:
        return False
    # Numeric and date-like values must be quoted; versions such as 1.1.0 remain text.
    if re.fullmatch(r"[+-]?(?:\d[\d_]*(?:\.[\d_]*)?|\.[\d_]+)(?:[eE][+-]?\d+)?", value):
        return False
    if re.match(r"^[+-]?0[xob][0-9a-fA-F_]+$|^\d{4}-\d\d-\d\d(?:$|[Tt ])|^\d+(?::\d+)+(?:\.\d+)?$", value):
        return False
    return True


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def safe_path(root, path):
    """Refuse symlinks before opening any catalog-controlled path."""
    try:
        parts = path.relative_to(root).parts
        current = root
        for part in parts:
            current = current / part
            if current.is_symlink():
                return False
        path.resolve().relative_to(root)
        return True
    except (ValueError, OSError, RuntimeError):
        return False


def read_text(root, path, errors):
    if not safe_path(root, path):
        errors.append(f"Unsafe path: {path.relative_to(root)}")
        return None
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        errors.append(f"Cannot read {path.relative_to(root)}: {type(exc).__name__}")
        return None


def frontmatter(text, errors, slug):
    """Accept the catalog's small mapping subset, refusing other YAML syntax."""
    match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not match:
        errors.append(f"Missing skill frontmatter: {slug}")
        return {}
    data = {}
    metadata = False
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        item = re.fullmatch(r"(  )?([a-z][a-z0-9-]*):(?: (.*))?", line)
        if not item:
            errors.append(f"Unsupported frontmatter syntax: {slug}")
            continue
        indent, key, value = item.groups()
        if not indent:
            metadata = key == "metadata" and value is None
            if metadata:
                value = {}
        elif not metadata:
            errors.append(f"Unexpected frontmatter indentation: {slug}")
            continue
        target = data.setdefault("metadata", {}) if indent else data
        if not isinstance(target, dict):
            errors.append(f"Invalid metadata mapping: {slug}")
            continue
        if key in target:
            errors.append(f"Duplicate frontmatter key: {slug}/{key}")
            continue
        if isinstance(value, str):
            value = value.rstrip()
            if value.startswith('"'):
                try:
                    value = json.loads(value)
                except ValueError:
                    value = None
            elif value.startswith("'"):
                value = value[1:-1].replace("''", "'") if re.fullmatch(r"'(?:[^']|'')*'", value) else None
            elif not plain_string(value):
                value = None
        if not isinstance(value, dict) and not nonempty(value):
            errors.append(f"Unsupported or empty frontmatter scalar: {slug}/{key}")
        target[key] = value
    return data


def validate(root, publication=False):
    root = Path(root).resolve()
    errors = []
    raw = read_text(root, root / "catalog.json", errors)
    if raw is None:
        return errors
    try:
        catalog = json.loads(raw)
    except ValueError:
        return errors + ["Invalid catalog JSON"]
    if not isinstance(catalog, dict):
        return errors + ["Catalog must be an object"]
    if type(catalog.get("schema_version")) is not int or catalog["schema_version"] != 1:
        errors.append("Unsupported catalog schema_version")
    if not nonempty(catalog.get("repository")):
        errors.append("Missing repository")
    entries = catalog.get("resources")
    if not isinstance(entries, list):
        return errors + ["resources must be a list"]
    if publication:
        license_text = read_text(root, root / "LICENSE", errors)
        if license_text is not None and not license_text.strip():
            errors.append("Publication requires nonempty LICENSE")
    slugs = set()
    for entry in entries:
        if not isinstance(entry, dict):
            errors.append("Resource must be an object")
            continue
        slug = entry.get("slug")
        if not isinstance(slug, str) or not re.fullmatch(SLUG, slug):
            errors.append("Invalid resource slug")
            continue
        if slug in slugs:
            errors.append(f"Duplicate slug: {slug}")
        slugs.add(slug)
        kind = entry.get("kind")
        if kind not in ("skill", "plugin"):
            errors.append(f"Invalid resource kind: {slug}")
            continue
        if not nonempty(entry.get("description")):
            errors.append(f"Missing description: {slug}")
        license_id = entry.get("license")
        if not nonempty(license_id):
            errors.append(f"Missing license: {slug}")
        elif publication and license_id.strip().upper() in {"PENDING", "UNKNOWN", "UNLICENSED", "TBD", "NONE"}:
            errors.append(f"Publication requires decided license: {slug}")
        relative = entry.get("path")
        expected = f"{'skills' if kind == 'skill' else 'plugins'}/{slug}"
        if relative != expected:
            errors.append(f"Resource path outside expected scope: {slug}")
            continue
        folder = root / relative
        if not safe_path(root, folder):
            errors.append(f"Unsafe resource path: {slug}")
            continue
        contents = {}
        required = ["README.md", "VERSION"] + (["SKILL.md"] if kind == "skill" else [])
        for name in required:
            contents[name] = read_text(root, folder / name, errors)
        version = entry.get("version")
        if not isinstance(version, str) or not re.fullmatch(VERSION, version):
            errors.append(f"Invalid version: {slug}")
        if contents["VERSION"] is not None and contents["VERSION"].strip() != version:
            errors.append(f"VERSION mismatch: {slug}")
        if kind == "skill" and contents["SKILL.md"] is not None:
            header = frontmatter(contents["SKILL.md"], errors, slug)
            if header.get("name") != slug:
                errors.append(f"Skill name mismatch: {slug}")
            if len(slug) > 64:
                errors.append(f"Skill name exceeds 64 characters: {slug}")
            if not nonempty(header.get("description")):
                errors.append(f"Missing skill description: {slug}")
            elif len(header["description"]) > 1024:
                errors.append(f"Skill description exceeds 1024 characters: {slug}")
            if "compatibility" in header and (not nonempty(header["compatibility"]) or len(header["compatibility"]) > 500):
                errors.append(f"Skill compatibility must be text of 1-500 characters: {slug}")
            metadata = header.get("metadata")
            if not isinstance(metadata, dict) or metadata.get("version") != version:
                errors.append(f"Metadata version mismatch: {slug}")
        compatibility = entry.get("compatibility")
        if not isinstance(compatibility, dict) or not compatibility:
            errors.append(f"Missing compatibility evidence: {slug}")
        else:
            for host, info in compatibility.items():
                if not re.fullmatch(SLUG, host) or not isinstance(info, dict):
                    errors.append(f"Invalid compatibility: {slug}/{host}")
                elif not isinstance(info.get("status"), str) or info["status"] not in STATUSES or not nonempty(info.get("evidence")):
                    errors.append(f"Invalid compatibility: {slug}/{host}")
    skills = root / "skills"
    if skills.is_dir() and safe_path(root, skills):
        for folder in skills.iterdir():
            if safe_path(root, folder) and folder.is_dir() and (folder / "SKILL.md").is_file() and folder.name not in slugs:
                errors.append(f"Uncatalogued skill: {folder.name}")
    for file in root.rglob("*"):
        relative = file.relative_to(root)
        if ".git" in relative.parts or "__pycache__" in relative.parts or file.name == ".DS_Store":
            continue
        if not safe_path(root, file):
            errors.append(f"Unsafe path: {relative}")
            continue
        if not file.is_file():
            continue
        if (file.name.startswith(".env") and file.name != ".env.example") or file.name == ".deletion_log" or file.name.lower().endswith(OPERATIONAL_SUFFIXES):
            errors.append(f"Private operational file: {relative}")
            continue
        if file.suffix.lower() not in TEXT_SUFFIXES and file.suffix and file.name != ".env.example":
            continue
        text = read_text(root, file, errors)
        if text is None:
            continue
        if PRIVATE_REFERENCE.search(text):
            errors.append(f"Private path or recording reference: {relative}")
        if file.suffix == ".md":
            prose = re.sub(r"```.*?```", "", text, flags=re.S)
            for link in re.findall(r"\]\(([^)]+)\)", prose):
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", link) or link.startswith("#"):
                    continue
                target = unquote(link.split("#")[0].strip("<>"))
                path = file.parent / target
                if target and (Path(target).is_absolute() or not safe_path(root, path)):
                    errors.append(f"Unsafe local link: {relative} -> {link}")
                elif target and not exact_case_exists(path):
                    errors.append(f"Broken local link: {relative} -> {link}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publication", action="store_true", help="Also require decided resource licenses and root LICENSE; does not publish")
    args = parser.parse_args()
    findings = validate(Path(__file__).resolve().parents[1], publication=args.publication)
    for finding in findings:
        print(f"ERROR: {finding}")
    print(f"Catalog validation: {'FAIL' if findings else 'PASS'}")
    sys.exit(bool(findings))
