"""O pacote de distribuição não adota caminhos do perfil local."""
import contextlib
import io
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import verify_archive as verifier


class PortableTests(unittest.TestCase):
    args = ["nota.md", "--author-dir", "ana-luz", "--no-extras"]

    def reject(self, *options):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
            verifier.parse_args(self.args + list(options))
        self.assertEqual(raised.exception.code, 2)

    def test_explicit_roots(self):
        for options in ([], ["--vault", "/cofre"], ["--archive-root", "/volume"]):
            self.reject(*options)

    def test_reject_ambiguous_roots(self):
        for root in ("", "/", "relativa", "/volume/.."):
            self.reject("--vault", root, "--archive-root", "/volume")
            self.reject("--vault", "/cofre", "--archive-root", root)

    def test_explicit_arguments_preserved(self):
        args = verifier.parse_args(self.args + ["--vault", "/cofre", "--archive-root", "/volume"])
        self.assertEqual((args.vault, args.archive_root), ("/cofre", "/volume"))

    def test_mount_offline_direct_and_nested(self):
        for path in ("/Volumes/Drive", "/Volumes/Drive/News", "/volumes/Drive/News"):
            with self.subTest(path=path), patch.object(Path, "is_mount", autospec=True, return_value=False) as mount:
                self.assertFalse(verifier.mounted_archive(Path(path)))
                mount.assert_called_once_with(Path(*Path(path).parts[:3]))

    def test_mounted_subfolder(self):
        with patch.object(Path, "is_mount", autospec=True, return_value=True) as mount:
            self.assertTrue(verifier.mounted_archive(Path("/Volumes/Drive/News/Year")))
            mount.assert_called_once_with(Path("/Volumes/Drive"))

    def test_unreadable_mount(self):
        with patch.object(Path, "is_mount", side_effect=OSError):
            self.assertFalse(verifier.mounted_archive(Path("/Volumes/Drive/News")))

    def test_mount_container_and_local_root(self):
        with patch.object(Path, "is_mount", side_effect=AssertionError):
            self.assertFalse(verifier.mounted_archive(Path("/Volumes")))
            self.assertTrue(verifier.mounted_archive(Path("/local/test")))
