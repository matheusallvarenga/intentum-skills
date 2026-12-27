"""O pacote de distribuição não adota caminhos do perfil local."""
import contextlib
import io
import sys
import unittest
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
