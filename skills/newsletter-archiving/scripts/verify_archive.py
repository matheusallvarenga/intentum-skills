"""Newsletter archiving 1.3.0. Verificação local sem escrita, sem rede, saída JSON."""

import sys

sys.dont_write_bytecode = True
import argparse
import plistlib
if __package__:
    from . import newsletter_video as video, archive_profiles as profiles
else:
    import newsletter_video as video
    import archive_profiles as profiles
import html
from bisect import bisect_left
import hashlib
import json
import os
import re
import shutil
import subprocess
import unicodedata
import zipfile
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

try:
    import yaml
except ImportError:
    sys.exit("PyYAML indisponível. Use um Python local com PyYAML.")

MONTHS = [
    "Jan",
    "Fev",
    "Mar",
    "Abr",
    "Mai",
    "Jun",
    "Jul",
    "Ago",
    "Set",
    "Out",
    "Nov",
    "Dez",
]
EN = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]
BASE = {
    "tags",
    "title",
    "description",
    "created",
    "updated",
    "type",
    "status",
    "author",
    "source",
    "related",
    "links",
    "aliases",
}
SECTIONS = ["Key Ideas", "What I Take From It", "Content"]
SOURCE = re.compile(
    r"(?im)^[ \t>*_-]*(?:link da newsletter|fonte|source)\s*[:* ]+\s*<?(https?://[^\s>)]+)"
)
NAME = re.compile(
    r"(\d{2})([A-Z][a-z]{2})(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)-newsletter\.md"
)
LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
MAX_NOTE = 16 * 1024 * 1024


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    p.add_argument(
        "note", help="Arquivo Markdown existente, ou caminho proposto para diagnóstico"
    )
    p.add_argument("--vault", required=True)
    p.add_argument(
        "--archive-root",
        required=True,
        help="Raiz do volume. Use outra raiz apenas em testes ou após confirmação.",
    )
    p.add_argument(
        "--author-dir", required=True, help="Uma pasta de autor relativa à raiz"
    )
    p.add_argument("--transcript", nargs=3, action="append",
                   metavar=("ID", "NOTA", "VTT"),
                   help="ID do YouTube, nota relativa ao autor e VTT relativo à edição")
    p.add_argument("--reference", action="append", metavar="ID",
                   help="Vídeo revisto e mantido somente como referência")
    g = p.add_mutually_exclusive_group()
    g.add_argument(
        "--no-extras", action="store_true", help="A seleção foi revista e está vazia"
    )
    g.add_argument(
        "--extra",
        action="append",
        metavar="ARQUIVO",
        help="Caminho relativo à pasta da edição, repetir por arquivo",
    )
    p.add_argument(
        "--confirm",
        metavar="SHA256",
        help="Recibo conferido visual e editorialmente, após revisão da seleção",
    )
    p.add_argument("--profile", choices=("infinityos", "universal", "custom"), default="infinityos")
    p.add_argument("--mapping", help="Mapa JSON relativo à raiz do cofre, somente em custom")
    args = p.parse_args(argv)
    if (args.profile == "custom") != (args.mapping is not None):
        p.error("Use --mapping apenas e sempre com --profile custom")
    if args.mapping is not None and (not relative_ok(args.mapping) or not args.mapping.endswith(".json")):
        p.error("Use um mapa JSON relativo ao cofre")
    for root in (args.vault, args.archive_root):
        if not Path(root).expanduser().is_absolute() or not Path(root).expanduser().name or ".." in Path(root).parts:
            p.error("Informe raízes absolutas e específicas")
    return args


class StrictLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        keys = set()
        for key, _ in node.value:
            if key.tag != "tag:yaml.org,2002:str" or key.value in keys:
                raise ValueError("chave repetida ou não textual")
            keys.add(key.value)
        return super().construct_mapping(node, deep)


def split_note(text, native=True):
    if not text.startswith("---\n"):
        return {}, text
    hdr, sep, body = text[4:].partition("\n---\n")
    if not sep or len(hdr) > 65536:
        raise ValueError("cabeçalho inválido")
    pairs = yaml.compose(hdr, Loader=StrictLoader)
    if not isinstance(pairs, yaml.MappingNode):
        raise yaml.YAMLError("esperado mapeamento")
    for k, val in pairs.value:
        if native and k.value == "updated" and val.style is not None:
            raise ValueError("updated deve ser literal sem aspas")
    data = yaml.load(hdr, Loader=StrictLoader)
    return data, body


def fold(s):
    return unicodedata.normalize("NFC", str(s)).casefold()


def slug(s):
    chars = (
        unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    )
    return re.sub("[^a-z0-9]+", "-", chars).strip("-")


def canon(s):
    if not isinstance(s, str) or re.search(r"\s", s):
        return ""
    try:
        u = urlsplit(s)
        if (
            u.scheme not in ("http", "https")
            or not u.hostname
            or u.username is not None
        ):
            return ""
        query = [
            (k, v)
            for k, v in parse_qsl(u.query, keep_blank_values=True)
            if not k.lower().startswith("utm_") and k.lower() not in ("fbclid", "gclid")
        ]
        return urlunsplit(
            (u.scheme, u.netloc.lower(), u.path.rstrip("/"), urlencode(query), "")
        )
    except ValueError:
        return ""


def defined_list(v):
    return isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v)


def sources(meta, body):
    src = meta.get("source")
    refs = src if defined_list(src) else [src]
    m = SOURCE.search(body[:2500])
    return {canon(x) for x in refs + ([m[1]] if m else []) if canon(x)}


def publication(body):
    header = body[:2200].split("## Key Ideas")[0]
    m = re.search(
        r"(?im)^(?:[>* _-]*)(?:publicação|publicado em|data de publicação)[:* _-]+(\d{4}-\d\d-\d\d)\b",
        header,
    )
    if m:
        return date.fromisoformat(m[1])
    m = re.search(r"(?m)^[> *]*(" + "|".join(EN) + r") (\d{1,2}), (\d{4})\b", header)
    if m:
        return date(int(m[3]), EN.index(m[1]) + 1, int(m[2]))
    return None


def relative_ok(rel):
    return (
        bool(rel)
        and not Path(rel).is_absolute()
        and all(x not in ("", ".", "..") for x in rel.split("/"))
        and "\\" not in rel
        and "\x00" not in rel
    )


def safe_root(root):
    return ".." not in root.parts and not any(
        p.is_symlink() for p in [root, *root.parents]
    )


def mounted_archive(root):
    """Check the containing macOS volume even for a nested archive root."""
    parts = root.parts
    if len(parts) < 2 or parts[1].casefold() != "volumes":
        return True
    if len(parts) < 3:
        return False
    try:
        return Path(*parts[:3]).is_mount()
    except OSError:
        return False


def check_extra(item):
    ext = item.suffix.lower()
    if ext == ".pdf":
        run_pdf("pdfinfo", item)
    with item.open("rb") as f:
        head = f.read(512)
    if ext not in (".htm", ".html") and re.search(
        rb"(?i)^\s*(?:<!doctype html|<html)", head
    ):
        raise ValueError("página em vez do material")
    images = {
        ".png": (b"\x89PNG\r\n\x1a\n",),
        ".jpg": (b"\xff\xd8\xff",),
        ".jpeg": (b"\xff\xd8\xff",),
        ".gif": (b"GIF87a", b"GIF89a"),
    }
    if ext in images and not head.startswith(images[ext]):
        raise ValueError("assinatura de imagem")
    if ext == ".webp" and not (head.startswith(b"RIFF") and head[8:12] == b"WEBP"):
        raise ValueError("assinatura WebP")
    if ext in (".zip", ".docx", ".pptx", ".xlsx"):
        try:
            with zipfile.ZipFile(item) as z:
                members = z.infolist()
                if not members or (
                    ext != ".zip" and "[Content_Types].xml" not in z.namelist()
                ):
                    raise ValueError("pacote vazio ou incompatível")
                if (
                    any(m.flag_bits & 1 for m in members)
                    or sum(m.file_size for m in members) > 256 * 1024 * 1024
                ):
                    raise ValueError("revisão de pacote necessária")
                if z.testzip() is not None:
                    raise ValueError("falha de integridade")
        except (zipfile.BadZipFile, RuntimeError, EOFError, NotImplementedError) as exc:
            raise ValueError("pacote não verificado") from exc


def guarded(root, path):
    # Do not follow symlinked files, directories or paths escaping the selected root.
    rel = path.relative_to(root)
    if not relative_ok(str(rel)):
        raise ValueError("caminho fora do escopo")
    cur = root
    for part in rel.parts:
        cur = cur / part
        if cur.is_symlink():
            raise ValueError("link simbólico")
    if not cur.is_file() or cur.stat().st_size == 0:
        raise ValueError("ausente ou vazio")


def fingerprint(path):
    s = path.stat()
    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def run_pdf(tool, path, *args):
    executable = shutil.which(tool)
    if not executable:
        raise ValueError(tool)
    p = subprocess.run(
        [executable, *args, str(path), *(["-"] if tool == "pdftotext" else [])],
        check=False,
        capture_output=True,
        timeout=45,
        env={**os.environ, "LC_ALL": "C"},
        stdin=subprocess.DEVNULL,
    )
    if p.returncode or b"Syntax Error" in p.stderr:
        raise ValueError(tool)
    return p.stdout.decode("utf-8", "replace")


def visible_markdown(body):
    """Remove examples before checking section boundaries, links and images."""
    lines = []
    fence = None
    for line in body.splitlines():
        inner = re.sub(r"^(?:[ \t]*>[ \t]?)*", "", line)
        if fence:
            if re.fullmatch(r"[ \t]*" + fence + r"[ \t]*", inner):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(\x60{3,}|~{3,})", inner)
        if opening:
            fence = opening[1][0] + "{%d,}" % len(opening[1])
        elif not inner.startswith(("    ", "\t")):
            lines.append(line)
    text = "\n".join(lines)
    text = re.sub(r"(?s)<!--.*?(?:-->|\Z)", "", text)
    text = re.sub(r"(?is)<(pre|code)\b[^>]*>.*?</\1\s*>", "", text)
    return re.sub(r"(?<!\x60)(\x60+)(?!\x60)[^\n]*?(?<!\x60)\1(?!\x60)", "", text)


def image_present(text):
    return bool(re.search(
        r"(?i)(?<!\\)!(?:\[\[[^\n\]]+\]\]|\[[^\]\n]*\](?:\(|\[))|<img\b[^>]*>",
        text,
    ))


def words(text):
    text = re.sub(r"https?://\S+", " ", html.unescape(text), flags=re.I)
    text = re.sub(r"(?<=\w)-[ \t]*\n[ \t]*(?=\w)", "", text)
    norm = unicodedata.normalize("NFKD", text.casefold())
    return re.findall(r"[^\W_]+", "".join(c for c in norm if not unicodedata.combining(c)))


def editorial_match(markdown, printed):
    """Match ordered word triples. Do not disclose document text in JSON."""
    content = re.split(r"(?m)^## Content[ \t]*$", markdown)[-1]
    content = re.sub(r"!\[[^\]\n]*\](?:\([^)\n]*\)|\[[^\]\n]*\])", " ", content)
    content = re.sub(r"<[^>\n]+>", " ", content)
    content = re.sub(r"\[([^\]\n]+)\]\([^)\n]*\)", r"\1", content)
    expected, actual = words(content), words(printed)
    total = len(expected)
    # A repeated paragraph must occupy distinct positions in the printed text.
    positions = defaultdict(list)
    for i in range(len(actual) - 2):
        positions[tuple(actual[i:i + 3])].append(i)
    covered = bytearray(total)
    # Longest increasing chain, so a common phrase in a footer cannot
    # move the entire comparison to the end. Bound pathological repetitions.
    tails, paths = [], []
    budget = 1_000_000
    for i in range(total - 2):
        places = positions.get(tuple(expected[i:i + 3]), ())
        if len(places) > 128:
            continue
        budget -= len(places)
        if budget < 0:
            break
        for place in reversed(places):
            pos = bisect_left(tails, place)
            item = (i, paths[pos - 1] if pos else None)
            if pos == len(tails):
                tails.append(place)
                paths.append(item)
            elif tails[pos] > place:
                tails[pos], paths[pos] = place, item
    node = paths[-1] if paths else None
    while node:
        i, node = node
        covered[i:i + 3] = b"\1\1\1"
    count = sum(covered)
    gap = max(map(len, covered.split(b"\1")))
    edge = min(12, total)
    endpoints = bool(edge and sum(covered[:edge]) >= edge * .75
                     and sum(covered[-edge:]) >= edge * .75)
    # Allow print UI, but never certify a tiny excerpt of a much longer PDF.
    ok = (budget >= 0 and total >= 5 and count >= total * .85
          and len(actual) <= total * 1.5 + 80 and gap <= 15 and endpoints
          and (total >= 30 or count == total))
    return {"palavras_nota": total, "palavras_pdf": len(actual),
            "cobertura": round(count / total, 4) if total else 0,
            "maior_lacuna": gap, "extremos": endpoints, "compativel": ok}


def pdf_info(path, refs, day, visible, fail):
    result = {}
    try:
        with path.open("rb") as f:
            if f.read(5) != b"%PDF-":
                raise ValueError("PDF")
        info = run_pdf("pdfinfo", path)
        pages = re.search(r"(?m)^Pages:\s+(\d+)", info)
        if not pages or int(pages[1]) < 1:
            raise ValueError("páginas")
        result["paginas"] = int(pages[1])
        text = run_pdf("pdftotext", path, "-enc", "UTF-8")
        result["editorial"] = editorial_match(visible, text)
        if not result["editorial"]["compativel"]:
            fail("V16", "Correspondência editorial insuficiente ou inconclusiva")
        urls = {canon(u.rstrip(".,);")) for u in re.findall(r"https?://[^\s<>]+", text)}
        result["fonte_confere"] = bool(refs & urls)
        if not result["fonte_confere"]:
            fail("V10", "URL da edição não confirmada no PDF")
        tokens = (
            []
            if not day
            else [
                day.isoformat(),
                day.strftime("%d/%m/%Y"),
                f"{EN[day.month - 1]} {day.day}, {day.year}",
                f"{day.day} de {['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'][day.month - 1]} de {day.year}",
            ]
        )
        result["data_confere"] = any(
            re.search(r"(?<!\d)" + re.escape(fold(d)) + r"(?!\d)", fold(text))
            for d in tokens
        )
        if not result["data_confere"]:
            fail("V10", "Data de publicação não confirmada no PDF")
    except (ValueError, OSError, subprocess.SubprocessError):
        fail("V09", "PDF inválido, inacessível ou leitor Poppler indisponível")
        return result
    try:
        out = run_pdf("pdfimages", path, "-list")
        result["imagens"] = len(re.findall(r"(?m)^\s*\d+\s+\d+\s+image\s", out))
        if image_present(visible) and not result["imagens"]:
            fail("V11", "Nota com imagens, PDF sem imagens detectáveis")
    except (OSError, ValueError, subprocess.SubprocessError):
        fail("V11", "Não foi possível listar imagens")
    return result


def check_native(meta, vocab, fail):
    if set(meta) != BASE:
        fail("V02", "Cabeçalho ausente ou incompatível com os 12 campos")
    for key in ("related", "links", "aliases", "author", "source"):
        if meta.get(key) is not None and not defined_list(meta[key]):
            fail("V02", f"{key} precisa ser lista de textos ou vazio")
    created, updated = meta.get("created"), meta.get("updated")
    try:
        if (
            type(created) is not date
            or not isinstance(updated, str)
            or not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", updated)
        ):
            raise ValueError()
        if datetime.strptime(updated, "%Y-%m-%d %H:%M").date() < created:
            raise ValueError()
    except ValueError:
        fail("V02", "created ou updated inválido, com tipo incorreto ou fora de ordem")
    for key in ("title", "description"):
        value = meta.get(key)
        if not isinstance(value, str) or not value.strip() or "\n" in value:
            fail("V02", f"{key} precisa ser texto em uma linha")
    tags = meta.get("tags")
    if not defined_list(tags) or not tags:
        fail("V03", "Tags ausentes ou inválidas")
        tags = []
    if any(t not in vocab for t in tags) or len(set(tags)) != len(tags):
        fail("V03", "Tag duplicada ou fora do vocabulário local")
    for key in ("type", "status", "origin"):
        values = [t.split("/", 1)[1] for t in tags if t.startswith(key + "/")]
        if len(values) != 1 or (key != "origin" and meta.get(key) != values):
            fail("V04", f"{key} ausente, múltiplo ou divergente")
    if "type/newsletter" not in tags or not set(tags) & {
        "origin/third-party",
        "origin/hybrid",
    }:
        fail("V04", "Tipo ou origem incompatível com esta edição")

def check_note(meta, body, note, day, vocab, fail, profile):
    if profile.native:
        check_native(meta, vocab, fail)
        tags = meta.get("tags") if defined_list(meta.get("tags")) else []
    else:
        if not profile.valid(meta):
            fail("V02", "Propriedades incompatíveis com o perfil")
        tags = ["origin/hybrid"] if meta.get("origin") == "hybrid" else []
    m = NAME.fullmatch(note.name)
    if (
        not day
        or not m
        or not note.name.startswith(
            f"{day.day:02}{MONTHS[day.month - 1]}{day.year % 100:02}-"
        )
    ):
        fail("V05", "Nome ou data de publicação incompatível")
    elif isinstance(meta.get("title"), str) and slug(meta["title"]) != m[4]:
        fail("V05", "Título e nome divergentes, revisar identidade")
    if (
        "<%" in body[:400]
        or not body.lstrip().startswith("# ")
        or (
            meta.get("title")
            and not body.lstrip().startswith("# " + str(meta["title"]) + "\n")
        )
    ):
        fail("V06", "Título visível ausente ou divergente")
    # Ignore fenced code when identifying editorial boundaries.
    visible = body
    sections = re.split(
        r"(?m)^## (Key Ideas|What I Take From It|Content)[ \t]*$", visible
    )
    if sections[1::2] != SECTIONS or not sections[-1].strip():
        fail(
            "V06", "Seções oficiais ausentes, repetidas, fora de ordem ou edição vazia"
        )
    else:
        ideas = sections[2].strip()
        mine = sections[4].strip()
        enriched = ideas not in ("", "Quais são as ideias principais?") or mine not in (
            "",
            "O que levo disso?",
        )
        if enriched and "origin/hybrid" not in tags:
            fail("V04", "Síntese ou reflexão incorporada exige origin/hybrid")
    author, source = meta.get("author"), meta.get("source")
    header = sections[0][:2200]
    printed = SOURCE.search(header)
    byline = re.search(r"(?im)^[>* _-]*autor(?:es)?[:* _-]+(.+)$", header)
    if (
        not byline
        or not defined_list(author)
        or fold(byline[1].strip()) != fold(", ".join(author))
    ):
        fail("V07", "Autoria visível ausente ou divergente do YAML")
    if (
        not defined_list(author)
        or not author
        or not defined_list(source)
        or len(source) != 1
        or not canon(source[0])
        or not printed
        or canon(printed[1]) != canon(source[0])
    ):
        fail(
            "V07",
            "Autor, URL canônica e link visível devem estar presentes e coerentes",
        )


def check_links(vault, meta, body, fail):
    if body.count("[[") != body.count("]]"):
        fail("V08", "Wikilink incompleto")
    targets = LINK.findall(body)
    if defined_list(meta.get("related")):
        for item in meta["related"]:
            if not LINK.fullmatch(item):
                fail("V08", "related contém valor sem wikilink")
            targets.extend(LINK.findall(item))
    if re.search(r"\]\((?!https?://|mailto:|#|<https?://)[^)]", body, re.IGNORECASE):
        fail("V08", "Revisar links Markdown relativos ou com esquema não previsto")
    if not targets:
        return
    paths = []

    def unreadable(_):
        fail("V08", "Índice local incompleto")

    for parent, dirs, files in os.walk(vault, onerror=unreadable, followlinks=False):
        dirs[:] = [
            x
            for x in dirs
            if not x.startswith(".") and not (Path(parent) / x).is_symlink()
        ]
        for f in files:
            p = Path(parent) / f
            if not f.startswith(".") and not p.is_symlink():
                paths.append(fold(p.relative_to(vault)))
    for target in set(targets):
        t = fold(target.strip()).removesuffix(".md")
        matches = [
            p
            for p in paths
            if p.removesuffix(".md") == t or p.removesuffix(".md").endswith("/" + t)
        ]
        if len(matches) != 1:
            fail("V08", f"Wikilink sem destino único ({len(matches)} correspondências)")


def check_duplicates(note, refs, day, title, fail, profile):
    if not note.parent.is_dir():
        return
    for other in note.parent.iterdir():
        if other == note or other.suffix.lower() != ".md":
            continue
        try:
            guarded(note.parent, other)
            with other.open(encoding="utf-8-sig") as src:
                head = src.read(70000)
            data, content = profile.normalize(*split_note(head, profile.native))
            h1 = re.search(r"(?m)^# (.+)", content)
            other_title = data.get("title") or (h1[1] if h1 else "")
            same_day = day and (
                publication(content) == day
                or fold(other.name[:7]) == fold(note.name[:7])
            )
            if (
                refs & sources(data, content)
                or (same_day and title and slug(title) == slug(other_title))
                or fold(note.name) == fold(other.name)
            ):
                fail("V13", f"Possível duplicata na publicação: {other.name}")
        except (OSError, UnicodeError, ValueError, yaml.YAMLError, RecursionError):
            fail("V13", "Outra nota não pôde ser comparada com segurança")



def points_to(value, target, vault):
    options = {fold(target.stem), fold(target.relative_to(vault).with_suffix(""))}
    return any(fold(s.strip()).removesuffix(".md") in options for s in LINK.findall(value))


def valid_transcript(meta, body, vocab, vid):
    tags = meta.get("tags")
    if (set(meta) != BASE or not defined_list(tags) or not set(tags) <= vocab
            or len(set(tags)) != len(tags) or not defined_list(meta["author"])
            or not defined_list(meta["source"]) or len(meta["source"]) != 1
            or video.video_id(meta["source"][0]) != vid
            or not isinstance(meta["title"], str) or not meta["title"].strip()
            or not isinstance(meta["description"], str) or not meta["description"].strip()
            or not body.lstrip().startswith("# " + meta["title"] + "\n")
            or type(meta["created"]) is not date or not isinstance(meta["updated"], str)
            or not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", meta["updated"])
            or datetime.strptime(meta["updated"], "%Y-%m-%d %H:%M").date() < meta["created"]):
        return False
    for key in ("status", "type", "origin"):
        values = [t.split("/", 1)[1] for t in tags if t.startswith(key + "/")]
        if len(values) != 1 or (key != "origin" and meta[key] != values):
            return False
    for key in ("links", "aliases", "related"):
        if meta[key] is not None and not defined_list(meta[key]):
            return False
    return (meta["type"] == ["transcript"]
            and bool({"origin/third-party", "origin/hybrid"} & set(tags)))


def check_videos(args, vault, note, meta, body, vocab, report, observe, fail, profile):
    found = video.discover(body + "\n" + "\n".join(
        meta["links"] if defined_list(meta.get("links")) else []))
    choices, texts = {}, {}
    used_notes, used_vtt = set(), set()
    records = report["videos"] = []
    extras = list(args.extra or [])
    template = vault / "80_Resources/_templates/transcript.md"
    if args.transcript and profile.native:
        try:
            model = observe(vault, template, "modelo_transcricao", True)
            m, b = split_note(re.sub(r"<%[^>]*%>", "2026-01-01", model))
            if (set(m) != BASE or m.get("type") != ["transcript"]
                    or m.get("status") != ["draft"] or not defined_list(m.get("tags"))
                    or not {"origin/third-party", "status/draft", "type/transcript"} <= set(m["tags"])
                    or re.findall(r"(?m)^## (.+)$", b) != ["Source", "Key Points", "Transcript"]):
                raise ValueError
        except (OSError, ValueError, yaml.YAMLError, RecursionError):
            fail("V18", "Modelo de transcrição ausente ou incompatível")
    for vid in args.reference or []:
        if vid in choices or vid not in found:
            fail("V17", "Referência duplicada ou ausente na edição")
        choices[vid] = "referencia"
    for vid, rel, vtt in args.transcript or []:
        if vid in choices or vid not in found:
            fail("V17", "Transcrição duplicada, conflitante ou sem vídeo correspondente")
            continue
        choices[vid] = "transcricao"
        if (not relative_ok(rel) or not relative_ok(vtt)
                or not rel.lower().endswith(".md") or not vtt.lower().endswith(".vtt")
                or fold(rel) in used_notes or fold(vtt) in used_vtt):
            fail("V18", "Caminho inseguro, formato incorreto ou par reutilizado")
            continue
        used_notes.add(fold(rel))
        used_vtt.add(fold(vtt))
        if vtt not in extras:
            extras.append(vtt)
        entry = {"id": vid, "modo": "transcricao", "nota": rel, "legenda": vtt}
        records.append(entry)
        target = vault / profile.folder / args.author_dir / rel
        if (not relative_ok(args.author_dir) or "/" in args.author_dir
                or len(Path(rel).parts) < 2 or target == note):
            fail("V18", "Transcrição fora da pasta do autor")
            continue
        try:
            raw = observe(vault, target, "transcricao/" + rel, True)
            mt, bt = profile.normalize(*split_note(raw, profile.native), transcription=True)
            if profile.native:
                compatible = valid_transcript(mt, bt, vocab, vid)
                hybrid = compatible and "origin/hybrid" in mt["tags"]
            else:
                compatible = (profile.valid(mt) and video.video_id(mt["source"][0]) == vid
                              and bt.lstrip().startswith("# " + mt["title"] + "\n"))
                hybrid = mt.get("origin") == "hybrid"
            parts = re.split(r"(?m)^## (Source|Key Points|Transcript)[ \t]*$", bt)
            if (not compatible
                    or parts[1::2] != ["Source", "Key Points", "Transcript"]
                    or vid not in video.discover(visible_markdown(parts[2]))
                    or (parts[4].strip() and not hybrid)):
                raise ValueError
            texts[vtt] = parts[-1]
            check_links(vault, mt, visible_markdown(bt), fail)
            for info, visible, dest in [(meta, body, target), (mt, visible_markdown(parts[2]), note)]:
                if (not defined_list(info.get("related"))
                        or not points_to("\n".join(info["related"]), dest, vault)
                        or not points_to(visible, dest, vault)):
                    fail("V19", "Vínculo recíproco ausente no corpo ou em related")
        except (OSError, ValueError, yaml.YAMLError, RecursionError):
            fail("V18", "Transcrição ausente ou incompatível com o modelo e o vídeo")
    for vid in sorted(found):
        mode = choices.get(vid, "pendente")
        if mode != "transcricao":
            records.append({"id": vid, "modo": mode})
        if mode == "pendente":
            fail("V17", "Confirmar referência ou transcrição para cada vídeo")
    if any(x.lower().endswith(".vtt") and fold(x) not in used_vtt for x in extras):
        fail("V20", "Legenda sem par declarado por --transcript")
    if args.no_extras and args.transcript:
        fail("V12", "A legenda é um material selecionado")
    records.sort(key=lambda r: r["id"])
    return extras, texts


def check_caption(item, entry, text, volume, observe, fail):
    try:
        key = "extra/" + entry["legenda"]
        vtt = observe(volume, item, key, True)
        cues = video.parse_vtt(vtt)
        entry["trechos"] = video.check_text(text, cues, entry["id"])
        entry["falas_vtt"] = len(cues)
    except (ValueError, OSError):
        fail("V20", "Legenda, marcações, destino do vídeo ou texto divergente")


def verify(args):
    vault = Path(args.vault).expanduser().absolute()
    note = Path(args.note).expanduser().absolute()
    volume = Path(args.archive_root).expanduser().absolute()
    issues = defaultdict(list)
    report = {
        "versao": "1.3.0",
        "perfil": args.profile,
        "nota": note.name,
        "pdf": {},
        "sha256": {},
        "pendencias": issues,
    }
    before = {}

    def fail(code, why):
        if why not in issues[code]:
            issues[code].append(why)

    def observe(root, path, key, read_text=False):
        guarded(root, path)
        before[path] = fingerprint(path)
        if read_text and before[path][2] > MAX_NOTE:
            raise ValueError("excede limite")
        if read_text:
            b = path.read_bytes()
            report["sha256"][key] = hashlib.sha256(b).hexdigest()
            return b.decode("utf-8-sig").replace("\r\n", "\n")
        report["sha256"][key] = digest(path)

    vocab = set()
    if not safe_root(vault):
        raise ValueError("raiz do cofre inválida")
    mapping = None
    if args.mapping:
        path = vault / args.mapping
        guarded(vault, path)
        if path.stat().st_size > 32768:
            raise ValueError("mapa muito grande")
        mapping = observe(vault, path, "mapa", True)
    profile = profiles.load(args.profile, mapping)
    if profile.native:
        try:
            t = observe(
                vault, vault / "80_Resources/_templates/newsletter.md", "modelo", True
            )
            m, b = split_note(
                t.replace(
                    '<% tp.file.creation_date("YYYY-MM-DD") %>', "2026-01-01"
                ).replace(
                    '<% tp.file.last_modified_date("YYYY-MM-DD HH:mm") %>',
                    "2026-01-01 00:00",
                )
            )
            if (
                set(m) != BASE
                or m.get("type") != ["newsletter"]
                or m.get("status") != ["draft"]
                or not defined_list(m.get("tags"))
                or not {"origin/third-party", "type/newsletter", "status/draft"}
                <= set(m["tags"])
                or re.findall(r"(?m)^## (.+)$", b) != SECTIONS
            ):
                fail("V02", "Modelo de newsletter mudou, revisar antes de gravar")
        except (OSError, ValueError, yaml.YAMLError, RecursionError):
            fail("V02", "Modelo não localizado ou ilegível")
        try:
            rules = observe(
                vault, vault / "80_Resources/tag-system.md", "vocabulario", True
            )
            vocab = set(re.findall(r"(?m)^\|\s*#([^\s|]+)\s*\|", rules))
            if (
                not {
                    "type/newsletter",
                    "status/draft",
                    "origin/hybrid",
                    "origin/third-party",
                }
                <= vocab
            ):
                fail("V03", "Vocabulário incompatível")
        except (OSError, ValueError):
            fail("V03", "Sistema de tags ausente ou ilegível")
    body = ""
    meta = {}
    day = None
    valid_path = False
    try:
        rel = note.relative_to(vault)
        inside = rel.relative_to(profile.folder)
        if (
            len(inside.parts) < 3
            or not relative_ok(str(rel))
            or note.suffix != ".md"
        ):
            raise ValueError()
        if inside.parts[0] != args.author_dir:
            fail("V15", "Autor no destino difere da pasta de autor no cofre")
        if any(
            (vault / Path(*rel.parts[:i])).is_symlink()
            for i in range(1, len(rel.parts) + 1)
        ):
            raise ValueError()
        valid_path = True
        body = observe(vault, note, "nota", True)
        if not body.strip():
            raise ValueError()
    except (OSError, ValueError):
        fail("V01", "Nota ausente, vazia, ilegível ou fora da pasta de publicação")
    if body:
        try:
            meta, body = profile.normalize(*split_note(body, profile.native))
        except (ValueError, yaml.YAMLError, RecursionError):
            fail("V02", "YAML inválido, ambíguo ou com chave duplicada")
        try:
            day = publication(body)
        except ValueError:
            fail("V05", "Data impossível")
        body = visible_markdown(body)
        check_note(meta, body, note, day, vocab, fail, profile)
        check_links(vault, meta, body, fail)
    refs = sources(meta, body)
    title = meta.get("title", "")
    if valid_path:
        check_duplicates(note, refs, day, title, fail, profile)
    if day:
        report["publicacao"] = day.isoformat()
    extras, texts = check_videos(args, vault, note, meta, body, vocab, report, observe, fail, profile)
    pairs = {x["legenda"]: x for x in report["videos"] if "legenda" in x}
    selection = sorted(extras) if extras else ([] if args.no_extras else None)
    report["selecionados"] = selection
    if selection is None:
        fail("V12", "Seleção ainda não confirmada")
    if not relative_ok(args.author_dir) or "/" in args.author_dir or not valid_path:
        fail("V15", "Destino inválido ou não confirmado")
    elif (
        not safe_root(volume)
        or not volume.is_dir()
        or not mounted_archive(volume)
    ):
        fail("V15", "Volume indisponível ou não montado")
    else:
        folder = volume / args.author_dir
        edition = folder / note.stem
        flat = folder / (note.stem + ".pdf")
        nested = edition / flat.name
        if folder.is_symlink() or not folder.is_dir() or edition.is_symlink():
            fail("V15", "Pasta de destino ausente ou insegura")
        else:
            if flat.exists() and nested.exists():
                fail("V13", "Cópias do PDF nos dois destinos")
            if (extras and not nested.exists()) or (args.no_extras and nested.exists()):
                fail(
                    "V15",
                    "Organização incompatível com a seleção, preservar o existente",
                )
            pdf = nested if nested.exists() else flat
            report["pdf"]["caminho"] = str(pdf)
            try:
                observe(volume, pdf, "pdf")
                report["pdf"].update(pdf_info(pdf, refs, day, body, fail))
            except (OSError, ValueError):
                fail("V09", "PDF ausente, vazio ou inseguro")
            seen = set()
            for x in extras:
                try:
                    if (
                        not relative_ok(x)
                        or fold(x) in seen
                        or fold(x) == fold(flat.name)
                    ):
                        raise ValueError()
                    seen.add(fold(x))
                    item = edition / x
                    if x in texts:
                        check_caption(item, pairs[x], texts[x], volume, observe, fail)
                    else:
                        observe(volume, item, "extra/" + x)
                        check_extra(item)
                    if item.suffix.lower() == ".webloc":
                        try:
                            if item.stat().st_size > 65536:
                                raise ValueError
                            link = plistlib.loads(item.read_bytes())
                            address = link.get("URL") if isinstance(link, dict) else None
                            if not canon(address):
                                raise ValueError
                            vid = video.video_id(address)
                            if (vid and vid not in {r["id"] for r in report["videos"]}) or (
                                    not vid and address not in body and
                                    not (defined_list(meta.get("links")) and address in meta["links"])):
                                raise ValueError
                        except Exception:
                            fail("V20", "Atalho inválido ou sem vínculo com a edição")
                except (OSError, ValueError, subprocess.SubprocessError):
                    fail(
                        "V12", "Material ausente, repetido, inválido ou inseguro: " + x
                    )
    for path, sig in before.items():
        try:
            if sig != fingerprint(path):
                fail("V14", "Arquivo mudou durante a conferência")
        except OSError:
            fail("V14", "Arquivo desapareceu durante a conferência")
    basis = [
        report["versao"], report["perfil"], args.mapping,
        str(vault),
        str(note),
        str(volume),
        args.author_dir,
        selection,
        report["sha256"],
        report["pdf"],
        report["videos"],
        sorted(issues),
    ]
    receipt = hashlib.sha256(json.dumps(basis, sort_keys=True).encode()).hexdigest()
    report["recibo"] = receipt
    if args.confirm and args.confirm != receipt:
        fail("V14", "Recibo divergente, refazer a revisão")
    report["pode_revisar"] = not bool(issues)
    report["estado"] = (
        "parcial" if issues else ("completo" if args.confirm == receipt else "revisao")
    )
    return report


def main():
    try:
        r = verify(parse_args())
    except (OSError, ValueError, RecursionError, yaml.YAMLError) as exc:
        print(json.dumps({"estado": "erro", "motivo": type(exc).__name__}))
        return 2
    print(json.dumps(r, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if r["estado"] == "completo" else 1


if __name__ == "__main__":
    sys.exit(main())
