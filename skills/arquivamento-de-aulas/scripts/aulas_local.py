#!/usr/bin/env python3
"""Read-only local media inventory; JSON to stdout, no model imports or network."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def preflight():
    names = ("ffmpeg", "ffprobe", "whisper", "mlx_whisper", "whisper-cli",
             "yt-dlp", "dl", "dl-export", "rsync", "shasum", "codex", "claude", "grok")
    commands = {}
    for name in names:
        executable = shutil.which(name)
        item = {"path": executable, "runtime_tested": False}
        if executable:
            try:
                with Path(executable).open("rb") as handle:
                    first = handle.readline(256)
                if first.startswith(b"#!"):
                    item["shebang"] = first.decode("utf-8", errors="replace").strip()
            except OSError:
                pass
        commands[name] = item
    caches = []
    whisper = Path.home() / ".cache/whisper"
    if whisper.is_dir():
        caches.extend(str(p) for p in sorted(whisper.glob("*.pt")) if p.is_file())
    hub = Path.home() / ".cache/huggingface/hub"
    if hub.is_dir():
        for model in sorted(hub.glob("models--*whisper*")):
            snapshots = model / "snapshots"
            if snapshots.is_dir():
                caches.extend(str(p) for p in sorted(snapshots.iterdir()) if p.is_dir())
    return {"python": sys.executable, "commands": commands,
            "model_cache_candidates": caches, "models_validated": False}


def inspect_file(path, with_hash):
    item = {"path": str(path.absolute())}
    try:
        if not path.is_file():
            raise ValueError("not a regular file")
        if path.suffix.lower() in (".part", ".crdownload", ".tmp"):
            raise ValueError("partial file: await transfer completion")
        before = path.stat()
        item["bytes"] = before.st_size
        item["mtime_ns"] = before.st_mtime_ns
        if not before.st_size:
            raise ValueError("empty file")
        command = shutil.which("ffprobe")
        if not command:
            raise ValueError("ffprobe unavailable")
        result = subprocess.run(
            [command, "-v", "error", "-show_entries",
             "format=duration,size:stream=index,codec_type,codec_name,sample_rate,channels",
             "-of", "json", str(path.absolute())],
            capture_output=True, text=True, timeout=120, check=False)
        if result.returncode:
            raise ValueError("ffprobe failed: " + result.stderr.strip()[:500])
        item["media"] = json.loads(result.stdout)
        if not item["media"].get("streams"):
            raise ValueError("no media streams found")
        if with_hash:
            digest = hashlib.sha256()
            with path.open("rb") as handle:
                for block in iter(lambda: handle.read(1024 * 1024), b""):
                    digest.update(block)
            item["sha256"] = digest.hexdigest()
        after = path.stat()
        if (before.st_size, before.st_mtime_ns, before.st_ino, before.st_dev) != (
                after.st_size, after.st_mtime_ns, after.st_ino, after.st_dev):
            item.pop("sha256", None)
            raise ValueError("file changed during inspection; retry after completion")
        item["inspection"] = "ok"
        item["content_reviewed"] = False
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        item["inspection"] = "failed"
        item["error"] = str(exc)
    return item


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    subs.add_parser("preflight", help="discover executables and model cache candidates")
    inspect = subs.add_parser("inspect", help="inspect explicit media files")
    inspect.add_argument("--sha256", action="store_true")
    inspect.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    if args.action == "preflight":
        report = preflight()
        failed = False
    else:
        items = [inspect_file(p.expanduser(), args.sha256) for p in args.files]
        report = {"files": items, "count": len(items),
                  "failed": sum(i["inspection"] == "failed" for i in items)}
        failed = report["failed"] > 0
    report["observed_at"] = datetime.now(timezone.utc).isoformat()
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
