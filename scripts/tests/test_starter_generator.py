"""Self-contained starter profile generator regression tests.

Tests use temporary directories and compare generated files byte-for-byte
against the original canonical blank kit. No real provider behavior is tested.
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from create_addf_starter import create, profile_files, SOURCE, ROOT
from validate_addf import inspect


class StarterProfileGenerationTests(unittest.TestCase):
    def test_both_profiles_preserve_all_essential_files_and_bytes(self):
        for profile in ("minimal", "standard"):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp:
                destination = Path(tmp) / "generated"
                names = create(profile, destination)
                self.assertEqual(set(names), set(profile_files(profile)))
                self.assertEqual(
                    {p.relative_to(destination).as_posix()
                     for p in destination.rglob("*") if p.is_file()},
                    set(names))
                for name in names:
                    self.assertEqual((SOURCE / name).read_bytes(),
                                     (destination / name).read_bytes())
                result = inspect(destination, profile=profile)
                self.assertNotEqual(result["status"], "FAIL", result["findings"])

    def test_generated_profiles_contain_agent_referenced_records(self):
        required = {
            "START_HERE.md", "DECISIONS.md", "QUESTIONS.md", "RISKS.md",
            "planning/sprints/sprint_001/retrospective.md",
            "planning/sprints/sprint_001/human_review.md",
        }
        for profile in ("minimal", "standard"):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp:
                target = Path(tmp) / "new-project"
                create(profile, target)
                self.assertTrue(all((target / name).is_file()
                                    for name in required))
                agents = (target / "AGENTS.md").read_text(encoding="utf-8")
                self.assertIn("DECISIONS.md", agents)
                self.assertIn("QUESTIONS.md", agents)
                self.assertIn("RISKS.md", agents)
                self.assertIn("retrospective.md", agents)
                self.assertIn("human_review.md", agents)
                self.assertIn("Permission Level [LEVEL] authorized.", agents)

    def test_profile_validator_rejects_missing_declared_memory_file(self):
        for profile in ("minimal", "standard"):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp) / "project"
                create(profile, dest)
                (dest / "DECISIONS.md").unlink()
                result = inspect(dest, profile=profile)
                self.assertEqual(result["status"], "FAIL")
                self.assertTrue(any(x["code"] == "MISSING_FILE" and
                                    x["file"] == "DECISIONS.md"
                                    for x in result["findings"]))

    def test_does_not_overwrite_existing_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp) / "existing"
            destination.mkdir()
            keep = destination / "SECURITY.md"
            keep.write_text("user settings must remain\n", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                create("minimal", destination)
            self.assertEqual(keep.read_text(encoding="utf-8"),
                             "user settings must remain\n")

    def test_rejects_repository_destination(self):
        with self.assertRaises(ValueError):
            create("minimal", ROOT / "starter-kit" / "GENERATED_TEST_PROJECT")

    def test_rejects_unsupported_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                create("gaming", Path(tmp) / "generated")

    def test_minimal_is_subset_of_standard(self):
        self.assertTrue(set(profile_files("minimal")).issubset(
            set(profile_files("standard"))))


if __name__ == "__main__":
    unittest.main()
