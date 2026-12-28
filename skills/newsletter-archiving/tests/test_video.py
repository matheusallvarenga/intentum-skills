"""Somente artefatos sintéticos. Sem rede ou acesso ao acervo."""
import json
import plistlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import test_verify_archive as fixtures
import newsletter_video as nv
import fetch_captions as download

VID = "abc123_DEF-"
SECOND = "kLm12345678"
SHORT = "https://youtu.be/" + VID
VTT = """WEBVTT
Language: pt

00:00:00.250 --> 00:00:02.900 align:start position:0%
\x20
A<00:00:00.700><c> lua</c> aparece.

00:00:02.900 --> 00:00:02.910 align:start position:0%
A lua aparece.
\x20

00:00:02.910 --> 00:00:04.300 align:start position:0%
A lua aparece.
&gt;&gt; Bom dia!

00:00:05.000 --> 00:00:08.000
A lua aparece.
"""
TRANSCRIPT = f"""---
tags: [type/transcript, status/draft, origin/third-party]
title: Conversa sobre a lua
description: Legenda automática em português
created: 2026-12-26
updated: 2026-12-26 02:05
type: [transcript]
status: [draft]
author: ["Ana Luz"]
source: ["{SHORT}"]
related: ["[[{fixtures.STEM}]]"]
links:
aliases:
---
# Conversa sobre a lua

## Source
[Vídeo]({SHORT})
[[{fixtures.STEM}|Edição]]
## Key Points

## Transcript

[0:00]({SHORT}?t=0) A lua aparece.

[0:02]({SHORT}?t=2) >> Bom dia! A lua aparece.
"""


class CaptionTests(unittest.TestCase):
    def test_aliases_and_dedup(self):
        text = (SHORT + '?si=x ' + '<iframe src="https://www.youtube-nocookie.com/embed/'
                + VID + '"></iframe> https://m.youtube.com/watch?list=z&amp;v=' + VID
                + ' https://youtube.com/shorts/' + SECOND)
        self.assertEqual(nv.discover(text), {VID: 3, SECOND: 1})

    def test_only_real_hosts(self):
        for url in ("https://youtube.com.fake/watch?v=", "https://user@youtu.be/",
                    "https://notyoutu.be/", "ftp://youtube.com/live/"):
            self.assertIsNone(nv.video_id(url + VID))

    def test_rolling_and_repeated_words(self):
        cues = nv.parse_vtt(VTT)
        self.assertEqual(len(cues), 3)
        self.assertEqual(nv.check_text(TRANSCRIPT.split("## Transcript")[1], cues, VID), 2)
        self.assertEqual(nv.check_text(nv.render(cues, VID), cues, VID), 2)

    def test_preserve_deliberate_repetition(self):
        c = nv.parse_vtt("WEBVTT\n\n00:00.000 --> 00:01.000\nSim\n\n00:01.000 --> 00:02.000\nSim\n")
        self.assertEqual(nv.group_cues(c), [[0, "Sim Sim"]])

    def test_hour_bom_cue_label(self):
        c = nv.parse_vtt("\ufeffWEBVTT\r\n\r\nNOTE label\r\n\r\n3\r\n01:01:02.000 --> 01:01:05.000\r\nUma fala.")
        self.assertIn("[61:02](" + SHORT + "?t=3662)", nv.render(c, VID))

    def test_inert_text(self):
        body = nv.render([(0, "![[outra nota]] <img> $x")], VID)
        self.assertNotIn("[[", body)
        self.assertNotIn("<img>", body)

    def test_bad_webvtt(self):
        for vtt in ("WEBVTT\n", "<html>login", VTT.replace("00:00:05.", "00:00:01."),
                    VTT.replace("00:00:08.", "00:00:04."), VTT + "\nfalha"):
            with self.assertRaises(ValueError):
                nv.parse_vtt(vtt)

    def test_download_invalid_input(self):
        with patch.object(download.subprocess, "run") as run:
            for args in [("../../x", "pt"), (VID, "pt,all"), (VID, ".*")]:
                with self.assertRaises(ValueError):
                    download.fetch(*args, True)
            run.assert_not_called()

    def test_download_no_media_or_overwrite(self):
        def fake(cmd, cwd, **kwargs):
            self.assertIn("--skip-download", cmd)
            self.assertIn("--ignore-config", cmd)
            self.assertIn("--no-overwrites", cmd)
            self.assertIn("--write-auto-subs", cmd)
            self.assertEqual(cmd[-1], "https://www.youtube.com/watch?v=" + VID)
            (cwd / (VID + ".pt-orig.vtt")).write_text(VTT)
            return subprocess.CompletedProcess(cmd, 0)
        with tempfile.TemporaryDirectory() as d, patch.object(download.tempfile, "mkdtemp", return_value=d), \
                patch.object(download.subprocess, "run", side_effect=fake):
            result = download.fetch(VID, "pt-orig", True)
            self.assertEqual(Path(result["temporario"]).read_text(), VTT)

    def test_rate_limit(self):
        with tempfile.TemporaryDirectory() as d, patch.object(download.tempfile, "mkdtemp", return_value=d), \
                patch.object(download.subprocess, "run", return_value=subprocess.CompletedProcess([], 1, stderr=b"429")):
            with self.assertRaisesRegex(ValueError, "Limite"):
                download.fetch(VID, "pt", False)


class VideoArchiveTests(unittest.TestCase):
    run_check = fixtures.ArchiveTests.run_check
    snapshot = fixtures.ArchiveTests.snapshot
    check_issue = fixtures.ArchiveTests.check_issue

    def setUp(self):
        fixtures.ArchiveTests.setUp(self)
        self.tags.write_text(self.tags.read_text() + "\n| #type/transcript | regra |")
        self.model = self.template.with_name("transcript.md")
        self.model.write_text(TRANSCRIPT)
        self.n = fixtures.NOTE.replace("related:", 'related: ["[[lua-transcricao]]"]').replace(
            "## Key Ideas", f"[Vídeo]({SHORT}) [[lua-transcricao|Ler]]\n## Key Ideas")
        self.note.write_text(self.n)
        self.trans = self.note.parent.parent / "transcricoes/lua-transcricao.md"
        self.trans.parent.mkdir()
        self.trans.write_text(TRANSCRIPT)
        self.folder = self.author / fixtures.STEM
        self.folder.mkdir()
        self.pdf.rename(self.folder / self.pdf.name)
        self.captions = self.folder / "lua.pt.vtt"
        self.captions.write_text(VTT)
        self.pair = ["--transcript", VID, "transcricoes/lua-transcricao.md", self.captions.name]

    def test_read_only_roundtrip(self):
        before = self.snapshot()
        p = subprocess.run([sys.executable, "-B", str(fixtures.SCRIPT), *self.opts, *self.pair],
                           capture_output=True, text=True)
        r = json.loads(p.stdout)
        self.assertEqual(r["estado"], "revisao", r)
        self.assertEqual(r["videos"][0]["trechos"], 2)
        self.assertEqual(r["versao"], "1.3.0")
        self.assertNotIn("Bom dia", p.stdout)
        self.assertEqual(self.run_check(*self.pair, "--confirm", r["recibo"])["estado"], "completo")
        self.assertEqual(self.snapshot(), before)

    def test_reference_only(self):
        self.assertEqual(self.run_check("--reference", VID, "--extra", self.pdf.name + ".txt")["videos"][0]["modo"], "referencia")
        (self.folder / self.pdf.name).rename(self.pdf)
        self.note.write_text(fixtures.NOTE.replace("## Key Ideas", SHORT + "\n## Key Ideas"))
        self.assertEqual(self.run_check("--reference", VID, "--no-extras")["estado"], "revisao")

    def test_undecided_video(self):
        self.check_issue("V17", "--no-extras")

    def test_duplicate_choice(self):
        self.check_issue("V17", *self.pair, "--reference", VID)

    def test_video_not_in_newsletter(self):
        self.check_issue("V17", "--transcript", SECOND, *self.pair[2:])

    def test_missing_caption(self):
        self.check_issue("V20", *self.pair[:3], "missing.vtt")

    def test_undeclared_caption(self):
        self.check_issue("V20", "--extra", self.captions.name, "--reference", VID)

    def test_bad_model(self):
        self.model.write_text(TRANSCRIPT.replace("## Source", "## Fonte"))
        self.check_issue("V18", *self.pair)

    def test_changed_transcript(self):
        r = self.run_check(*self.pair)
        self.trans.write_text(TRANSCRIPT.replace("Bom dia", "Outra fala"))
        self.check_issue("V20", *self.pair)
        self.check_issue("V14", *self.pair, "--confirm", r["recibo"])

    def test_receipt_tracks_raw_bytes(self):
        r = self.run_check(*self.pair)
        self.captions.write_bytes(VTT.replace("\n", "\r\n").encode())
        self.assertEqual(self.run_check(*self.pair)["estado"], "revisao")
        self.check_issue("V14", *self.pair, "--confirm", r["recibo"])

    def test_wrong_timestamp(self):
        self.trans.write_text(TRANSCRIPT.replace("?t=2", "?t=9"))
        self.check_issue("V20", *self.pair)

    def test_wrong_source(self):
        self.trans.write_text(TRANSCRIPT.replace(VID, SECOND))
        self.check_issue("V18", *self.pair)

    def test_missing_backlink(self):
        self.trans.write_text(TRANSCRIPT.replace(f"[[{fixtures.STEM}|Edição]]", ""))
        self.check_issue("V19", *self.pair)

    def test_missing_forward_related(self):
        self.note.write_text(self.n.replace('["[[lua-transcricao]]"]', ""))
        self.check_issue("V19", *self.pair)

    def test_path_escape(self):
        self.check_issue("V18", "--transcript", VID, "../outro/n.md", self.captions.name)
        self.check_issue("V18", "--transcript", VID, self.pair[2], "../outside.vtt")

    def test_symlink(self):
        (self.folder / "alias.vtt").symlink_to(self.captions)
        self.check_issue("V20", *self.pair[:3], "alias.vtt")

    def test_conflicting_selection(self):
        self.check_issue("V12", *self.pair, "--no-extras")

    def test_shortcut_target(self):
        (self.folder / "movie.webloc").write_bytes(plistlib.dumps({"URL": "https://youtu.be/" + SECOND}))
        self.check_issue("V20", *self.pair, "--extra", "movie.webloc")

    def test_two_videos(self):
        self.note.write_text(self.n.replace("## Key Ideas", "https://youtu.be/" + SECOND + "\n## Key Ideas"))
        self.check_issue("V17", *self.pair)
        res = self.run_check(*self.pair, "--reference", SECOND)
        self.assertEqual(res["estado"], "revisao", res)
        self.assertEqual(len(res["videos"]), 2)


    def test_generate_transcript_note(self):
        p = subprocess.run([sys.executable, "-B", str(Path(nv.__file__)), "draft",
                            VID, str(self.captions), "--newsletter", fixtures.STEM,
                            "--article", fixtures.URL, "--author", 'Ana "Lua" Luz',
                            "--title", "Tarde no mar", "--published", "2026-12-03",
                            "--automatic"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("03/12/2026", p.stdout)
        self.assertIn("automáticas", p.stdout)
        self.trans.write_text(p.stdout)
        self.assertEqual(self.run_check(*self.pair)["estado"], "revisao")

    def test_render_cli(self):
        before = self.snapshot()
        result = subprocess.run([sys.executable, "-B", nv.__file__, "render", VID,
                                 self.captions], text=True, capture_output=True, check=True)
        self.assertEqual(nv.check_text(result.stdout, nv.parse_vtt(VTT), VID), 2)
        self.assertEqual(before, self.snapshot())

    def test_multiple_transcripts(self):
        self.note.write_text(self.n.replace("## Key Ideas", "https://youtu.be/" + SECOND +
                                            " [[sol-transcricao]]\n## Key Ideas").replace(
                                                '["[[lua-transcricao]]"]',
                                                '["[[lua-transcricao]]", "[[sol-transcricao]]"]'))
        self.trans.with_name("sol-transcricao.md").write_text(TRANSCRIPT.replace(VID, SECOND))
        (self.folder / "sol.vtt").write_text(VTT)
        r = self.run_check(*self.pair, "--transcript", SECOND, "transcricoes/sol-transcricao.md", "sol.vtt")
        self.assertEqual(r["estado"], "revisao", r)
        self.assertEqual(len(r["videos"]), 2)

    def test_webloc_reference(self):
        (self.folder / "movie.webloc").write_bytes(plistlib.dumps({"URL": SHORT}))
        r = self.run_check(*self.pair, "--extra", "movie.webloc")
        self.assertEqual(r["estado"], "revisao")

    def test_youtube_in_code_needs_no_choice(self):
        (self.folder / self.pdf.name).rename(self.pdf)
        self.note.write_text(fixtures.NOTE + "\n~~~html\n" + SHORT + "\n~~~")
        self.assertEqual(self.run_check("--no-extras")["estado"], "revisao")

    def test_extraction_without_consent(self):
        p = subprocess.run([sys.executable, "-B", download.__file__, VID, "--track", "pt"],
                           text=True, capture_output=True)
        self.assertEqual(p.returncode, 2)
        self.assertIn("--approved", p.stderr)
