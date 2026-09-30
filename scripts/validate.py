#!/usr/bin/env python3
"""Validate the public catalog without executing skills or external tools."""

import json
import re
import sys
from pathlib import Path


def validate(root):
    errors = []
    try:
        catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"Cannot read catalog: {exc}"]
    if catalog.get("schema_version") != 1:
        errors.append("Unsupported catalog schema_version")
    entries = catalog.get("resources")
    if not isinstance(entries, list):
        return errors + ["resources must be a list"]
    slugs = set()
    for entry in entries:
        if not isinstance(entry, dict):
            errors.append("Resource must be an object")
            continue
        slug = entry.get("slug", "")
        if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            errors.append("Invalid resource slug")
            continue
        if slug in slugs:
            errors.append(f"Duplicate slug: {slug}")
        slugs.add(slug)
        kind = entry.get("kind")
        if kind not in ("skill", "plugin"):
            errors.append(f"Invalid resource kind: {slug}")
            continue
        relative = entry.get("path")
        if not isinstance(relative, str):
            errors.append(f"Missing resource path: {slug}")
            continue
        folder = (root / relative).resolve()
        expected = root / ("skills" if kind == "skill" else "plugins") / slug
        if folder != expected.resolve() or not folder.is_relative_to(root.resolve()):
            errors.append(f"Resource path outside expected scope: {slug}")
            continue
        required = ["README.md", "VERSION"] + (["SKILL.md"] if kind == "skill" else [])
        for name in required:
            if not (folder / name).is_file():
                errors.append(f"Missing {relative}/{name}")
        version = entry.get("version", "")
        if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
            errors.append(f"Invalid version: {slug}")
        if (folder / "VERSION").is_file() and (folder / "VERSION").read_text().strip() != version:
            errors.append(f"VERSION mismatch: {slug}")
        if kind == "skill" and (folder / "SKILL.md").is_file():
            skill = (folder / "SKILL.md").read_text(encoding="utf-8")
            front = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
            if not front:
                errors.append(f"Missing skill frontmatter: {slug}")
            else:
                header = front.group(1)
                if not re.search(r"^name:\s*" + re.escape(slug) + r"\s*$", header, re.M):
                    errors.append(f"Skill name mismatch: {slug}")
                if not re.search(r"^description:\s*\S", header, re.M):
                    errors.append(f"Missing description: {slug}")
                if not re.search(r'^  version:\s*"' + re.escape(version) + r'"\s*$', header, re.M):
                    errors.append(f"Metadata version mismatch: {slug}")
        compatibility = entry.get("compatibility")
        if not isinstance(compatibility, dict) or not compatibility:
            errors.append(f"Missing compatibility evidence: {slug}")
        else:
            for host, info in compatibility.items():
                if not isinstance(info, dict) or info.get("status") not in {
                    "not-tested", "structural-only", "manual-verified", "automated-verified"
                } or not info.get("evidence"):
                    errors.append(f"Invalid compatibility: {slug}/{host}")
    for folder in (root / "skills").iterdir():
        if folder.is_dir() and (folder / "SKILL.md").is_file() and folder.name not in slugs:
            errors.append(f"Uncatalogued skill: {folder.name}")
    for file in root.rglob("*"):
        if not file.is_file() or ".git" in file.relative_to(root).parts:
            continue
        relative = file.relative_to(root)
        if file.name == ".DS_Store" or "__pycache__" in relative.parts:
            continue
        if (file.name.startswith(".env") and file.name != ".env.example") or file.name == ".deletion_log":
            errors.append(f"Private operational file: {relative}")
        if file.suffix not in (".md", ".mmd", ".json", ".yaml", ".yml", ".py"):
            continue
        text = file.read_text(encoding="utf-8")
        if file.suffix != ".py" and re.search(r"/Users/[^/\s]+/|/home/[^/\s]+/|events\.jsonl", text):
            errors.append(f"Private path or recording reference: {relative}")
        if file.suffix == ".md":
            # Ignore code examples; this checker verifies file targets, not generated anchors.
            prose = re.sub(r"```.*?```", "", text, flags=re.S)
            for link in re.findall(r"\]\(([^)]+)\)", prose):
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", link) or link.startswith("#"):
                    continue
                target = link.split("#")[0].strip("<>")
                if target and not (file.parent / target).exists():
                    errors.append(f"Broken local link: {relative} -> {link}")
    return errors


if __name__ == "__main__":
    findings = validate(Path(__file__).resolve().parents[1])
    for finding in findings:
        print(f"ERROR: {finding}")
    print(f"Catalog validation: {'FAIL' if findings else 'PASS'}")
    sys.exit(bool(findings))
