"""Ensaio em diretórios sintéticos. Nenhum cliente externo é chamado."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_installation as diag


class InstallationTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve() / "unit"
        for name in diag.FILES:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("synthetic")

    def run_probe(self, missing=()):
        with patch.object(diag.shutil, "which", side_effect=lambda key: None if key in missing else key), \
                patch.object(diag.importlib.util, "find_spec", return_value=True):
            return diag.inspect_installation(self.root)

    def test_optional_collector_and_private_paths(self):
        r = self.run_probe(["yt-dlp"])
        self.assertEqual(r["estado"], "pre_requisitos_detectados")
        self.assertFalse(r["coletor_opcional_detectado"])
        self.assertNotIn(str(self.root), json.dumps(r))
        self.assertEqual(r["testes"], "nao_executados")
        self.assertEqual(r["descoberta_nativa"], "nao_avaliada")

    def test_missing_pdf_tool(self):
        self.assertEqual(self.run_probe(["pdfinfo"])["estado"], "pendente")

    def test_blocked_tests(self):
        original = Path.read_bytes
        def read(path):
            if path.parent.name == "tests":
                raise PermissionError()
            return original(path)
        with patch.object(Path, "read_bytes", read):
            r = self.run_probe()
        self.assertEqual(r["estado"], "pendente")
        self.assertEqual(r["arquivos_indisponiveis"]["tests/test_video.py"], "PermissionError")
        self.assertIn("SKILL.md", r["sha256"])

    def test_external_reference_rejected(self):
        path = self.root / "SKILL.md"
        outside = self.root.parent / "outside"
        path.rename(outside)
        path.symlink_to(outside)
        r = self.run_probe()
        self.assertNotIn("SKILL.md", r["sha256"])
        self.assertEqual(r["estado"], "pendente")
