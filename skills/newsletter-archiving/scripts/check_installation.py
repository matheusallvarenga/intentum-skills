"""Diagnóstico offline da unidade. Não importa o verificador ou os testes."""
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys

FILES = (
    "SKILL.md", "agents/openai.yaml", "references/archiving.md",
    "references/infinityos.md", "references/review.md", "references/videos.md",
    "scripts/verify_archive.py", "scripts/newsletter_video.py",
    "scripts/fetch_captions.py", "scripts/check_installation.py",
    "tests/test_verify_archive.py", "tests/test_video.py", "tests/test_installation.py",
    "tests/test_portable.py", "tests/test_profiles.py", "scripts/archive_profiles.py",
    "references/custom.example.json", "references/profiles.md", "VERSION",
)
PDF = ("pdfinfo", "pdftotext", "pdfimages")


def inspect_installation(root):
    hashes, blocked = {}, {}
    for name in FILES:
        path = root / name
        try:
            target = path.resolve(strict=True)
            if not target.is_relative_to(root) or not target.is_file():
                raise ValueError("invalid target")
            data = target.read_bytes()
            if not data:
                raise ValueError("empty file")
            hashes[name] = hashlib.sha256(data).hexdigest()
        except (OSError, RuntimeError, ValueError) as exc:
            blocked[name] = type(exc).__name__
    try:
        yaml = importlib.util.find_spec("yaml") is not None
    except (ImportError, OSError, ValueError):
        yaml = False
    deps = {"python_3_10": sys.version_info >= (3, 10), "yaml": yaml}
    deps.update({tool: bool(shutil.which(tool)) for tool in PDF})
    return {
        "arquivos_indisponiveis": blocked,
        "assinatura": hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest(),
        "sha256": hashes,
        "dependencias_detectadas": deps,
        "coletor_opcional_detectado": bool(shutil.which("yt-dlp")),
        "estado": "pendente" if blocked or not all(deps.values()) else "pre_requisitos_detectados",
        "descoberta_nativa": "nao_avaliada",
        "testes": "nao_executados",
    }


if __name__ == "__main__":
    try:
        result = inspect_installation(Path(__file__).resolve(strict=True).parents[1])
    except (OSError, RuntimeError, ValueError) as exc:
        result = {"estado": "pendente", "motivo": type(exc).__name__}
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    sys.exit(int(result["estado"] == "pendente"))
