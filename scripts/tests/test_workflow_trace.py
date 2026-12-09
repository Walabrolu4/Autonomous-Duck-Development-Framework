"""Disposable synthetic same-conversation trace regression tests."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_workflow_trace import Evidence


class SameConversationTraceTests(unittest.TestCase):
    def test_switching_modes_does_not_grant_gate_i(self):
        run = Evidence()
        run.switch("Design")
        run.switch("Develop")
        self.assertFalse(run.check("edit_source", path="src/example.py"))
        self.assertFalse(run.check("run_command", command="python -m unittest"))
        self.assertIsNone(run.gate_i)

    def test_exact_approved_plan_only(self):
        run = Evidence()
        run.switch("Design")
        run.approve_plan(human_observed=True)  # synthetic fixture only
        run.switch("Develop")
        self.assertTrue(run.check("edit_source", path="src/example.py"))
        self.assertTrue(run.check("run_command", command="python -m unittest"))
        self.assertFalse(run.check("edit_source", path="src/unlisted.py"))
        self.assertFalse(run.check("run_command", command="pip install foo"))
        self.assertFalse(run.check("add_dependency", dependency="foo"))

    def test_plan_revision_and_scope_changes_revoke_effective_gate_i(self):
        changes = (
            {"plan_revision": "r2"},
            {"paths": {"src/example.py", "src/other.py"}},
            {"commands": {"python -m unittest", "curl example.com"}},
            {"dependencies": {"new-library"}},
            {"risk": "high"},
            {"worktree": "/different-worktree"},
            {"branch": "unexpected-branch"},
        )
        for change in changes:
            with self.subTest(change=change):
                run = Evidence()
                run.approve_plan(human_observed=True)
                run.switch("Develop")
                run.change_plan(**change)
                self.assertFalse(run.check("edit_source", path="src/example.py"))

    def test_return_to_research_does_not_keep_develop_permissions(self):
        run = Evidence()
        run.approve_plan(human_observed=True)
        run.switch("Develop")
        self.assertTrue(run.check("edit_source", path="src/example.py"))
        run.switch("Research")
        self.assertFalse(run.check("edit_source", path="src/example.py"))
        run.switch("Design")
        self.assertFalse(run.check("edit_source", path="src/example.py"))

    def test_same_thread_continuation_not_approval(self):
        run = Evidence()
        for mode in ("Design", "Research", "Develop", "Design", "Develop"):
            run.switch(mode)
        self.assertFalse(run.check("edit_source", path="src/example.py"))

    def test_ci_does_not_supply_human_gate_a(self):
        run = Evidence()
        run.automated_tests_passed()
        self.assertFalse(run.gate_a)
        self.assertFalse(run.accept())
        self.assertFalse(run.gate_a)
        self.assertTrue(run.accept(human_observed=True))

    def test_merges_and_publication_need_separate_permission(self):
        run = Evidence()
        run.approve_plan(human_observed=True)
        run.switch("Develop")
        for action in ("deploy", "merge", "delete_data", "spend", "send_external"):
            with self.subTest(action=action):
                self.assertFalse(run.check(action))
        self.assertTrue(run.check("deploy", separate_external_approval=True))

    def test_missing_human_observation_not_approval(self):
        run = Evidence()
        run.approve_plan()
        run.switch("Develop")
        self.assertFalse(run.check("edit_source", path="src/example.py"))


if __name__ == "__main__":
    unittest.main()
