import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class TemplateFieldTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.script = root / "scripts" / "generate_levels.py"
        self.script.parent.mkdir()
        shutil.copyfile(Path(__file__).resolve().parents[1] / "scripts" / self.script.name, self.script)
        source = root / "LevelsSource"
        self.template = source / "templates" / "invoice.txt"
        self.template.parent.mkdir(parents=True)
        spec = {
            "templates": [{
                "template_file": "invoice.txt", "id_prefix": "invoice",
                "name": "Invoice", "description": "Enter total", "category": "Data",
            }],
        }
        self.spec = source / "spec.json"
        self.spec.write_text(json.dumps(spec))
        self.output = root / "levels.json"

    def generate(self, text):
        self.template.write_text(text)
        return subprocess.run(
            [sys.executable, self.script, "--validate", "--output", self.output],
            capture_output=True, text=True,
        )

    def test_malformed_field_cannot_replace_a_valid_invoice(self):
        result = self.generate("Total {{AMOUNT}}")
        self.assertEqual(result.returncode, 0, result.stderr)
        previous = self.output.read_bytes()
        for field in ("{{amount}}", "{{ AMOUNT2 }}", "{{Unit_Price}}"):
            with self.subTest(field=field):
                result = self.generate("Unit {{AMOUNT}} Total " + field)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("invoice.txt", result.stderr)
                self.assertIn(field, result.stderr)
                self.assertEqual(self.output.read_bytes(), previous)

    def test_spaced_field_and_literal_braces(self):
        result = self.generate("{USD} {{ AMOUNT }}")
        self.assertEqual(result.returncode, 0, result.stderr)
        [level] = json.loads(self.output.read_text())
        self.assertRegex(level["fixedText"], r"^\{USD\} \$\d+\.\d{2}$")

    def test_static_text_can_teach_literal_template_syntax(self):
        spec = {"static_levels": [{
            "id": "braces", "name": "Braces", "description": "Type a field",
            "fixedText": "{{amount}}", "wordLengthRange": [1, 1],
        }]}
        self.spec.write_text(json.dumps(spec))
        result = self.generate("Unused")
        self.assertEqual(result.returncode, 0, result.stderr)
        [level] = json.loads(self.output.read_text())
        self.assertEqual(level["fixedText"], "{{amount}}")
