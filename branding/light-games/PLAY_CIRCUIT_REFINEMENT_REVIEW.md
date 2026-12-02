# Stage 8 — Play Circuit refinement review

**Owner decision, 2026-12-02:** Direction A **Play Circuit selected (Gate D direction selection)**; name remains **ADDF Light Games**. This approves design refinement, **not** final asset acceptance, website publication or release.

## Refined assets

- [Primary mark](play-circuit-mark.svg): simplified single-node circuit and play wing.
- [Compact favicon/app mark](play-circuit-icon.svg): 64-viewBox icon with simpler play triangle.
- [Monochrome print mark](play-circuit-mono.svg).
- [Light horizontal lockup](play-circuit-horizontal.svg).
- [Dark/reversed horizontal lockup](play-circuit-reversed.svg).
- [Brand usage and responsive guide](PLAY_CIRCUIT_GUIDE.md).

Original concepts remain in `concepts/` for comparison, unchanged.

## Evidence and pending checks

| Check | State |
| --- | --- |
| Human direction choice | **selected** — Play Circuit |
| Primary responsive vector sources | **six SVG variants drafted for review** |
| Tiny icon variant | **drafted** — no observed-size pass yet |
| Real PNG/browser/font rendering at 24/32/128/360/900 px | **pending** |
| SVG/security automated validation | **passed on mobile-variant test commit (run #104); browser visual review still pending** |
| Human final-artwork sign-off | **pending** |
| Stage 9 website/distribution | **not started / separate approval** |
| Stage 7 compatibility tests | **deferred; never passed by branding** |

[Backburner](../../spec/LIGHT_GAMES_BACKBURNER.md) · [Compatibility issue #4](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4).

## Follow-up refinement (December 2, 2026)

- Corrected the reversed SVG's malformed whitespace-prefixed stroke color. The dark lockup now declares a valid `#F6F1E4` stroke.
- Extended `scripts/tests/test_brand_concepts.py` from the four initial concepts to all five responsive Play Circuit assets plus the original four concept SVGs.
- Structural tests now check SVG XML structure, accessible title/description references, forbidden active/external content, brand color syntax, lockup edition text, compact icon simplicity and preserved Stage 7 backburner.
- **Validation result:** checks authored and committed, but no successful CI run or raster/browser rendering has been verified in this review. Do not mark a visual or CI pass merely because tests were added.
- Next Stage 8 gate: view the actual assets in target contexts, fix any optical/clipping errors and receive explicit final human artwork approval. Stage 9 remains separate.

## GitHub-friendly visual review

[GitHub-renderable review board](PLAY_CIRCUIT_VISUAL_REVIEW.md) now displays actual SVGs in Markdown because GitHub's HTML blob view shows markup rather than executing the proof sheet. A separate [360-unit mobile lockup](play-circuit-mobile.svg) was added to avoid scaling the desktop design to mobile. Browser observations and human sign-off are still pending.

## Browser proof sheet

[Open the responsive Stage 8 proof sheet](PLAY_CIRCUIT_PROOF.html) locally alongside the SVG files to inspect icon sizes (24/32/64/128 px), primary/mono marks, and light/dark horizontal lockups (360/900 px). This is a review aid, **not** evidence of rendered acceptance or font/browser compatibility. The browser review and final artwork sign-off remain pending.

**CI investigation:** Run #96 failed 1 of 62 Python tests because the static check erroneously required yolk yellow in the intentionally monochrome SVG. The check was corrected in commit `2766e9e` without changing the monochrome asset. Recheck the subsequent CI result before recording automated validation as passed.

## Verified CI after test correction

GitHub Actions **run #97** (`46966154252`) for commit `2766e9e0d0f8717b600da5d86ea4c65d4896425c` completed with **success**. The Stage 3 template check, Stage 7 manual/link checks, Python regression suite, and Stage 5 JavaScript synthetic suite all completed successfully. This establishes **automated structural validation of that commit**, not browser visual acceptance, nor Stage 7 live provider compatibility. Later documentation/proof-sheet commits require their own checks where applicable.

Workflow: https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/46966154252

## Mobile variant automated checkpoint

GitHub Actions [run #104](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/46969602930) completed successfully for commit `47c3959ce5d3112fce8551fdc8a1cf763036ee6f`, including the added mobile SVG structural checks. This verifies static tests only; it is **not** an actual 24/32/360 px visual approval or a Stage 7 live compatibility result.
