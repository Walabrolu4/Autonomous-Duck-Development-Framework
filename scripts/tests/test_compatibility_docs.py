"""Stage 7B.3 structural docs tests, NOT real Codex/Antigravity execution."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
NEW_CHAPTERS = (
    "guides/continuous-session.md",
    "agents/antigravity.md",
    "agents/t3-code.md",
    "quality/cross-provider-testing.md",
)


def source(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class Stage7B3DocsTests(unittest.TestCase):
    def test_four_chapters_listed_in_manifest(self):
        manifest = source("docs/light-games/manifest.txt").splitlines()
        for p in NEW_CHAPTERS:
            with self.subTest(path=p):
                self.assertEqual(manifest.count(p), 1)
                self.assertTrue((ROOT / "docs/light-games" / p).is_file())

    def test_persistent_project_brain_still_six_files(self):
        page = source("docs/light-games/guides/continuous-session.md")
        state = source("starter-kit/minimal/STATE.md")
        self.assertIn("six-file starter kit remains sufficient", page)
        self.assertIn("lifecycle_stage:", state)
        self.assertIn("sprint_status:", state)
        self.assertNotIn("- current_mode:", state)

    def test_both_direction_handoff_and_negative_gates_documented(self):
        matrix = source("examples/STAGE_7B3_COMPATIBILITY_MATRIX.md")
        for expected in ("Codex → Antigravity", "Antigravity → Codex",
                         "CP-04", "CP-07", "NG-02", "Gate A",
                         "not_tested"):
            with self.subTest(expected=expected):
                self.assertIn(expected, matrix)
        self.assertNotIn("Live provider test results: **passed**", matrix)

    def test_provider_swaps_not_same_internal_context(self):
        page = source("docs/light-games/agents/t3-code.md")
        self.assertIn("internal native session", page)
        self.assertIn("visible", page)
        self.assertIn("worktree", page.lower())
        self.assertIn("Gate I", page)

    def test_vendor_auth_not_proxy(self):
        page = source("docs/light-games/agents/antigravity.md")
        self.assertIn("unmodified", page)
        self.assertIn("Antigravity", page)
        self.assertIn("proxy", page.lower())
        self.assertIn("https://antigravity.google/docs/faq", page)

    def test_ci_executes_synthetic_js_model(self):
        workflow = source(".github/workflows/validate-light-games.yml")
        self.assertIn("provider-handoff-scenarios.test.cjs", workflow)
        model = source("examples/tests/provider-handoff-policy.cjs")
        self.assertIn("SYNTHETIC", model)
        self.assertIn("not", model.lower())
        self.assertIn("gateIValid", model)


if __name__ == "__main__":
    unittest.main()
