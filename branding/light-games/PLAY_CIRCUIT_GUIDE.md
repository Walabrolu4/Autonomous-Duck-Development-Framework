# Play Circuit — ADDF Light Games Brand System (Stage 8 refinement)

**Direction:** Play Circuit, **selected by owner December 2, 2026 (Gate D)**. **Product name:** ADDF Light Games; Play Circuit is the visual direction, not a replacement product name. **Status:** Refined assets for review; final artwork/brand acceptance pending. No website deployment or Stage 10 sign-off.

## Identity

ADDF's recognizable left-facing yolk-yellow duck becomes a maker/game-development edition: a clear triangular play wing and one restrained circuit trace ending in a square node. This refines the earlier three-node draft to avoid visual collisions. Friendly, clear, trustworthy, playful in small details; avoid arcade neon or exaggerated autonomy claims.

**Palette:** Yolk `#F5C518` (duck/highlights); Ink `#14110D` (text/outline); Paper `#F6F1E4` (light canvas); Pond `#1B4D3E` (play/circuit); Mint `#86E7C4` (dark-context small text); Beak `#E89A1F` (sparingly). Ink on paper remains the main text pairing. **Never use yolk as small body text on paper.**

**Type:** Space Grotesk heading/UI, JetBrains Mono small labels/code, Instrument Serif editorial emphasis; use platform fallback fonts, do not bundle font files. Product text must be actual text in sites/docs, not an image-only replacement.

## Responsive asset selection

| Context | Asset | Guidance |
| --- | --- | --- |
| 24–32 px favicon / small app icon | [Compact icon](play-circuit-icon.svg) | Reduced silhouette and triangle; deliberately omits tiny circuit and wing detailing |
| 64–128 px avatar / standalone brand mark | [Primary mark](play-circuit-mark.svg) | Use when circuit trace remains recognizable; reserve clear space |
| 360 px mobile header | [Mobile lockup](play-circuit-mobile.svg) | Purpose-designed compact duck and label; for accessible sites, use actual text alongside the icon when feasible |
| 760–900 px desktop header / docs | [Horizontal lockup](play-circuit-horizontal.svg) | Paper preview with ADDF / LIGHT GAMES hierarchy; no tagline embedded |
| Dark header / dark media | [Reversed lockup](play-circuit-reversed.svg) | Ink background and light lettering; preview includes its own background |
| Black-and-white print | [Monochrome mark](play-circuit-mono.svg) | Single ink color on light substrate; do not use this file as-is on dark backgrounds |

Use an icon-only mark with accessible product label nearby. Do not stretch, tint, rotate, add extra circuit pixels or rely on gradients. Leave at least the height of the duck's eye as breathing room. At tiny sizes prefer the compact icon rather than shrinking the complex mark.

[GitHub visual review board](PLAY_CIRCUIT_VISUAL_REVIEW.md) presents the actual SVG artwork, while the HTML proof sheet is intended for local browser inspection. GitHub source view does not execute the HTML proof as a normal site.

## Review checklist (not yet a test verdict)

- [ ] Inspect 24, 32, 64, 128 px raster exports and actual browser tab favicon.
- [ ] Inspect horizontal at 360 and 900 px, including fallback-font rendering and clipping.
- [ ] Verify reversed dark contrast and recognizable eye/beak/wing at target sizes.
- [ ] Validate SVG parsing, script-free and external-link-free content with repository tests.
- [ ] Obtain final human approval of shapes, typography and dark/light variants before site/distribution work.

**Release boundary:** Stage 7A–7B live provider/session and human-playtest compatibility checks are **deferred, not passed**: [Backburner](../../spec/LIGHT_GAMES_BACKBURNER.md), [issue #4](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4). Stage 9 and Stage 10 have not been authorized by this branding selection. Original ADDF identity and website remain untouched.
