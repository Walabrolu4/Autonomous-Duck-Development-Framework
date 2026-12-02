"""Stage 7B.2 static skill/integration distribution checks.

These only validate authored docs and local safety invariants; they do NOT
authenticate subscriptions, install providers, or prove a live model obeys gates.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "integrations/shared/skills/addf-light-games/SKILL.md"


def text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class ProviderNeutralTests(unittest.TestCase):
    def test_one_canonical_skill_is_independent_of_provider(self):
        skill = SKILL.read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\nname: addf-light-games\ndescription:"))
        self.assertIn("# ADDF Light Games — provider-neutral skill", skill)
        self.assertIn(".agents/skills/addf-light-games/SKILL.md", skill)
        self.assertIn("provider-neutral", skill)
        self.assertIn("same visible conversation", skill.lower())

    def test_codex_and_antigravity_install_exact_same_skill(self):
        codex = text("integrations/codex/README.md")
        google = text("integrations/antigravity/README.md")
        index = text("integrations/LIGHT_GAMES.md")
        for doc in [codex, google, index]:
            self.assertIn("integrations/shared/skills/addf-light-games/SKILL.md", doc)
            self.assertIn(".agents/skills/addf-light-games/SKILL.md", doc)
        self.assertIn("No integration/manual chat", index)

    def test_all_three_gates_and_exact_plan_are_preserved(self):
        skill = SKILL.read_text(encoding="utf-8")
        for gate in ("Gate D", "Gate I", "Gate A"):
            self.assertIn(gate, skill)
        self.assertIn("current `PLAN.md` revision", skill)
        self.assertIn("separate explicit consent", skill)
        self.assertIn("not a new approval", skill.lower())
        self.assertIn("human personally playtested", skill)

    def test_google_policy_does_not_create_credential_bridge(self):
        google = text("integrations/antigravity/README.md")
        t3 = text("integrations/t3-code/README.md")
        self.assertIn("official unmodified Antigravity", google)
        self.assertIn("Antigravity ACP", t3)
        self.assertIn("Do not build credential bridges", google)
        self.assertIn("not a generic transferable Gemini API credential", google)
        self.assertIn("https://antigravity.google/docs/faq", google)

    def test_host_tools_are_optional_and_permissions_are_separate(self):
        index = text("integrations/LIGHT_GAMES.md")
        t3 = text("integrations/t3-code/README.md")
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("No integration/manual chat", index)
        self.assertIn("technical controls", t3)
        self.assertIn("no provider", skill.lower())
        self.assertIn("Gate I", t3)
        self.assertIn("Gate A", t3)
        self.assertIn("not live-verified", google_doc := text("integrations/antigravity/README.md").lower())

    def test_markdown_refs_resolve_in_framework_distribution(self):
        for p in [ROOT / "integrations/LIGHT_GAMES.md", ROOT / "integrations/codex/README.md",
                  ROOT / "integrations/antigravity/README.md",
                  ROOT / "integrations/t3-code/README.md", SKILL]:
            content = p.read_text(encoding="utf-8")
            for m in re.finditer(r"\]\(([^)]+)\)", content):
                dest = m.group(1)
                if dest.startswith(("https://", "http://", "#", "mailto:")):
                    continue
                resolved = (p.parent / dest.split("#")[0]).resolve()
                with self.subTest(file=str(p.relative_to(ROOT)), link=dest):
                    self.assertTrue(resolved.is_file(), f"broken local link {p}: {dest}")


if __name__ == "__main__":
    unittest.main()
