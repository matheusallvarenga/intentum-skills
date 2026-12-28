"""Perfis em cofres fictícios. Nenhum dado de usuário ou acesso à rede."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import unittest
import test_verify_archive as f
import test_video as tv
import archive_profiles as profiles

MAP = (f.SCRIPT.parent.parent / 'references/custom.example.json').read_text()


class Profiles(unittest.TestCase):
    run_check = f.ArchiveTests.run_check
    snapshot = f.ArchiveTests.snapshot
    check_issue = f.ArchiveTests.check_issue

    def prepare(self, custom=False, video=False):
        if video:
            tv.VideoArchiveTests.setUp(self)
        else:
            f.ArchiveTests.setUp(self)
        self.template.rename(self.root / "old.md")
        self.tags.rename(self.root / "old-tags.md")
        name = "custom" if custom else "universal"
        self.opts.extend(["--profile", name])
        if custom:
            self.mapping = self.vault / "local.json"
            self.mapping.write_text(MAP)
            self.opts.extend(["--mapping", "local.json"])
        self.profile = profiles.load(name, MAP if custom else None)
        (self.vault / "persons").rename(self.root / "legacy")
        self.note = self.vault / self.profile.folder / 'ana-luz/cartas' / self.note.name
        self.opts[0] = str(self.note)
        self.note.parent.mkdir(parents=True)
        fields = {"title": f.TITLE, "author": "Ana Luz", "source": f.URL, "origin": "hybrid"}
        body = f.NOTE.split("---\n")[-1]
        if video:
            fields["related"] = ["[[lua-transcricao]]"]
            body = body.replace("## Key Ideas", tv.SHORT + " [[lua-transcricao]]\n## Key Ideas")
        for old, new in zip(profiles.HEADINGS, self.profile.sections):
            body = body.replace("## " + old, "## " + new)
        self.note.write_text("---\n" + "".join(self.profile.fields[k] + ": " + json.dumps(v, ensure_ascii=False) + "\n"
                                                for k, v in fields.items()) + "---\n" + body)

    def test_universal_without_resources(self):
        self.prepare()
        before = self.snapshot()
        r = self.run_check("--no-extras")
        self.assertEqual(r["estado"], "revisao", r)
        self.assertEqual(self.run_check("--no-extras", "--confirm", r["recibo"])["estado"], "completo")
        self.assertEqual(before, self.snapshot())

    def test_custom_changed_mapping_invalidates_receipt(self):
        self.prepare(True)
        before = self.snapshot()
        r = self.run_check("--no-extras")
        self.assertEqual(r["estado"], "revisao", r)
        self.assertEqual(before, self.snapshot())
        self.assertIn("mapa", r["sha256"])
        self.mapping.write_text(MAP + "\n")
        self.check_issue("V14", "--no-extras", "--confirm", r["recibo"])

    def test_transcripts_both_profiles(self):
        for custom in (False, True):
            with self.subTest(custom=custom):
                self.prepare(custom, video=True)
                self.trans = self.note.parent.parent / self.pair[2]
                self.trans.parent.mkdir()
                cmd = [sys.executable, "-B", str(f.SCRIPT.with_name("newsletter_video.py")),
                       "draft", tv.VID, str(self.captions), "--profile", self.profile.name,
                       "--title", "Conversa sobre a lua", "--author", "Ana Luz", "--article", f.URL,
                       "--published", "2026-12-04", "--newsletter", f.STEM]
                if custom:
                    cmd += ["--mapping", str(self.mapping)]
                self.trans.write_text(subprocess.check_output(cmd, text=True))
                before = self.snapshot()
                r = self.run_check(*self.pair)
                self.assertEqual(r["estado"], "revisao", r)
                self.assertEqual(self.snapshot(), before)
                self.trans.write_text(self.trans.read_text().replace("Bom dia", "Outra fala"))
                self.check_issue("V20", *self.pair)

    def test_ambiguous_wikilinks(self):
        self.prepare(video=True)
        (self.vault / "another").mkdir()
        (self.vault / "another" / self.note.name).write_text(self.note.read_text())
        self.trans = self.note.parent.parent / self.pair[2]
        self.trans.parent.mkdir()
        self.trans.write_text(tv.TRANSCRIPT.replace("tags:", "origin: third-party\ntags:"))
        self.check_issue("V08", *self.pair)

    def test_infinityos_still_requires_templates(self):
        self.prepare()
        self.opts = self.opts[:-2]
        self.check_issue("V02", "--no-extras")
        self.check_issue("V03", "--no-extras")

    def test_wrong_origin(self):
        self.prepare(True)
        self.note.write_text(self.note.read_text().replace("hybrid", "third-party"))
        self.check_issue("V04", "--no-extras")

    def test_wrong_folder(self):
        self.prepare(True)
        self.mapping.write_text(MAP.replace("Leituras", "Arquivo"))
        self.check_issue("V01", "--no-extras")

    def test_duplicate_mapped_source(self):
        self.prepare(True)
        self.note.with_name("segunda.md").write_text(self.note.read_text())
        self.check_issue("V13", "--no-extras")

    def test_unknown_key_duplicate_or_unsafe_map(self):
        for raw in [MAP.replace("titulo", "autoria"), MAP.replace("Ideias", "Conteúdo"),
                    MAP.replace("Leituras", "../fora"), MAP.replace("Leituras", "/root"),
                    MAP.replace("Leituras", "a\\\\b"), MAP.replace("{", '{"extra": 1,', 1),
                    MAP.replace("{", '{"folder": "x",', 1), "{}", "[]", MAP * 500]:
            with self.assertRaises(ValueError):
                profiles.load("custom", raw)

    def test_bad_arguments(self):
        for flags in (["--mapping", "test.json"], ["--profile", "custom"],
                      ["--profile", "custom", "--mapping", "../test.json"]):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                f.v.parse_args(["note", "--vault", "/v", "--archive-root", "/a", "--author-dir", "u", *flags])

    def test_symlink_map(self):
        self.prepare(True)
        original = self.root / "original.json"
        self.mapping.rename(original)
        self.mapping.symlink_to(original)
        with self.assertRaises(ValueError):
            self.run_check("--no-extras")

    def test_missing_author(self):
        self.prepare()
        self.note.write_text(self.note.read_text().replace("author:", "writer:"))
        self.check_issue("V07", "--no-extras")

    def test_wrong_heading(self):
        self.prepare(True)
        self.note.write_text(self.note.read_text().replace("## Conteúdo", "## Texto"))
        self.check_issue("V06", "--no-extras")
