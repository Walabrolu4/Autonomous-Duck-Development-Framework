# Stage 8 — ADDF Light Games Brand Direction (Draft)

**Status:** Proposal, not approved · **Gate D:** Pending · **Scope:** Visual identity candidates only (not a site release or Stage 7 test verdict).

## 1. Brand intent

**Relationship:** ADDF Light Games belongs to the same ADDF family. It inherits the original duck silhouette, trustworthy ink-and-paper foundation and yellow accent but should communicate *lighter onboarding, faster playable prototypes, and enjoyable human-led experimentation*.

**Audience:** solo game creators, technical artists, interaction-design students, small teams and educators building prototype gameplay with coding agents.

**Personality:** approachable, systematic, curious, restrained, playful at the edges. Avoid infantilizing new developers, racing-game neon, elaborate gaming weapons, or falsely implying autonomous/deployed game completion.

**Draft positioning line:** “A lighter framework for building playable ideas.” This is **proposed copy**, not a fixed marketing claim.

## 2. Inherited identity

The original ADDF design guide at `docs/_PDF/style Guide/Brand Identity.html` defines these colors and families. Retain continuity:

| Token | Hex | Role |
| --- | --- | --- |
| Yolk | `#F5C518` | Recognizable duck and emphasis |
| Ink | `#14110D` | Primary typography and contrast |
| Paper | `#F6F1E4` | Warm primary surface |
| Pond | `#1B4D3E` | Secondary dark green and gameplay symbol |
| Beak | `#E89A1F` | Small accent, sparingly |
| White | `#FDFBF5` | Optional high-light surface |

**Typography:** `Space Grotesk` for headings/UI, `Instrument Serif` for editorial statements, `JetBrains Mono` for metadata, code and stage labels. All are named font choices only; **no font assets are redistributed**.

**Grid language:** simple geometric cards, subtle tile/pixel motifs, 8-point spacing and generous margins. The logo should still read without a tagline, code grid or background.

**Calculated contrast (WCAG relative luminance formula; these are color-pair calculations, not completed visual/UI tests):** ink on paper **16.69:1**, pond on paper **8.55:1**, paper on ink **16.69:1**, light mint on ink **12.76:1**. **Yolk on paper is only 1.45:1**, so yolk should *not* be used for small text or unlabeled thin controls on the warm paper background. Draft icons must still be tested at actual sizes and rendered states.

## 3. Two design directions

### A — Play Circuit (recommended proposal)

- Uses the original **left-facing, rounded duck silhouette** and key proportions.
- Changes original AI trace **ring terminations** into three restrained, square/pixel nodes.
- Inserts a small **play triangle** into the familiar wing area.
- Original **yolk + ink + pond** palette, warm paper as a presentation background.
- Intended to communicate: *the same trustworthy ADDF, now tuned for playable experiences*.

[View Mark](concepts/play-circuit-mark.svg) · [View Full Lockup](concepts/play-circuit-lockup.svg)

**Strengths:** family continuity, simpler differentiation, familiar documentation identity. **Risks:** play wing may disappear at favicon scale; too close to the core ADDF if tail pixels aren't legible.

### B — Pixel Duck (more dramatic alternative)

- Replaces rounded organic silhouette with a blockier, sprite-derived duck body.
- Replaces wing with compact controller/d-pad iconography and three detached pixel tiles.
- Inherits yolk yellow; uses ink-dominant dark presentation and a green accent.
- Intended to communicate: *compact, maker-first, game-prototyping edition*.

[View Mark](concepts/pixel-duck-mark.svg) · [View Full Lockup](concepts/pixel-duck-lockup.svg)

**Strengths:** distinct at a glance in a game-dev context. **Risks:** looks less like the original duck, controller wing is busier at 24–32 px and might age as a trend.

## 4. Working rules (provisional)

1. **Names:** product name `ADDF Light Games`. Use `ADDF` as the family wordmark and `LIGHT GAMES` as a clear edition label. Avoid presenting the edition as an independent unrelated company.
2. **Minimum usage:** test a 24px icon, 32px icon, 128px avatar, 360px mobile header and 900px site header. If the wing/tail fails at 24px, design a **simplified small-size mark**, rather than forcing detail.
3. **Contrast:** ink/paper for readable body text, yolk for accents/icons, not small low-contrast text. Audit color contrast for each real UI usage.
4. **Backgrounds:** create responsive paper/ink variants only after Gate D. Current preview backgrounds are **part of the draft lockups**, not permission to apply a finalized brand.
5. **Integrity:** no distortion, uncontrolled gradients, competing gamepad badges or busy borders. Avoid wordmarks that can only render if proprietary fonts are installed.
6. **Accessibility:** SVG includes `title` and `desc`; alternative text includes the product edition and distinguishable mark.
7. **Distribution:** do not overwrite inherited `website/` assets, original ADDF logos, `main`, or existing documentation styles until a separate Stage 9 plan and user approval.

## 5. Decision required (Gate D)

Choose one of:

- **Direction A:** family-first `Play Circuit` duck; refine down to a genuinely crisp small icon.
- **Direction B:** pixel-forward `Pixel Duck`; adjust simplicity and brand recognition.
- **Rework:** combine a specific feature, revise silhouette/palette/wordmark, or request additional concepts.

**No direction was approved by the owner yet.** The following activities depend on their decision: final monochrome/light/dark variants, production SVG asset naming, favicon, social avatar, design tokens, site asset mapping and published branding.

## 6. Acceptance criteria for this design sprint

- AC-01: The human can identify the asset as *ADDF* and as a *game-development Light edition*, without it becoming a separate generic arcade brand.
- AC-02: The brand remains legible at 32px icon and 360px mobile-header sizes after appropriate simplification.
- AC-03: Contrast and text choices are usable on paper and dark backgrounds; no font binary redistribution.
- AC-04: SVG files are inspectable/editable and have no script, external network fetch, or active content.
- AC-05: The owner explicitly selects direction (Gate D) and later signs off on refined final assets.
- AC-06: Stage 7 live provider compatibility remains tracked separately, deferred rather than recorded successful.

## 7. Upcoming work after selection

Refine selected silhouette; create plain mark, wordmark-only, horizontal lockup, 1-color and reversed color variants; produce an accessible favicon concept; test PNG export at target sizes **without inventing visual test results**; establish approved colors/typography and publish a compact usage guide; then submit for human review before Stage 9 website/distribution.

## Reference and release boundary

- Original brand HTML: `docs/_PDF/style Guide/Brand Identity.html` (original full ADDF; don't mutate it)
- [Current Light roadmap](../../spec/LIGHT_GAMES_ROADMAP.md)
- [Deferred test backburner](../../spec/LIGHT_GAMES_BACKBURNER.md)
- [Brand review](STAGE_08_REVIEW.md)

**Stage 8 is exploratory; Stage 9 and Stage 10 remain unapproved and incomplete.**
