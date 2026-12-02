"""Stage 8 draft SVG and brand-token structural checks.

These tests DO NOT substitute for visual review, small-size rendering,
real screen-reader use, or human Gate D / final branding approval.
"""
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
BRAND = ROOT / "branding/light-games"
SVG_FILES = (
    BRAND / "concepts/play-circuit-mark.svg",
    BRAND / "concepts/pixel-duck-mark.svg",
    BRAND / "concepts/play-circuit-lockup.svg",
    BRAND / "concepts/pixel-duck-lockup.svg",
)
SVG_NS = "{http://www.w3.org/2000/svg}"


class LightBrandDraftTests(unittest.TestCase):
    def test_svg_is_well_formed_and_accessible(self):
        for path in SVG_FILES:
            with self.subTest(file=path.name):
                root = ET.parse(path).getroot()
                self.assertEqual(root.tag, f"{SVG_NS}svg")
                self.assertIn("viewBox", root.attrib)
                self.assertEqual(root.get("role"), "img")
                self.assertTrue(root.get("aria-labelledby"))
                self.assertIsNotNone(root.find(f"{SVG_NS}title"))
                self.assertIsNotNone(root.find(f"{SVG_NS}desc"))

    def test_svg_has_no_active_external_content(self):
        forbidden_tags = {"script", "foreignObject", "image", "iframe", "use", "animate", "set"}
        for path in SVG_FILES:
            with self.subTest(file=path.name):
                root = ET.parse(path).getroot()
                for element in root.iter():
                    name = element.tag.split("}")[-1]
                    self.assertNotIn(name, forbidden_tags)
                    for key, value in element.attrib.items():
                        attr = key.split("}")[-1].lower()
                        self.assertFalse(attr.startswith("on"), f"event handler {attr}")
                        self.assertNotIn("javascript:", value.lower())
                        self.assertNotIn("http://", value.lower())
                        self.assertNotIn("https://", value.lower())
                        self.assertNotIn("url(", value.lower())
                self.assertIn("#F5C518", path.read_text(encoding="utf-8"))

    def test_two_distinct_unapproved_directions_are_present(self):
        guide = (BRAND / "BRAND_DIRECTIONS.md").read_text(encoding="utf-8")
        review = (BRAND / "STAGE_08_REVIEW.md").read_text(encoding="utf-8")
        self.assertIn("A — Play Circuit", guide)
        self.assertIn("B — Pixel Duck", guide)
        self.assertIn("Gate D:", guide)
        self.assertIn("not approved", guide.lower())
        self.assertIn("pending", review.lower())
        self.assertIn("not_tested", review)

    def test_lockups_have_clear_edition_wordmark(self):
        for path in SVG_FILES[2:]:
            with self.subTest(file=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn(">ADDF</text>", text)
                self.assertIn(">LIGHT GAMES</text>", text)
                self.assertIn("font-family", text)

    def test_inherited_tokens_and_no_bundled_fonts(self):
        css = (BRAND / "tokens.draft.css").read_text(encoding="utf-8")
        for value in ("#F5C518", "#14110D", "#F6F1E4", "#1B4D3E",
                      "Space Grotesk", "Instrument Serif", "JetBrains Mono"):
            with self.subTest(token=value):
                self.assertIn(value, css)
        self.assertFalse(any(p.suffix.lower() in (".ttf", ".otf", ".woff", ".woff2")
                             for p in BRAND.rglob("*") if p.is_file()))

    def test_backburner_remains_separate_from_branding(self):
        plan = (ROOT / "spec/LIGHT_GAMES_BACKBURNER.md").read_text(encoding="utf-8")
        self.assertIn("NOT passed", plan)
        self.assertIn("issues/4", plan)
        self.assertIn("Stage 10", plan)
        review = (BRAND / "STAGE_08_REVIEW.md").read_text(encoding="utf-8")
        self.assertIn("Stage 7A–7B live tests", review)
        self.assertIn("Stage 9", review)


if __name__ == "__main__":
    unittest.main()
