"""Stage 7B.1 static continuous-session contract regressions.

These are structural checks of documentation/prompt invariants, NOT live LLM
policy enforcement, human approval verification or same-thread host testing.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
PROMPTS = ("START", "DISCOVER", "RESEARCH", "DESIGN", "PLAN",
           "IMPLEMENT", "REFINE", "ACCEPT", "RESUME")


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class ContinuousSessionContractTests(unittest.TestCase):
    def test_single_entry_router_exists_and_dispatches_all_prompts(self):
        router = read("prompts/ROUTE.md")
        for name in PROMPTS:
            with self.subTest(prompt=name):
                self.assertIn(f"]({name}.md)", router)
                text = read(f"prompts/{name}.md")
                self.assertIn("## Same-session routing", text)
                self.assertIn("[ROUTE controller](ROUTE.md)", text)

    def test_router_requires_gate_i_and_does_not_equate_mode_to_authorization(self):
        router = read("prompts/ROUTE.md")
        self.assertIn("switch to develop", router.lower())
        self.assertIn("**not** Gate I", router)
        self.assertIn("**only after validating Gate I**", router)
        self.assertIn("approved", router)
        self.assertIn("worktree", router)
        self.assertIn("fail closed", router.lower())

    def test_all_three_human_gates_are_preserved(self):
        router = read("prompts/ROUTE.md")
        agents = read("starter-kit/minimal/AGENTS.md")
        approval = read("spec/APPROVAL_POLICY.md")
        for gate in ("Gate D", "Gate I", "Gate A"):
            with self.subTest(gate=gate):
                self.assertIn(gate, router)
                self.assertIn(gate, agents)
                self.assertIn(gate, approval)
        self.assertIn("human", router.lower())
        self.assertIn("Never self-sign Gate A", router)
        self.assertIn("new", approval.lower())

    def test_persisted_state_does_not_gain_a_mandatory_mode_field(self):
        state = read("starter-kit/minimal/STATE.md")
        schema = read("scripts/light_schema.py")
        self.assertIn("lifecycle_stage:", state)
        self.assertIn("sprint_status:", state)
        self.assertIn("authorized: no", state)
        self.assertIn("gate_i: pending", state)
        self.assertNotIn("- current_mode:", state)
        self.assertNotIn('"current_mode":', schema)
        self.assertIn("temporary read-only", read("spec/FRAMEWORK_SPEC.md").lower())

    def test_quick_start_and_agent_contract_explain_same_conversation(self):
        quick = read("QUICK_START.md")
        agents = read("starter-kit/minimal/AGENTS.md")
        catalog = read("prompts/LIGHT_GAMES.md")
        self.assertIn("## Continue and change modes in the same conversation", quick)
        self.assertIn("## Default: one conversation and one router", catalog)
        self.assertIn("### Same-conversation continuation", agents)
        self.assertIn("pause", agents.lower())
        self.assertIn("ROUTE.md", catalog)

    def test_provider_switch_does_not_substitute_for_gate_i(self):
        router = read("prompts/ROUTE.md")
        resume = read("prompts/RESUME.md")
        workflow = read("spec/WORKFLOW_STATES.md")
        for doc in (router, resume, workflow):
            with self.subTest(document=doc[:80]):
                self.assertIn("provider", doc.lower())
                self.assertIn("Gate I", doc)
                self.assertIn("worktree", doc.lower())

    def test_router_is_document_only_not_an_execution_engine(self):
        router = read("prompts/ROUTE.md")
        self.assertIn("live same-thread tests are required", router)
        self.assertIn("not automatic", router.lower())
        self.assertNotIn("Human approval: granted", router)


if __name__ == "__main__":
    unittest.main()
