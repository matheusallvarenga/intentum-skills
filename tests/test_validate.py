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
        for value in ([], None, 3, {"schema_version": True, "resources": []}, {"resources": 1}, {"resources": [None]}):
            with self.subTest(value=value):
                self.catalog = value
                self.write_catalog()
                self.assertTrue(MODULE.validate(self.root))

    def test_invalid_json(self):
        (self.root / "catalog.json").write_text("{")
        self.assert_rejected("Invalid catalog JSON")

    def test_wrong_field_types(self):
        for field in ("slug", "kind", "path", "version", "description", "license", "compatibility"):
            with self.subTest(field=field):
                old = self.entry[field]
                self.entry[field] = []
                self.write_catalog()
                self.assertTrue(MODULE.validate(self.root))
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
        (self.root / ".env").write_text("SYNTHETIC_FIXTURE=1")
        self.assert_rejected("Private operational file")

    def test_uncatalogued_skill(self):
        other = self.root / "skills/other"
        other.mkdir()
        (other / "SKILL.md").write_text("Synthetic")
        self.assert_rejected("Uncatalogued skill")


if __name__ == "__main__":
    unittest.main()
