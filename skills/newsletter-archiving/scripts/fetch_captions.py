"""Obter uma única faixa WebVTT após aprovação. Nunca chamar pelo verificador."""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
if __package__:
    from . import newsletter_video as video
else:
    import newsletter_video as video


def fetch(vid, language, automatic):
    if not video.ID.fullmatch(vid) or not re.fullmatch(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*", language):
        raise ValueError("Identificador ou idioma inválido")
    folder = Path(tempfile.mkdtemp(prefix="newsletter-captions-")).resolve()
    command = [
        "yt-dlp", "--ignore-config", "--no-cache-dir", "--no-playlist",
        "--skip-download", "--no-overwrites", "--no-progress",
        "--write-auto-subs" if automatic else "--write-subs",
        "--sub-langs", language, "--sub-format", "vtt", "--sleep-subtitles", "6",
        "-o", vid + ".%(ext)s", "https://www.youtube.com/watch?v=" + vid,
    ]
    result = subprocess.run(command, cwd=folder, stdin=subprocess.DEVNULL,
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=150)
    if result.returncode:
        if b"429" in result.stderr:
            raise ValueError("Limite temporário do YouTube. Retomar depois.")
        raise ValueError("Falha na obtenção da legenda. Registrar pendência.")
    path = folder / f"{vid}.{language}.vtt"
    if path.is_symlink() or not path.is_file() or path.stat().st_size > video.LIMIT:
        raise ValueError("Faixa solicitada ausente ou inválida")
    raw = path.read_bytes()
    cues = video.parse_vtt(raw.decode("utf-8-sig"))
    return {"id": vid, "faixa": language, "automatica": automatic,
            "temporario": str(path), "falas": len(cues)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    parser.add_argument("--track", required=True, help="Faixa original exata, por exemplo pt-orig")
    parser.add_argument("--automatic", action="store_true")
    parser.add_argument("--approved", action="store_true", required=True,
                        help="Somente após aprovação explícita da legenda")
    args = parser.parse_args()
    try:
        print(json.dumps(fetch(args.id, args.track, args.automatic), ensure_ascii=False))
    except (OSError, subprocess.SubprocessError, UnicodeError):
        sys.exit("Legenda pendente. Conferir ferramenta, acesso e codificação.")
    except ValueError as err:
        sys.exit(str(err))


if __name__ == "__main__":
    main()
