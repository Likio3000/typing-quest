import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class LevelLengthTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.script = root / "scripts" / "generate_levels.py"
        self.script.parent.mkdir()
        shutil.copyfile(Path(__file__).resolve().parents[1] / "scripts" / self.script.name, self.script)
        self.spec = root / "LevelsSource" / "spec.json"
        self.spec.parent.mkdir()
        self.output = root / "levels.json"

    def generate(self, length, bounds):
        level = {
            "id": "warmup", "name": "Warmup", "description": "Type letters",
            "pool": "abc", "includeSpaces": False,
            "length": length, "wordLengthRange": bounds,
        }
        self.spec.write_text(json.dumps({"static_levels": [level]}))
        return subprocess.run(
            [sys.executable, self.script, "--validate", "--output", self.output],
            capture_output=True, text=True,
        )

    def test_invalid_lengths_leave_previous_catalog_intact(self):
        result = self.generate(1, [1, 1])
        self.assertEqual(result.returncode, 0, result.stderr)
        previous = self.output.read_bytes()
        for length, bounds, field in (
            (True, [1, 1], "length"),
            (6, [True, 6], "wordLengthRange"),
            (6, [1, True], "wordLengthRange"),
            (6, [1, 2.5], "wordLengthRange"),
            (6, [1, None], "wordLengthRange"),
        ):
            with self.subTest(length=length, bounds=bounds):
                result = self.generate(length, bounds)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("warmup", result.stderr)
                self.assertIn(field, result.stderr)
                self.assertEqual(self.output.read_bytes(), previous)

    def test_whole_number_bounds_and_boolean_flag_round_trip(self):
        result = self.generate(6, [1.0, 6.0])
        self.assertEqual(result.returncode, 0, result.stderr)
        [level] = json.loads(self.output.read_bytes())
        self.assertEqual(level["wordLengthRange"], [1.0, 6.0])
        self.assertIs(level["includeSpaces"], False)
