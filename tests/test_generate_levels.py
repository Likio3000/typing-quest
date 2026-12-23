import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class LevelCatalogTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.script = root / "scripts" / "generate_levels.py"
        self.script.parent.mkdir()
        shutil.copyfile(Path(__file__).resolve().parents[1] / "scripts" / self.script.name, self.script)
        source = root / "LevelsSource"
        self.words = source / "wordlists" / "words.txt"
        self.words.parent.mkdir(parents=True)
        self.words.write_text("red\nblue\n")
        spec = {
            "target_count": 2,
            "wordlists": [{
                "id_prefix": "colors", "name": "Colors", "description": "Type colors",
                "category": "words", "wordlist_file": "words.txt",
                "variants": 2, "target_lengths": [12],
            }],
        }
        self.spec = source / "spec.json"
        self.spec.write_text(json.dumps(spec))
        self.output = root / "levels.json"

    def generate(self, *args):
        return subprocess.run(
            [sys.executable, self.script, "--validate", "--output", self.output, *args],
            capture_output=True, text=True,
        )

    def test_empty_source_cannot_replace_a_valid_catalog(self):
        result = self.generate()
        self.assertEqual(result.returncode, 0, result.stderr)
        previous = self.output.read_bytes()
        self.assertEqual(len(json.loads(previous)), 2)
        self.words.write_text("# no words left\n")
        result = self.generate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("generated 0 levels, target_count is 2", result.stderr)
        self.assertEqual(self.output.read_bytes(), previous)

    def test_explicit_preview_can_be_shorter_than_the_catalog(self):
        result = self.generate("--count", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("target_count", result.stderr)
        self.assertEqual([row["id"] for row in json.loads(self.output.read_text())], ["colors-001"])

    def test_preview_cannot_hide_an_extra_variant(self):
        spec = json.loads(self.spec.read_text())
        spec["wordlists"][0]["variants"] = 3
        self.spec.write_text(json.dumps(spec))
        result = self.generate("--count", "2")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("generated 3 levels, target_count is 2", result.stderr)
        self.assertFalse(self.output.exists())
