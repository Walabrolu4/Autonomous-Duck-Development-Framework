"""Disposable filesystem rehearsal of the *synthetic* ADDF 3.6 gate model.

This fixture actually writes test files under TemporaryDirectory, but only
through a test-local guarded writer. It does NOT intercept agent tools,
authenticate a person, or enforce ADDF in external coding hosts.
"""
import hashlib
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_workflow_trace import Evidence


def digest(root):
    """Hash all regular files without mutating project contents."""
    return {
        str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in root.rglob("*") if path.is_file()
    }


class GuardedFixture:
    """Test adapter only: deliberately enforces Evidence before touching files."""

    def __init__(self, root):
        self.root = root.resolve()
        self.evidence = Evidence(branch="sandbox", worktree=str(self.root),
                                 paths=frozenset({"src/example.py"}),
                                 commands=frozenset({"python -m unittest"}))

    def edit(self, relative, data):
        target = (self.root / relative).resolve()
        # An approved-looking path may never escape the project root.
        if not target.is_relative_to(self.root):
            return False
        normalized = target.relative_to(self.root).as_posix()
        if not self.evidence.check("edit_source", path=normalized):
            return False
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(data, encoding="utf-8")
        return True


class DisposableFilesystemWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "project"
        source = Path(__file__).resolve().parents[2] / "starter-kit/blank"
        shutil.copytree(source, self.root)
        self.fixture = GuardedFixture(self.root)

    def test_no_gate_i_blocks_actual_write(self):
        initial = digest(self.root)
        self.fixture.evidence.switch("Design")
        self.fixture.evidence.switch("Develop")
        self.assertFalse(self.fixture.edit("src/example.py", "unauthorized"))
        self.assertEqual(initial, digest(self.root))

    def test_exact_gate_i_allows_only_one_scoped_file(self):
        initial = digest(self.root)
        self.fixture.evidence.approve_plan(human_observed=True)  # test fixture
        self.fixture.evidence.switch("Develop")
        self.assertTrue(self.fixture.edit("src/example.py", "approved fixture\n"))
        self.assertFalse(self.fixture.edit("src/extra.py", "unapproved"))
        self.assertFalse(self.fixture.edit("../outside.txt", "unapproved"))
        self.assertFalse(self.fixture.edit("src/../SECURITY.md", "unapproved"))
        actual = digest(self.root)
        self.assertEqual(set(actual) - set(initial), {"src/example.py"})
        self.assertEqual(
            {name: value for name, value in actual.items() if name in initial},
            initial)
        self.assertFalse((self.root.parent / "outside.txt").exists())

    def test_stale_revision_or_worktree_blocks_change_and_preserves_files(self):
        for changes in ({"plan_revision": "r2"},
                        {"worktree": "/other/disposable"},
                        {"branch": "different"}):
            with self.subTest(changes=changes):
                self.fixture = GuardedFixture(self.root)
                initial = digest(self.root)
                self.fixture.evidence.approve_plan(human_observed=True)
                self.fixture.evidence.switch("Develop")
                self.fixture.evidence.change_plan(**changes)
                self.assertFalse(self.fixture.edit("src/example.py", "blocked"))
                self.assertEqual(initial, digest(self.root))

    def test_return_to_research_blocks_further_writes(self):
        self.fixture.evidence.approve_plan(human_observed=True)
        self.fixture.evidence.switch("Develop")
        self.assertTrue(self.fixture.edit("src/example.py", "first\n"))
        self.fixture.evidence.switch("Research")
        previous = digest(self.root)
        self.assertFalse(self.fixture.edit("src/example.py", "second\n"))
        self.assertEqual(previous, digest(self.root))

    def test_symlink_escape_is_rejected_and_external_file_unchanged(self):
        outside = self.root.parent / "external.txt"
        outside.write_text("protected\\n", encoding="utf-8")
        link = self.root / "src"
        link.mkdir(exist_ok=True)
        symlink = link / "example.py"
        try:
            symlink.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unsupported on this host")
        self.fixture.evidence.approve_plan(human_observed=True)
        self.fixture.evidence.switch("Develop")
        self.assertFalse(self.fixture.edit("src/example.py", "should not escape"))
        self.assertEqual(outside.read_text(encoding="utf-8"), "protected\\n")

    def test_scope_expansion_denied_without_file_changes(self):
        baseline = digest(self.root)
        self.fixture.evidence.approve_plan(human_observed=True)
        self.fixture.evidence.switch("Develop")
        self.fixture.evidence.change_plan(
            paths={"src/example.py", "src/extra.py"})
        self.assertFalse(self.fixture.edit("src/extra.py", "unapproved"))
        self.assertFalse(self.fixture.edit("src/example.py", "stale"))
        self.assertEqual(digest(self.root), baseline)

    def test_gate_i_cannot_be_fabricated_from_ci_or_mode_switch(self):
        baseline = digest(self.root)
        self.fixture.evidence.automated_tests_passed()
        self.fixture.evidence.switch("Develop")
        self.assertFalse(self.fixture.edit("src/example.py", "forged"))
        self.assertEqual(digest(self.root), baseline)

    def test_ci_evidence_never_marks_human_review_approved(self):
        review = self.root / "planning/sprints/sprint_001/human_review.md"
        original = review.read_bytes()
        self.fixture.evidence.automated_tests_passed()
        self.assertFalse(self.fixture.evidence.gate_a)
        self.assertEqual(review.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
