import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_addf import inspect


class OriginalAddfContractTests(unittest.TestCase):
    def make_project(self, base):
        for name in ("AGENTS.md", "DOMAIN.md", "SECURITY.md"):
            (base / name).write_text("# " + name + "\n", encoding="utf-8")
        (base / "STATE.md").write_text(
            "# STATE\n" + "\n".join(
                f"**{name}:** None" for name in
                ("Active Scale", "Current Mode", "Active Release", "Active Feature",
                 "Active Sprint", "Current Status", "Next Step")), encoding="utf-8")

    def test_valid_core_and_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self.assertEqual(inspect(root, "template")["status"], "PASS")

    def test_missing_security_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            (root / "SECURITY.md").unlink()
            result = inspect(root, "template")
            self.assertEqual(result["status"], "FAIL")
            self.assertIn("MISSING_FILE", [x["code"] for x in result["findings"]])

    def test_sprint_missing_approval_documents_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            (root / "planning/sprints/sprint_001").mkdir(parents=True)
            result = inspect(root, "template")
            self.assertEqual(result["status"], "FAIL")

    def test_dry_run_requires_all_seven_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            sp = root / "planning/sprints/sprint_001"
            sp.mkdir(parents=True)
            for name in ("requirements.md", "blueprint.md", "acceptance.md"):
                (sp / name).write_text("# " + name, encoding="utf-8")
            (sp / "dry_run.md").write_text("## 1. Files to Create\n", encoding="utf-8")
            result = inspect(root, "template")
            self.assertEqual(result["status"], "FAIL")
            self.assertIn("DRY_SECTION", [x["code"] for x in result["findings"]])


if __name__ == "__main__":
    unittest.main()
