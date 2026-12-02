"""Stage 8 Play Circuit SVG and identity contract checks.

Static tests cannot prove raster legibility, accessibility in real browsers,
font fallback fidelity, human design approval, or live provider compatibility.
"""
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
BRAND = ROOT / "branding/light-games"
CONCEPTS = (
    "concepts/play-circuit-mark.svg",
    "concepts/pixel-duck-mark.svg",
    "concepts/play-circuit-lockup.svg",
    "concepts/pixel-duck-lockup.svg",
)
SELECTED = (
    "play-circuit-mark.svg",
    "play-circuit-icon.svg",
    "play-circuit-mono.svg",
    "play-circuit-horizontal.svg",
    "play-circuit-reversed.svg",
    "play-circuit-mobile.svg",
)
SVG_FILES = tuple(BRAND / name for name in CONCEPTS + SELECTED)
SVG_NS = "{http://www.w3.org/2000/svg}"
FORBIDDEN_TAGS = {"script", "foreignObject", "image", "iframe", "use",
                  "animate", "animateTransform", "animateMotion", "set"}
COLORS = {"#F5C518", "#14110D", "#F6F1E4", "#1B4D3E",
          "#86E7C4", "#E89A1F"}
HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")


class LightBrandDraftTests(unittest.TestCase):
    def test_all_svg_files_are_well_formed_and_accessible(self):
        for path in SVG_FILES:
            with self.subTest(file=path.name):
                root = ET.parse(path).getroot()
                self.assertEqual(root.tag, f"{SVG_NS}svg")
                self.assertIn("viewBox", root.attrib)
                self.assertEqual(root.get("role"), "img")
                ids = [element.get("id") for element in root.iter()
                       if element.get("id")]
                self.assertEqual(len(ids), len(set(ids)))
                labels = root.get("aria-labelledby", "").split()
                self.assertGreaterEqual(len(labels), 2)
                self.assertTrue(all(label in ids for label in labels))
                self.assertIsNotNone(root.find(f"{SVG_NS}title"))
                self.assertIsNotNone(root.find(f"{SVG_NS}desc"))

    def test_svg_has_no_active_external_content_or_invalid_colors(self):
        for path in SVG_FILES:
            with self.subTest(file=path.name):
                root = ET.parse(path).getroot()
                for element in root.iter():
                    name = element.tag.split("}")[-1]
                    self.assertNotIn(name, FORBIDDEN_TAGS)
                    for key, value in element.attrib.items():
                        attr = key.split("}")[-1].lower()
                        self.assertFalse(attr.startswith("on"), f"event handler {attr}")
                        self.assertNotIn("javascript:", value.lower())
                        self.assertNotIn("http://", value.lower())
                        self.assertNotIn("https://", value.lower())
                        self.assertNotIn("url(", value.lower())
                        self.assertNotIn("data:", value.lower())
                        if attr in ("fill", "stroke") and value != "none":
                            self.assertTrue(HEX_COLOR.fullmatch(value),
                                            f"{path.name}: invalid {attr}={value!r}")
                            self.assertIn(value.upper(), {v.upper() for v in COLORS})
                # Monochrome is intentionally ink/paper only; require yolk
                # in the chromatic versions, not in the print variant.
                if path.name != "play-circuit-mono.svg":
                    self.assertIn("#F5C518", path.read_text(encoding="utf-8"))
                else:
                    self.assertNotIn("#F5C518", path.read_text(encoding="utf-8"))

    def test_selected_direction_and_review_gate(self):
        guide = (BRAND / "BRAND_DIRECTIONS.md").read_text(encoding="utf-8")
        review = (BRAND / "STAGE_08_REVIEW.md").read_text(encoding="utf-8")
        chosen = (BRAND / "PLAY_CIRCUIT_GUIDE.md").read_text(encoding="utf-8")
        self.assertIn("A — Play Circuit", guide)
        self.assertIn("B — Pixel Duck", guide)
        self.assertIn("Play Circuit", review)
        self.assertIn("selected", review.lower())
        self.assertIn("final", review.lower())
        self.assertIn("pending", review.lower())
        self.assertIn("ADDF Light Games", chosen)
        self.assertIn("Stage 9", chosen)

    def test_lockups_have_clear_edition_wordmark(self):
        lockups = (CONCEPTS[2], CONCEPTS[3],
                   "play-circuit-horizontal.svg", "play-circuit-reversed.svg",
                   "play-circuit-mobile.svg")
        for name in lockups:
            with self.subTest(file=name):
                text = (BRAND / name).read_text(encoding="utf-8")
                self.assertIn(">ADDF</text>", text)
                self.assertIn(">LIGHT GAMES</text>", text)
                self.assertIn("font-family", text)

    def test_mobile_lockup_has_compact_viewbox_and_clear_edition(self):
        mobile = (BRAND / "play-circuit-mobile.svg").read_text(encoding="utf-8")
        self.assertIn('viewBox="0 0 360 88"', mobile)
        self.assertIn(">LIGHT GAMES</text>", mobile)
        self.assertNotIn("<image", mobile)

    def test_compact_mark_is_distinct_and_has_no_tiny_trace(self):
        compact = (BRAND / "play-circuit-icon.svg").read_text(encoding="utf-8")
        regular = (BRAND / "play-circuit-mark.svg").read_text(encoding="utf-8")
        self.assertIn('viewBox="0 0 64 64"', compact)
        self.assertIn('viewBox="0 0 280 160"', regular)
        self.assertNotIn("<rect", compact)
        self.assertIn("<rect", regular)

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
        self.assertIn("Stage 7A–7B", review)
        self.assertIn("Stage 9", review)


if __name__ == "__main__":
    unittest.main()
