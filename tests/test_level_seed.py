"""Exercise the level generator in separate processes with a synthetic recipe."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class LevelSeedTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.script = root / "scripts" / "generate_levels.py"
        self.script.parent.mkdir()
        shutil.copyfile(Path(__file__).resolve().parents[1] / "scripts" / self.script.name, self.script)
        source = root / "LevelsSource"
        (source / "templates").mkdir(parents=True)
        (source / "templates" / "order.txt").write_text("Order {{ID}} for {{AMOUNT}}")
        self.spec = source / "spec.json"
        self.output = root / "levels.json"

    def run_recipe(self, settings, *args):
        template = {
            "id_prefix": "order", "template_file": "order.txt", "variants": 3,
            "name": "Order", "description": "Type an order", "category": "Data",
        }
        self.spec.write_text(json.dumps({"templates": [template], **settings}))
        return subprocess.run(
            [sys.executable, self.script, "--validate", "--output", self.output, *args],
            capture_output=True, text=True,
        )

    def test_null_seed_cannot_overwrite_the_catalog(self):
        result = self.run_recipe({"seed": 42})
        self.assertEqual(result.returncode, 0, result.stderr)
        previous = self.output.read_bytes()
        result = self.run_recipe({"seed": None})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--seed", result.stderr)
        self.assertEqual(self.output.read_bytes(), previous)

    def test_default_and_explicit_zero_replay_the_same_orders(self):
        result = self.run_recipe({})
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = self.output.read_bytes()
        self.assertEqual(len(json.loads(expected)), 3)
        for settings, args in [({}, []), ({"seed": 0}, []), ({"seed": None}, ["--seed", "0"])]:
            with self.subTest(settings=settings, args=args):
                self.output.unlink()
                result = self.run_recipe(settings, *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(self.output.read_bytes(), expected)
