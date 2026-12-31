import json
import tempfile
import unittest
from pathlib import Path
from nexora.core import generate_script, adapt_content, audit_references
from nexora.pipeline import build_project

class CoreTests(unittest.TestCase):
    def test_script_scenes_and_validation(self):
        result = generate_script("The Roman Empire", scene_count=4)
        self.assertEqual(len(result["scenes"]), 4)
        self.assertEqual(result["scenes"][0]["number"], 1)
        with self.assertRaises(ValueError):
            generate_script("")

    def test_adaptation_targets_platforms(self):
        result = adapt_content("Black holes", "They are regions of spacetime.")
        self.assertIn("youtube", result)
        self.assertIn("instagram", result)
        self.assertIn("shorts", result)

    def test_reference_audit_flags_unsourced_claim(self):
        result = audit_references([{"claim": "Example claim"}])
        self.assertFalse(result["ready_to_publish"])
        self.assertFalse(result["results"][0]["has_source"])

    def test_pipeline_writes_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = build_project("Volcanoes", tmp, scene_count=2)
            data = json.loads(Path(path).read_text(encoding="utf-8"))
            self.assertEqual(data["topic"], "Volcanoes")
            self.assertEqual(len(data["scenes"]), 2)

if __name__ == "__main__":
    unittest.main()
