"""Project-copy integration tests; these do not prove native host discovery."""
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]


class PublicPackageTests(unittest.TestCase):
    def test_helpers_run_in_each_project_layout_without_source_mutation(self):
        with tempfile.TemporaryDirectory(prefix="lesson-host-layout-") as temp:
            root = Path(temp)
            for host_dir in (".agents", ".claude", ".grok"):
                with self.subTest(host=host_dir):
                    project = root / ("project space " + host_dir[1:])
                    target = project / host_dir / "skills" / SOURCE.name
                    target.parent.mkdir(parents=True)
                    shutil.copytree(SOURCE, target, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
                    for page in target.rglob("*.md"):
                        prose = re.sub(r"```.*?```", "", page.read_text(), flags=re.S)
                        for link in re.findall(r"\]\(([^)]+)\)", prose):
                            if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", link) or link.startswith("#"):
                                continue
                            resolved = (page.parent / link.split("#")[0]).resolve()
                            resolved.relative_to(target.resolve())
                            self.assertTrue(resolved.exists(), str(page) + " -> " + link)
                    raw = project / "synthetic-asr.json"
                    raw.write_text(json.dumps({"segments":[{"start":0,"end":1,"text":"Frase sintética."},{"start":1,"end":2,"text":"Outra frase."}]}))
                    before = hashlib.sha256(raw.read_bytes()).hexdigest()
                    normal = project / "normal.json"
                    chunks = project / "chunks.json"
                    script = target / "scripts" / "transcript_tools.py"
                    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
                    commands = [
                        ["normalize","--input",str(raw),"--output",str(normal)],
                        ["chunk","--input",str(normal),"--output",str(chunks),"--max-chars","100"],
                        ["validate","--transcript",str(normal),"--chunks",str(chunks)]]
                    for args in commands:
                        p = subprocess.run([sys.executable,"-B",str(script),*args],cwd=project,env=env,text=True,capture_output=True)
                        self.assertEqual(p.returncode,0,p.stdout+p.stderr)
                    data = json.loads(p.stdout)
                    self.assertEqual(data["segments"],2)
                    self.assertFalse(data["fidelity_validated"])
                    self.assertEqual(hashlib.sha256(raw.read_bytes()).hexdigest(),before)

    def test_installation_copy_collision_preserves_existing_package(self):
        with tempfile.TemporaryDirectory(prefix="lesson-copy-collision-") as temp:
            target = Path(temp) / ".claude" / "skills" / SOURCE.name
            target.parent.mkdir(parents=True)
            shutil.copytree(SOURCE,target,ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
            before = (target / "SKILL.md").read_bytes()
            with self.assertRaises(FileExistsError):
                shutil.copytree(SOURCE,target,dirs_exist_ok=False)
            self.assertEqual((target / "SKILL.md").read_bytes(),before)


if __name__ == "__main__":
    unittest.main()
