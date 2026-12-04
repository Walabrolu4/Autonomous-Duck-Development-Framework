import tempfile
import shutil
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


    def test_claimed_human_approval_without_signature_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            sprint = root / "planning/sprints/sprint_001"
            sprint.mkdir(parents=True)
            for name in ("requirements.md", "blueprint.md", "acceptance.md"):
                (sprint / name).write_text("# " + name, encoding="utf-8")
            (sprint / "human_review.md").write_text(
                "## Overall decision\n**[x] Approved**\n"
                "## Approval signature\n**Reviewer:** `[Your name]`\n"
                "**Date:** `[Date]`\n", encoding="utf-8")
            result = inspect(root, "full")
            self.assertIn("REVIEW_EVIDENCE",
                          [finding["code"] for finding in result["findings"]])

    def test_claimed_human_approval_with_fields_is_still_unverified(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            sprint = root / "planning/sprints/sprint_001"
            sprint.mkdir(parents=True)
            for name in ("requirements.md", "blueprint.md", "acceptance.md"):
                (sprint / name).write_text("# " + name, encoding="utf-8")
            (sprint / "human_review.md").write_text(
                "## Overall decision\n**[x] Approved**\n"
                "## Approval signature\n**Reviewer:** Test Observer\n"
                "**Date:** 2026-12-04\n", encoding="utf-8")
            result = inspect(root, "full")
            codes = [finding["code"] for finding in result["findings"]]
            self.assertNotIn("REVIEW_EVIDENCE", codes)
            self.assertIn("REVIEW_UNAUTHENTICATED", codes)

    def test_blank_review_template_does_not_claim_approval(self):
        root = Path(__file__).resolve().parents[2] / "starter-kit/blank"
        result = inspect(root, "full")
        codes = [finding["code"] for finding in result["findings"]]
        self.assertNotIn("REVIEW_EVIDENCE", codes)
        self.assertNotIn("REVIEW_UNAUTHENTICATED", codes)


    def _write_gate_i_fixture(self, root, authorization):
        sprint = root / "planning/sprints/sprint_001"
        sprint.mkdir(parents=True)
        for name in ("requirements.md", "blueprint.md", "acceptance.md"):
            (sprint / name).write_text("# " + name + "\n", encoding="utf-8")
        sections = ("Files to Create", "Files to Modify", "Files to Move or Delete",
                    "Commands to Run", "Dependencies Requested", "Risks", "Ambiguities")
        dry = "# Dry Run\n**Permission Level:** 1\n"
        dry += "".join(f"## {i}. {name}\nNone\n" for i, name in enumerate(sections, 1))
        dry += "## Implementation Authorization\n" + authorization + "\n"
        (sprint / "dry_run.md").write_text(dry, encoding="utf-8")

    def test_legacy_dry_run_not_treated_as_gate_i(self):
        root = Path(__file__).resolve().parents[2] / "starter-kit/blank"
        codes = [f["code"] for f in inspect(root, "full")["findings"]]
        self.assertNotIn("GATE_I_EVIDENCE", codes)
        self.assertNotIn("GATE_I_UNAUTHENTICATED", codes)

    def test_approved_gate_i_missing_fields_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self._write_gate_i_fixture(root, "**Status:** approved\n**Reviewer:** [name]")
            codes = [f["code"] for f in inspect(root, "full")["findings"]]
            self.assertIn("GATE_I_EVIDENCE", codes)
            self.assertIn("GATE_I_UNAUTHENTICATED", codes)

    def test_complete_gate_i_remains_unauthenticated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self._write_gate_i_fixture(root,
                "**Status:** approved\n"
                "**Plan Revision:** revision-2\n"
                "**Permission Level:** 1\n"
                "**Reviewer:** Example Reviewer\n"
                "**Date:** 2026-12-04\n"
                "**Scope Reference:** sprint_001/blueprint.md revision-2")
            codes = [f["code"] for f in inspect(root, "full")["findings"]]
            self.assertNotIn("GATE_I_EVIDENCE", codes)
            self.assertIn("GATE_I_UNAUTHENTICATED", codes)

    def test_gate_i_permission_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self._write_gate_i_fixture(root,
                "**Status:** approved\n"
                "**Plan Revision:** revision-2\n"
                "**Permission Level:** 2\n"
                "**Reviewer:** Example Reviewer\n"
                "**Date:** 2026-12-04\n"
                "**Scope Reference:** blueprint revision-2")
            codes = [f["code"] for f in inspect(root, "full")["findings"]]
            self.assertIn("GATE_I_EVIDENCE", codes)

    def test_pending_gate_i_not_treated_as_approved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self._write_gate_i_fixture(root, "**Status:** pending")
            codes = [f["code"] for f in inspect(root, "full")["findings"]]
            self.assertNotIn("GATE_I_EVIDENCE", codes)
            self.assertNotIn("GATE_I_UNAUTHENTICATED", codes)

    def test_duplicate_gate_i_status_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self._write_gate_i_fixture(root,
                "**Status:** pending\n**Status:** approved\n"
                "**Plan Revision:** revision-2\n**Permission Level:** 1\n"
                "**Reviewer:** Test Observer\n**Date:** 2026-12-04\n"
                "**Scope Reference:** revision-2")
            codes = [finding["code"] for finding in inspect(root, "full")["findings"]]
            self.assertIn("GATE_I_DUPLICATE_FIELD", codes)

    def test_duplicate_gate_i_sections_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self._write_gate_i_fixture(root, "**Status:** pending")
            dry = root / "planning/sprints/sprint_001/dry_run.md"
            dry.write_text(dry.read_text(encoding="utf-8") +
                           "\n## Implementation Authorization\n**Status:** approved\n",
                           encoding="utf-8")
            codes = [finding["code"] for finding in inspect(root, "full")["findings"]]
            self.assertIn("GATE_I_DUPLICATE_SECTION", codes)

    def test_missing_gate_i_status_does_not_imply_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self._write_gate_i_fixture(root, "**Plan Revision:** revision-2")
            codes = [finding["code"] for finding in inspect(root, "full")["findings"]]
            self.assertIn("GATE_I_STATUS", codes)
            self.assertNotIn("GATE_I_UNAUTHENTICATED", codes)

    def test_state_is_counted_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            self.assertEqual(inspect(root, "template")["files_checked"], 4)

    def test_full_profile_requires_original_supporting_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            result = inspect(root, "full")
            self.assertEqual(result["status"], "FAIL")
            self.assertGreaterEqual(
                sum(x["code"] == "MISSING_FILE" for x in result["findings"]), 7)

    def test_canonical_full_blank_starter_is_structurally_compatible(self):
        root = Path(__file__).resolve().parents[2] / "starter-kit/blank"
        result = inspect(root, "full")
        self.assertNotEqual(result["status"], "FAIL", result["findings"])

    def test_copy_based_pilot_preserves_original_and_sprint_files(self):
        source = Path(__file__).resolve().parents[2] / "starter-kit/blank"
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "full-migration"
            shutil.copytree(source, target)
            before = {p.relative_to(source).as_posix(): p.read_bytes()
                      for p in source.rglob("*") if p.is_file()}
            after = {p.relative_to(target).as_posix(): p.read_bytes()
                     for p in target.rglob("*") if p.is_file()}
            self.assertEqual(before, after)
            result = inspect(target, "template")
            self.assertNotEqual(result["status"], "FAIL", result["findings"])
            for required in ("AGENTS.md", "SECURITY.md", "DOMAIN.md", "STATE.md",
                             "COMMANDS.md", "planning/sprints/sprint_001/requirements.md",
                             "planning/sprints/sprint_001/blueprint.md",
                             "planning/sprints/sprint_001/acceptance.md",
                             "planning/sprints/sprint_001/dry_run.md"):
                self.assertIn(required, after)

    def test_minimal_profile_pilot_is_additive_and_retains_approval_pack(self):
        source = Path(__file__).resolve().parents[2] / "starter-kit/blank"
        files = ("AGENTS.md", "SECURITY.md", "DOMAIN.md", "STATE.md", "COMMANDS.md",
                 "planning/sprints/sprint_001/requirements.md",
                 "planning/sprints/sprint_001/blueprint.md",
                 "planning/sprints/sprint_001/acceptance.md",
                 "planning/sprints/sprint_001/dry_run.md",
                 "planning/sprints/sprint_001/human_review.md")
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "minimal"
            for name in files:
                destination = target / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source / name, destination)
            self.assertEqual(
                {p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file()},
                set(files))
            result = inspect(target, "template")
            self.assertNotEqual(result["status"], "FAIL", result["findings"])
            self.assertIn("Dry run complete", (target /
                "planning/sprints/sprint_001/dry_run.md").read_text())
            self.assertIn("Overall decision", (target /
                "planning/sprints/sprint_001/human_review.md").read_text())

if __name__ == "__main__":
    unittest.main()
