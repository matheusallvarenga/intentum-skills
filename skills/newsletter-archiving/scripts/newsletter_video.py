"""Offline YouTube discovery and WebVTT conversion. No network or file writes."""
import argparse
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ID = re.compile(r"[A-Za-z0-9_-]{11}")
TIME = r"(?:\d{2,6}:)?[0-5]\d:[0-5]\d\.\d{3}"
TIMING = re.compile(rf"({TIME})[ \t]+-->[ \t]+({TIME})(?:[ \t]+.*)?")
LIMIT = 16 * 1024 * 1024


def video_id(url):
    try:
        u = urlsplit(html.unescape(url))
        if u.scheme not in ("http", "https") or u.netloc.lower() != u.hostname:
            return None
        parts = u.path.strip("/").split("/")
        value = None
        if u.hostname in ("youtu.be", "www.youtu.be") and len(parts) == 1:
            value = parts[0]
        if u.hostname in ("youtube.com", "www.youtube.com", "m.youtube.com",
                          "music.youtube.com", "youtube-nocookie.com",
                          "www.youtube-nocookie.com"):
            if parts == ["watch"]:
                values = parse_qs(u.query).get("v", [])
                if len(values) == 1:
                    value = values[0]
            elif len(parts) == 2 and parts[0] in {"embed", "shorts", "live", "v"}:
                value = parts[1]
        return value if value and ID.fullmatch(value) else None
    except ValueError:
        return None


def discover(text):
    text = re.sub(r"(?is)<!--.*?-->|<(script|style|pre|code)\b[^>]*>.*?</\1>", "", text)
    result = {}
    for url in re.findall(r"""https?://[^\s<>"'()\[\]\x60]+""", text, re.I):
        vid = video_id(url.rstrip(".,;:!?"))
        if vid:
            result[vid] = result.get(vid, 0) + 1
    return result


def seconds(code):
    chunks = code.split(":")
    return int(chunks[-2]) * 60 + float(chunks[-1]) + (
        3600 * int(chunks[0]) if len(chunks) == 3 else 0
    )


def parse_vtt(raw):
    raw = raw.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    if not re.match(r"^WEBVTT(?:[ \t][^\n]*)?\n", raw) or "\0" in raw:
        raise ValueError("assinatura WebVTT inválida")
    sections = re.split(r"\n{2,}", raw.strip())
    if "-->" in sections[0]:
        raise ValueError("cabeçalho VTT sem separação")
    previous, last, result = "", -1, []
    for block in sections[1:]:
        lines = block.splitlines()
        if not lines or re.match(r"^(?:NOTE|STYLE|REGION)(?:\s|$)", lines[0]):
            continue
        if "-->" not in lines[0]:
            lines = lines[1:]
        timing = TIMING.fullmatch(lines[0]) if lines else None
        if not timing or len(lines) < 2 or any("-->" in s for s in lines[1:]):
            raise ValueError("bloco VTT incompleto")
        start, end = (seconds(t) for t in timing.groups())
        if start < last or end <= start:
            raise ValueError("ordem temporal inválida")
        last = start
        rows = [html.unescape(re.sub(r"<[^>]*>", "", s)).strip() for s in lines[1:]]
        screen = next((x for x in reversed(rows) if x), "")
        # YouTube rolling captions echo the preceding screen line. Retain
        # deliberate repeated speech, including identical consecutive new rows.
        if (len(rows) == 2 and rows[0] == previous and
                ("<c>" in lines[2] or not rows[1] or "align:start position:0%" in lines[0])):
            rows = rows[1:]
        previous = screen
        sentence = " ".join(x for x in rows if x)
        if sentence:
            result.append((start, sentence))
    if not result:
        raise ValueError("VTT sem fala")
    return result


def group_cues(cues):
    groups = []
    for ts, text in cues:
        if (not groups or text.startswith(">>") or ts - groups[-1][0] >= 12
                or (ts - groups[-1][0] >= 6 and groups[-1][1][-1] in ".!?")):
            groups.append([ts, text])
        else:
            groups[-1][1] += " " + text
    return groups


def stamp(ts):
    return f"{int(ts)//60}:{int(ts)%60:02}"


def safe_text(text):
    # Keep captions inert in Markdown, even if a speaker dictates markup.
    return re.sub(r"([\\\x60*_\[\]<>~$|])", r"\\\1", text)


def render(cues, vid):
    if not ID.fullmatch(vid):
        raise ValueError("ID inválido")
    return "\n\n".join(
        f"[{stamp(t)}](https://youtu.be/{vid}?t={int(t)}) {safe_text(line)}"
        for t, line in group_cues(cues)
    )


def check_text(body, cues, vid):
    rows = [x for x in body.splitlines() if x.strip()]
    groups = group_cues(cues)
    if len(rows) != len(groups):
        raise ValueError("quantidade de trechos incompatível")
    for row, (t, line) in zip(rows, groups):
        prefix = f"[{stamp(t)}](https://youtu.be/{vid}?t={int(t)}) "
        if not row.startswith(prefix) or row[len(prefix):] not in (line, safe_text(line)):
            raise ValueError("texto, horário ou destino divergente")
    return len(rows)


def draft(args, cues):
    from datetime import date, datetime
    for field in (args.title, args.author, args.newsletter):
        if not field.strip() or any(x in field for x in ("\n", "\r", "\0", "[[", "]]", "<%", "![")):
            raise ValueError("metadados inválidos")
    if not re.fullmatch(r"[0-9]{2}[A-Za-z]{3}[0-9]{2}-[a-z0-9-]+-newsletter", args.newsletter):
        raise ValueError("nome da newsletter inválido")
    link = urlsplit(args.article)
    if link.scheme != "https" or not link.hostname or link.username is not None or link.fragment or link.query:
        raise ValueError("usar URL pública limpa")
    published = date.fromisoformat(args.published)
    now = datetime.now()
    video_url = "https://youtu.be/" + args.id
    source = "automáticas" if args.automatic else "publicadas pelo canal"
    desc = "Transcrição de vídeo com legendas " + source + " do YouTube."
    quote = lambda text: json.dumps(text, ensure_ascii=False)
    text = render(cues, args.id)
    if getattr(args, "profile", "infinityos") != "infinityos":
        if __package__:
            from . import archive_profiles
        else:
            import archive_profiles
        raw = None
        if args.mapping:
            path = args.mapping
            if (not path.is_absolute() or ".." in path.parts or
                    any(x.is_symlink() for x in [path, *path.parents]) or
                    path.suffix != ".json" or not path.is_file() or path.stat().st_size > 32768):
                raise ValueError("mapa inválido")
            raw = path.read_text(encoding="utf-8-sig")
        profile = archive_profiles.load(args.profile, raw)
        values = {"title": args.title, "author": [args.author], "origin": "third-party",
                  "source": [video_url], "related": ["[[" + args.newsletter + "]]"],
                  "links": [args.article], "tags": ["transcript"]}
        header = "\n".join(quote(profile.fields[k]) + ": " + quote(v) for k, v in values.items())
        src, points, transcript = profile.transcript
        return f"""---
{header}
---
# {args.title}

## {src}
- [Vídeo no YouTube]({video_url}) · {published:%d/%m/%Y} · {safe_text(args.author)}
- Newsletter associada · [[{args.newsletter}|Ler a edição]]
- Legendas {source}, sem revisão pelo áudio.

## {points}

## {transcript}

{text}"""
    return f"""---
tags:
  - type/transcript
  - status/draft
  - origin/third-party
  - context/{args.context}
title: {quote(args.title)}
description: {quote(desc)}
created: {now:%Y-%m-%d}
updated: {now:%Y-%m-%d %H:%M}
type: [transcript]
status: [draft]
author: [{quote(args.author)}]
source: ["{video_url}"]
related: ["[[{args.newsletter}]]"]
links: [{quote(args.article)}]
aliases:
---
# {args.title}
*{desc}*

## Source
- [Vídeo no YouTube]({video_url}) · {published:%d/%m/%Y} · {safe_text(args.author)}
- Newsletter associada · [[{args.newsletter}|Ler a edição]]
- Legendas {source}, sem revisão pelo áudio. Os horários abrem o vídeo no trecho correspondente.

## Key Points

## Transcript

{text}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="op", required=True)
    commands.add_parser("discover", help="HTML editorial ou Markdown pela entrada padrão")
    conv = commands.add_parser("render", help="Imprimir somente o corpo de Transcript")
    conv.add_argument("id")
    conv.add_argument("vtt", type=Path)
    note = commands.add_parser("draft", help="Imprimir o Markdown completo sem gravar")
    note.add_argument("id")
    note.add_argument("vtt", type=Path)
    for name in ("title", "author", "newsletter", "article", "published"):
        note.add_argument("--" + name, required=True)
    note.add_argument("--context", choices=["learning", "professional", "knowledge"], default="learning")
    note.add_argument("--automatic", action="store_true")
    note.add_argument("--profile", choices=("universal", "infinityos", "custom"), default="infinityos")
    note.add_argument("--mapping", type=Path, help="Caminho absoluto do mapa JSON para custom")
    args = parser.parse_args()
    if args.op == "draft" and (args.profile == "custom") != bool(args.mapping):
        parser.error("Use --mapping apenas e sempre com --profile custom")
    if args.op == "discover":
        data = sys.stdin.buffer.read(LIMIT + 1)
    else:
        if args.vtt.is_symlink() or not args.vtt.is_file():
            raise ValueError("arquivo de legendas inválido")
        with args.vtt.open("rb") as source:
            data = source.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("arquivo muito grande")
    text = data.decode("utf-8-sig")
    if args.op == "discover":
        print(json.dumps(discover(text)))
    else:
        cues = parse_vtt(text)
        print(draft(args, cues) if args.op == "draft" else render(cues, args.id))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as err:
        sys.exit("Não foi possível processar os dados. " + type(err).__name__)
