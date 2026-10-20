"""Synthetic catalog fixtures: no host skills, user files or cleanup operations."""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("catalog_validator", Path(__file__).resolve().parents[1] / "scripts/validate.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class CatalogValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "catalog"
        self.skill = self.root / "skills/example"
        self.skill.mkdir(parents=True)
        self.entry = {"slug": "example", "kind": "skill", "path": "skills/example", "version": "1.0.0", "description": "Synthetic skill", "license": "PENDING", "compatibility": {"codex": {"status": "not-tested", "evidence": "Synthetic fixture only"}}}
        self.catalog = {"schema_version": 1, "repository": "https://example.org/catalog", "resources": [self.entry]}
        self.write_catalog()
        (self.skill / "README.md").write_text("# Example\n[Skill](SKILL.md)\n")
        (self.skill / "VERSION").write_text("1.0.0\n")
        (self.skill / "SKILL.md").write_text('---\nname: example\nmetadata:\n  version: "1.0.0"\ndescription: Synthetic skill\n---\n# Example\n')

    def write_catalog(self):
        (self.root / "catalog.json").write_text(json.dumps(self.catalog))

    def assert_rejected(self, fragment, publication=False):
        errors = MODULE.validate(self.root, publication=publication)
        self.assertTrue(any(fragment in error for error in errors), errors)

    def test_development_accepts_pending(self):
        self.assertEqual(MODULE.validate(self.root), [])

    def test_publication_requires_license_file_and_decision(self):
        self.assert_rejected("LICENSE", publication=True)
        (self.root / "LICENSE").write_text("Synthetic license fixture, not legal approval")
        self.assert_rejected("decided license", publication=True)
        self.entry["license"] = "MIT"
        self.write_catalog()
        self.assertEqual(MODULE.validate(self.root, publication=True), [])
        (self.root / "LICENSE").write_text("  ")
        self.assert_rejected("nonempty LICENSE", publication=True)

    def test_missing_license_rejected(self):
        del self.entry["license"]
        self.write_catalog()
        self.assert_rejected("Missing license", publication=True)

    def test_catalog_shapes_fail_without_crashing(self):
        cases = [(value, "Catalog must be an object") for value in ([], None, 3)]
        cases += [({"schema_version": True, "resources": []}, "Unsupported catalog schema_version"), ({"resources": 1}, "resources must be a list"), ({"resources": [None]}, "Resource must be an object")]
        for value, expected in cases:
            with self.subTest(value=value):
                self.catalog = value
                self.write_catalog()
                self.assert_rejected(expected)

    def test_invalid_json(self):
        (self.root / "catalog.json").write_text("{")
        self.assert_rejected("Invalid catalog JSON")

    def test_wrong_field_types(self):
        messages = {"slug": "Invalid resource slug", "kind": "Invalid resource kind", "path": "outside expected scope", "version": "Invalid version", "description": "Missing description", "license": "Missing license", "compatibility": "Missing compatibility evidence"}
        for field, expected in messages.items():
            with self.subTest(field=field):
                old = self.entry[field]
                self.entry[field] = []
                self.write_catalog()
                self.assert_rejected(expected)
                self.entry[field] = old

    def test_compatibility_types_and_empty_evidence(self):
        for info in ([], {"status": [], "evidence": "x"}, {"status": "not-tested", "evidence": []}, {"status": "not-tested", "evidence": " "}):
            self.entry["compatibility"] = {"codex": info}
            self.write_catalog()
            self.assert_rejected("Invalid compatibility")

    def test_duplicate_slug(self):
        self.catalog["resources"].append(self.entry.copy())
        self.write_catalog()
        self.assert_rejected("Duplicate slug")

    def test_required_files(self):
        for filename in ("README.md", "VERSION", "SKILL.md"):
            path = self.skill / filename
            content = path.read_text()
            path.unlink()
            self.assert_rejected(f"Cannot read skills/example/{filename}")
            path.write_text(content)

    def test_versions_must_agree(self):
        self.entry["version"] = "1.2.0"
        self.write_catalog()
        self.assert_rejected("VERSION mismatch")
        self.assert_rejected("Metadata version mismatch")

    def test_resource_paths_cannot_escape_or_use_aliases(self):
        for path in ("../outside", str(self.skill), "skills/../skills/example"):
            self.entry["path"] = path
            self.write_catalog()
            self.assert_rejected("outside expected scope")

    def test_symlink_file_rejected_before_read(self):
        external = Path(self.temp.name) / "external"
        external.write_bytes(b"\xff")
        readme = self.skill / "README.md"
        readme.unlink()
        readme.symlink_to(external)
        self.assert_rejected("Unsafe path")

    def test_symlink_directory_rejected(self):
        external = Path(self.temp.name) / "external"
        external.mkdir()
        (self.root / "alias").symlink_to(external, target_is_directory=True)
        self.assert_rejected("Unsafe path")

    def test_markdown_links_cannot_escape(self):
        for link in ("../../../external", "%2e%2e/%2e%2e/%2e%2e/external", "/tmp/external"):
            (self.skill / "README.md").write_text(f"[escape]({link})")
            self.assert_rejected("Unsafe local link")

    def test_broken_local_link(self):
        (self.skill / "README.md").write_text("[missing](missing.md)")
        self.assert_rejected("Broken local link")

    def test_supported_frontmatter_and_duplicates(self):
        path = self.skill / "SKILL.md"
        original = path.read_text()
        path.write_text(original.replace("metadata:", "name: example\nmetadata:"))
        self.assert_rejected("Duplicate frontmatter key")
        path.write_text(original.replace("description: Synthetic skill", "description: >\n  Synthetic skill"))
        self.assert_rejected("Unsupported")

    def test_unreadable_utf8_is_diagnostic(self):
        (self.skill / "README.md").write_bytes(b"\xff")
        self.assert_rejected("UnicodeDecodeError")

    def test_private_operational_files(self):
        for name in (".env", ".env.local", ".deletion_log", "capture.log", "capture." + "jsonl", "backup.zip", "backup.tar.gz", "cert.pem", "private.key", "BACKUP.ZIP"):
            with self.subTest(name=name):
                file = self.root / name
                file.write_text("SYNTHETIC_FIXTURE=1")
                self.assert_rejected(f"Private operational file: {name}")
                file.unlink()

    def test_private_references_in_all_supported_text_types(self):
        # Build synthetic references at runtime: no scanner exemption for tests.
        references = ["/" + "Users/example", "/" + "Users/example/file", "/" + "home/example", "events" + ".jsonl"]
        for suffix in (".md", ".mmd", ".json", ".yaml", ".yml", ".py", ".txt", ".sh", ".toml", ".csv", ".html", ""):
            for reference in references:
                with self.subTest(suffix=suffix, reference=reference):
                    file = self.root / ("fixture" + suffix)
                    file.write_text(reference)
                    self.assert_rejected(f"Private path or recording reference: {file.name}")
                    file.unlink()

    def test_env_example_is_scanned_but_generic_install_paths_allowed(self):
        file = self.root / ".env.example"
        file.write_text("EXAMPLE=placeholder\n# Install ~/.agents/skills or ~/projects\n")
        self.assertEqual(MODULE.validate(self.root), [])
        file.write_text("# " + "/" + "Users/example")
        self.assert_rejected("Private path or recording reference: .env.example")

    def test_plain_frontmatter_invalid_indicators_and_types(self):
        path = self.skill / "SKILL.md"
        original = path.read_text()
        for value in ("@bad", "`bad", "%bad", "- bad", "? bad", "bad:", "123", "1.5", "1e3", "True", "FALSE ", "yes", "NULL", "0x10", ".Inf", "2026-09-30", "12:30", "'bad'quote'"):
            with self.subTest(value=value):
                path.write_text(original.replace("description: Synthetic skill", "description: " + value))
                self.assert_rejected("Unsupported or empty frontmatter scalar: example/description")

    def test_metadata_requires_string_scalars(self):
        path = self.skill / "SKILL.md"
        path.write_text(path.read_text().replace('  version: "1.0.0"', '  version: "1.0.0"\n  author: 123'))
        self.assert_rejected("Unsupported or empty frontmatter scalar: example/author")

    def test_quoted_strings_keep_valid_indicator_and_type_text(self):
        path = self.skill / "SKILL.md"
        original = path.read_text()
        for value in ('"123"', "'True'", '"@text"', "'it''s text'"):
            path.write_text(original.replace("description: Synthetic skill", "description: " + value))
            self.assertEqual(MODULE.validate(self.root), [])

    def test_local_links_require_exact_filename_and_directory_case(self):
        (self.skill / "Docs").mkdir()
        (self.skill / "Docs/Guide.md").write_text("Synthetic")
        readme = self.skill / "README.md"
        for link in ("skill.md", "docs/Guide.md", "Docs/guide.md", "Docs/%67uide.md"):
            readme.write_text(f"[wrong]({link})")
            self.assert_rejected(f"Broken local link: skills/example/README.md -> {link}")
        readme.write_text("[correct](Docs/Guide.md) [parent](Docs/../SKILL.md)")
        self.assertEqual(MODULE.validate(self.root), [])

    def test_frontmatter_specification_length_limits(self):
        path = self.skill / "SKILL.md"
        original = path.read_text()
        for value, limit, message in (("description", 1024, "Skill description exceeds 1024"), ("compatibility", 500, "Skill compatibility must be text of 1-500")):
            valid = original.replace("description: Synthetic skill", "description: " + "x" * limit) if value == "description" else original.replace("\n---\n#", "\ncompatibility: " + "x" * limit + "\n---\n#")
            path.write_text(valid)
            self.assertEqual(MODULE.validate(self.root), [])
            path.write_text(valid.replace("x" * limit, "x" * (limit + 1)))
            self.assert_rejected(message)

    def test_skill_name_length_limit(self):
        for length in (64, 65):
            slug = "s" * length
            target = self.root / "skills" / slug
            self.skill.rename(target)
            self.skill = target
            self.entry.update(slug=slug, path="skills/" + slug)
            self.write_catalog()
            path = self.skill / "SKILL.md"
            text = path.read_text()
            text = MODULE.re.sub(r"name: .*", "name: " + slug, text)
            path.write_text(text)
            if length == 64:
                self.assertEqual(MODULE.validate(self.root), [])
            else:
                self.assert_rejected("Skill name exceeds 64 characters")

    def test_uncatalogued_skill(self):
        other = self.root / "skills/other"
        other.mkdir()
        (other / "SKILL.md").write_text("Synthetic")
        self.assert_rejected("Uncatalogued skill")


if __name__ == "__main__":
    unittest.main()
