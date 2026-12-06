#!/usr/bin/env python3
"""Offline migration integrity checks; not a host runtime test."""
import hashlib
import pathlib
import re
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASELINE = {
    "skills/strategic-compact/SKILL.md": "1a23cf8f713e8c156e7bd529849619a77a131923",
    "skills/eval-harness/SKILL.md": "3c6ea5c21acf48948f10adb38bd57204c2a48070",
    "skills/iterative-retrieval/SKILL.md": "1a0c408f97eaae281b96698375d424b2b4fcf06f",
    "skills/strategic-compact/suggest-compact.sh": "ea14920e46ef8990d3c61091a8f88429d3ca6902",
    "LICENSE": "269ca1997443765ed9c584c3929424630425f809",
    "skills/iterative-retrieval/LICENSE": "269ca1997443765ed9c584c3929424630425f809",
}
def blob_id(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

class MigrationTests(unittest.TestCase):
    def test_baseline_blobs(self):
        for path, expected in BASELINE.items():
            with self.subTest(path=path):
                self.assertEqual(blob_id((ROOT / path).read_bytes()), expected)

    def test_skill_names(self):
        names = []
        for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"))
            front = text.split("---", 2)[1]
            matches = re.findall(r"^name:\s*([a-z0-9-]+)\s*$", front, re.M)
            self.assertEqual(matches, [path.parent.name])
            self.assertRegex(front, r"(?m)^description:\s*\S")
            names.extend(matches)
        self.assertCountEqual(names, ["strategic-compact", "eval-harness", "iterative-retrieval"])

    def test_license(self):
        self.assertEqual((ROOT / "LICENSE").read_bytes(),
                         (ROOT / "skills/iterative-retrieval/LICENSE").read_bytes())

    def test_shell_syntax(self):
        subprocess.run(["bash", "-n", str(ROOT / "skills/strategic-compact/suggest-compact.sh")], check=True)

    def test_upstream_ancestry(self):
        for sha in ("f2c0331fe4e6fd77ded55336334d4cf4192297fa",
                    "c1b5f654db97a167d92ffd9903ce67033d440809",
                    "2e01a319fc9198741bbf85763e74f25ef666a27d"):
            with self.subTest(sha=sha):
                subprocess.run(["git", "merge-base", "--is-ancestor", sha, "HEAD"], cwd=ROOT, check=True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
