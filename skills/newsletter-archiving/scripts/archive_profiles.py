"""Perfil declarativo de leitura. Sem macros, rede ou escrita."""
from dataclasses import dataclass
import json
import re
import unicodedata

KEYS = ("title", "author", "source", "origin", "related", "links", "tags")
HEADINGS = ("Key Ideas", "What I Take From It", "Content")
TRANSCRIPT = ("Source", "Key Points", "Transcript")


def unique(items):
    d = {}
    for key, value in items:
        if key in d:
            raise ValueError("propriedade repetida")
        d[key] = value
    return d


def names(items, count):
    if (not isinstance(items, list) or len(items) != count or
            any(not isinstance(x, str) or x != x.strip() or
                not re.fullmatch(r"[\w][\w .-]{0,63}", x) for x in items) or
            len({unicodedata.normalize("NFC", x).casefold() for x in items}) != count):
        raise ValueError("nomes inválidos ou repetidos")
    return tuple(items)


@dataclass(frozen=True)
class Profile:
    name: str
    folder: str
    fields: dict
    sections: tuple
    transcript: tuple

    @property
    def native(self):
        return self.name == "infinityos"

    def normalize(self, data, body, transcription=False):
        if self.native:
            return data, body
        meta = {k: data[v] for k, v in self.fields.items() if v in data}
        if not all(isinstance(k, str) for k in data):
            raise ValueError("chave inválida")
        for k in ("author", "source"):
            if isinstance(meta.get(k), str):
                meta[k] = [meta[k]]
        expected = self.transcript if transcription else self.sections
        original = TRANSCRIPT if transcription else HEADINGS
        mapping = dict(zip(expected, original))
        for label in original:
            if label not in expected and re.search(r"(?m)^## " + re.escape(label) + r"[ \t]*$", body):
                raise ValueError("seção reservada em conflito")
        body = re.sub(r"(?m)^## (.+?)[ \t]*$",
                      lambda m: "## " + mapping[m[1]] if m[1] in mapping else m[0], body)
        return meta, body

    def valid(self, meta):
        def listed(value):
            return isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value)
        return (isinstance(meta.get("title"), str) and bool(meta["title"].strip())
                and "\n" not in meta["title"] and listed(meta.get("author"))
                and bool(meta["author"]) and listed(meta.get("source")) and len(meta["source"]) == 1
                and meta.get("origin") in ("third-party", "hybrid")
                and all(meta.get(k) is None or listed(meta[k]) for k in ("related", "links", "tags")))


def load(name, raw=None):
    if name in ("universal", "infinityos") and raw is None:
        return Profile(name, "persons" if name == "infinityos" else "Newsletters",
                       dict(zip(KEYS, KEYS)), HEADINGS, TRANSCRIPT)
    if name != "custom" or not raw or len(raw) > 32768:
        raise ValueError("mapa incompatível")
    spec = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(spec, dict) or set(spec) != {"folder", "fields", "sections", "transcript"}:
        raise ValueError("estrutura do mapa")
    folder = spec["folder"]
    if not isinstance(folder, str) or len(folder) > 240:
        raise ValueError("pasta inválida")
    for part in folder.split("/"):
        names([part], 1)
    fields = spec["fields"]
    if not isinstance(fields, dict) or set(fields) != set(KEYS):
        raise ValueError("campos inválidos")
    names(list(fields.values()), len(KEYS))
    return Profile(name, folder, fields, names(spec["sections"], 3), names(spec["transcript"], 3))
