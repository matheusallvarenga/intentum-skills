"""Casos fictícios. Somente os testes criam arquivos, fora do acervo."""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_archive.py"
sys.path.insert(0, str(SCRIPT.parent))
import verify_archive as v

TITLE = "Maré: leitura #2"
URL = "https://example.org/p/mare"
STEM = "04Dez26-mare-leitura-2-newsletter"
NOTE = """---
tags:
  - type/newsletter
  - origin/hybrid
  - status/draft
  - context/learning
title: "Maré: leitura #2"
description: Uma edição de teste
created: 2026-12-26
updated: 2026-12-26 02:05
type: [newsletter]
status: [draft]
author: ["Ana Luz"]
source: ["https://example.org/p/mare"]
related:
links:
aliases:
---
# Maré: leitura #2
*Uma edição de teste*

*Autor:* Ana Luz
*Link da Newsletter:* https://example.org/p/mare
*Publicação:* 2026-12-04

## Key Ideas
Síntese de IA — observar o mar (seção Ondas).
## What I Take From It

## Content
### Ondas
A cada seis horas, a linha da água se desloca.
"""


def pdf(url=URL, article="Ondas A cada seis horas a linha da agua se desloca"):
    stream = (
        "BT /F1 12 Tf 30 740 Td (" + url + ") Tj 0 -25 Td (2026-12-04) Tj 0 -25 Td (" + article + ") Tj ET"
    ).encode()
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream",
    ]
    data = b"%PDF-1.4\n"
    offsets = []
    for i, obj in enumerate(objects, 1):
        offsets.append(len(data))
        data += b"%d 0 obj\n" % i + obj + b"\nendobj\n"
    start = len(data)
    data += b"xref\n0 6\n0000000000 65535 f \n"
    data += b"".join(b"%010d 00000 n \n" % x for x in offsets)
    return (
        data + b"trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % start
    )


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="newsletter-v1-fixture-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.vault = self.root / "cofre"
        self.volume = self.root / "volume"
        self.author = self.volume / "ana-luz"
        self.author.mkdir(parents=True)
        self.note = self.vault / "persons/ana-luz/cartas" / (STEM + ".md")
        self.note.parent.mkdir(parents=True)
        self.note.write_text(NOTE)
        self.pdf = self.author / (STEM + ".pdf")
        self.pdf.write_bytes(pdf())
        res = self.vault / "80_Resources"
        (res / "_templates").mkdir(parents=True)
        self.template = res / "_templates/newsletter.md"
        self.template.write_text(NOTE.replace("origin/hybrid", "origin/third-party"))
        self.tags = res / "tag-system.md"
        self.tags.write_text(
            "\n".join(
                "| #" + x + " | regra |"
                for x in (
                    "type/newsletter",
                    "status/draft",
                    "status/done",
                    "origin/third-party",
                    "origin/hybrid",
                    "context/learning",
                )
            )
        )
        self.opts = [
            str(self.note),
            "--vault",
            str(self.vault),
            "--archive-root",
            str(self.volume),
            "--author-dir",
            "ana-luz",
        ]

    def run_check(self, *args):
        return v.verify(v.parse_args(self.opts + list(args)))

    def check_issue(self, code, *args):
        r = self.run_check(*args)
        self.assertIn(code, r["pendencias"], r)
        self.assertNotEqual(r["estado"], "completo")

    def snapshot(self):
        return [
            (
                str(p),
                p.stat().st_mtime_ns,
                hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else "",
            )
            for p in sorted(self.root.rglob("*"))
        ]

    def test_cli_read_only_and_confirmation(self):
        before = self.snapshot()

        def cli(*args):
            p = subprocess.run(
                [sys.executable, "-B", str(SCRIPT), *self.opts, "--no-extras", *args],
                check=False,
                capture_output=True,
                text=True,
            )
            return p.returncode, json.loads(p.stdout)

        code, r = cli()
        self.assertEqual((code, r["estado"]), (1, "revisao"), r)
        self.assertEqual(r["pdf"]["paginas"], 1)
        code, confirmed = cli("--confirm", r["recibo"])
        self.assertEqual((code, confirmed["estado"]), (0, "completo"), confirmed)
        self.assertEqual(self.snapshot(), before)

    def test_header_only_pdf_cannot_be_confirmed(self):
        self.pdf.write_bytes(pdf(article=""))
        report = self.run_check("--no-extras")
        self.assertTrue(report["pdf"]["fonte_confere"])
        self.assertTrue(report["pdf"]["data_confere"])
        self.assertEqual(list(report["pendencias"]), ["V16"])
        self.check_issue("V16", "--no-extras", "--confirm", report["recibo"])

    def test_missing_ending(self):
        self.note.write_text(NOTE + "Esta conclusão importante deveria aparecer na página final.")
        self.check_issue("V16", "--no-extras")

    def test_missing_middle(self):
        seq = ["word%d" % i for i in range(250)]
        result = v.editorial_match(" ".join(seq), " ".join(seq[:60] + seq[80:]))
        self.assertFalse(result["compativel"])
        self.assertGreater(result["cobertura"], .85)

    def test_repeated_passage(self):
        part = "A vida no campo tem seus encantos e desafios. "
        self.assertFalse(v.editorial_match(part * 10, part)["compativel"])

    def test_footer_phrase_before_true_story(self):
        seq = " ".join("word%d" % i for i in range(150))
        story = seq + " apenas no rodape"
        result = v.editorial_match("apenas no rodape " + seq, story)
        self.assertGreater(result["cobertura"], .97)
        self.assertTrue(result["compativel"])

    def test_clipped_note(self):
        excerpt = "O vento chegou durante a madrugada de segunda feira"
        self.assertFalse(v.editorial_match(excerpt, excerpt + " segue" * 190)["compativel"])

    def test_layout_and_accents(self):
        report = v.editorial_match("## Content\nA [água](https://example.org) é cristalina e doce",
                                   "A AGUA e crista-\nlina e doce.")
        self.assertTrue(report["compativel"], report)

    def test_short_text_uncertain(self):
        self.assertFalse(v.editorial_match("Oi mundo", "oi mundo")["compativel"])

    def test_literal_image_examples(self):
        for example in ("~~~md\n![fake](local)\n~~~~", "   \x60\x60\x60\n![x](a)\n   \x60\x60\x60",
                        "\x60![a](b)\x60", "> ~~~\n> ![x](a)\n> ~~~",
                        "<!-- ![a](b) -->", "    ![a](b)", "<pre>![x](a)</pre>"):
            with self.subTest(example=example):
                self.note.write_text(NOTE + example)
                self.assertEqual(self.run_check("--no-extras")["estado"], "revisao")

    def test_real_image_after_fence(self):
        self.note.write_text(NOTE + "~~~\ntexto\n~~~\n![a](https://example.org/foto)")
        self.check_issue("V11", "--no-extras")

    def test_html_image(self):
        self.note.write_text(NOTE + '<img src="https://example.org/foto">')
        self.check_issue("V11", "--no-extras")

    def test_changed_after_review(self):
        old = self.run_check("--no-extras")["recibo"]
        self.note.write_text(NOTE + "Novo trecho\n")
        self.check_issue("V14", "--no-extras", "--confirm", old)

    def test_missing_yaml(self):
        self.note.write_text("# Maré\n" + URL)
        self.check_issue("V02")

    def test_schema(self):
        for a, b, key in [
            ("2026-12-26\n", '"2026-12-26"\n', "V02"),
            ("02:05", "29:99", "V02"),
            ("aliases:", "aliases:\naliases:", "V02"),
            ("aliases:", "publish-date: 2026-01-01\naliases:", "V02"),
            ("context/learning", "context/not-real", "V03"),
            ("status: [draft]", "status: [done]", "V04"),
            ("2026-12-04", "2026-12-05", "V05"),
            ("## Content", "## Conteúdo", "V06"),
            ("origin/hybrid", "origin/third-party", "V04"),
            ('["Ana Luz"]', "[]", "V07"),
            ("## Key Ideas", "## Key Ideas\n[[Fantasma]]", "V08"),
        ]:
            with self.subTest(a=a, b=b):
                self.note.write_text(NOTE.replace(a, b))
                self.check_issue(key)

    def test_original(self):
        self.note.write_text(
            NOTE.replace("origin/hybrid", "origin/third-party").replace(
                "Síntese de IA — observar o mar (seção Ondas).", ""
            )
        )
        self.assertEqual(self.run_check("--no-extras")["estado"], "revisao")

    def test_ambiguous(self):
        self.note.write_text(NOTE.replace("related:", 'related: ["[[Ensaio]]"]'))
        (self.note.parent / "Ensaio.md").write_text("a")
        (self.vault / "Ensaio.md").write_text("b")
        self.check_issue("V08")

    def test_duplicate_url_and_different_title(self):
        (self.note.parent / "outro.md").write_text(
            NOTE.replace(TITLE, "Outra chamada").replace(URL, URL + "?utm_source=mail")
        )
        self.check_issue("V13")

    def test_related_url_is_not_duplicate(self):
        (self.note.parent / "outra-newsletter.md").write_text(
            "# Outra\n*Link da Newsletter:* https://example.org/p/b\nVeja " + URL
        )
        self.assertNotIn("V13", self.run_check()["pendencias"])

    def test_pdf(self):
        self.pdf.write_bytes(b"%PDF-x")
        self.check_issue("V09")
        self.pdf.write_bytes(pdf(URL + "-outra"))
        self.check_issue("V10")
        self.pdf.write_bytes(pdf())
        self.note.write_text(NOTE + "![ondas](https://example.org/foto.png)\n")
        self.check_issue("V11")

    def test_offline(self):
        self.opts[self.opts.index("--archive-root") + 1] = str(
            self.root / "desconectado"
        )
        self.check_issue("V15")

    def test_selection_required(self):
        self.check_issue("V12")

    def test_resume(self):
        d = self.author / STEM
        d.mkdir()
        self.pdf.rename(d / self.pdf.name)
        self.check_issue("V12", "--extra", "ficha.txt")
        (d / "ficha.txt").write_text("ficha")
        first = self.run_check("--extra", "ficha.txt")
        self.assertEqual(first["estado"], "revisao", first)
        (d / "ficha.txt").write_text("ficha alterada")
        self.check_issue("V14", "--extra", "ficha.txt", "--confirm", first["recibo"])
        self.check_issue("V12", "--extra", "../escapar")
        (d / "atalho").symlink_to(self.note)
        self.check_issue("V12", "--extra", "atalho")
        self.pdf.write_bytes(pdf())
        self.check_issue("V13", "--extra", "ficha.txt")

    def test_template_drift(self):
        self.template.write_text(
            self.template.read_text().replace("aliases:", "outro:")
        )
        self.check_issue("V02")

    def test_missing_tools(self):
        with patch.object(v.shutil, "which", return_value=None):
            self.check_issue("V09")

    def test_invalid_note_path(self):
        self.opts[0] = str(self.root / "alheio.md")
        self.check_issue("V01")

    def test_empty_and_missing(self):
        self.note.write_text("")
        self.check_issue("V01")
        self.note.rename(self.root / "movida.md")
        self.check_issue("V01")

    def test_legacy_has_real_heading(self):
        self.note.write_text(NOTE.split("---\n")[-1])
        r = self.run_check()
        self.assertIn("V02", r["pendencias"])
        self.assertFalse(
            any("Título visível" in problem for problem in r["pendencias"]["V06"])
        )

    def test_extra_is_not_main_pdf(self):
        d = self.author / STEM
        d.mkdir()
        self.pdf.rename(d / self.pdf.name)
        self.check_issue("V12", "--extra", self.pdf.name)
        (d / "foto.png").write_text("Acesso negado")
        self.check_issue("V12", "--extra", "foto.png")

    def test_corrupt_zip(self):
        d = self.author / STEM
        d.mkdir()
        self.pdf.rename(d / self.pdf.name)
        (d / "exemplo.zip").write_bytes(b"PK\x03\x04invalido")
        self.check_issue("V12", "--extra", "exemplo.zip")

    def test_date_not_print_header(self):
        self.pdf.write_bytes(pdf().replace(b"2026-12-04", b"2026-12-14"))
        self.check_issue("V10", "--no-extras")

    def test_wrong_published_month(self):
        self.note.write_text(NOTE.replace("2026-12-04", "2026-13-04"))
        self.check_issue("V05", "--no-extras")

    def test_detect_concurrent_change(self):
        orig = v.pdf_info

        def mutate(*args):
            self.note.write_text(NOTE + "Mudança de outra sessão\n")
            return orig(*args)

        with patch.object(v, "pdf_info", side_effect=mutate):
            self.check_issue("V14", "--no-extras")

    def test_ambiguous_yaml(self):
        for key in ["aliases: &x [*x]", "aliases: {a: b}", "aliases: 2026-01-01"]:
            self.note.write_text(NOTE.replace("aliases:", key))
            self.check_issue("V02")

    def test_nondefault_folder(self):
        self.opts[-1] = "../ana-luz"
        self.check_issue("V15")

    def test_bad_wikilink(self):
        self.note.write_text(NOTE + "[[NaoFechado\n")
        self.check_issue("V08")

    def test_receipt_not_reusable_after_path_change(self):
        d = self.author / STEM
        d.mkdir()
        r = self.run_check("--no-extras")
        self.pdf.rename(d / self.pdf.name)
        self.check_issue("V14", "--no-extras", "--confirm", r["recibo"])

    def test_header_scope(self):
        for bad in [
            NOTE.replace("*Autor:* Ana Luz", "*Autor:* Outra"),
            NOTE.replace("*Link da Newsletter:* " + URL, "") + "\nFonte: " + URL,
        ]:
            self.note.write_text(bad)
            self.check_issue("V07", "--no-extras")

    def test_partial_does_not_grant_acceptance(self):
        with patch.object(v.shutil, "which", return_value=None):
            r = self.run_check("--no-extras")
        self.check_issue("V14", "--no-extras", "--confirm", r["recibo"])

    def test_visible_content(self):
        self.note.write_text(
            NOTE.split("## Content")[0] + "## Content\n<!-- rascunho -->"
        )
        self.check_issue("V06", "--no-extras")

    def test_day_boundary(self):
        self.pdf.write_bytes(
            pdf(URL + " 14 de dezembro de 2026").replace(b"2026-12-04", b"2026-12-14")
        )
        self.check_issue("V10", "--no-extras")

    def test_ancestor_symlink(self):
        alias = self.root / "alias"
        alias.symlink_to(self.root, target_is_directory=True)
        self.opts[self.opts.index("--archive-root") + 1] = str(alias / "volume")
        self.check_issue("V15")


if __name__ == "__main__":
    unittest.main()
