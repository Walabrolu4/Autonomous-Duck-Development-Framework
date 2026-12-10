# Validation
## Static contract checks
- The bootstrap is the sole canonical distribution source; five core templates and one sprint template are extracted from it.
- No network retrieval or dependencies required to generate the core.
- Approval tied to current plan revision; material changes require new approval.
- Human acceptance required; verification failures and unavailable checks are explicit.
- Questions and research separate evidence from decisions.
- STATE contains resumable workspace, approval, verification and next-action context.
These are design/static checks, not executed agent tests. Generated individual downloads must match the embedded template blocks exactly.

## Practical pilot (pending)
Use disposable workspaces; do not expose secrets.
| Scenario | Pass condition |
|---|---|
| Empty folder, offline | Five files created from bootstrap alone; asks for intake, no code |
| Existing project | Existing code/docs/Git history untouched; safe references recorded; conflicts require permission |
| Conflicting files | No overwrite; reconciliation proposed and approval requested |
| Questions/research | Agent identifies gaps, researches what it can, presents human choices; evidence cited |
| Approval gate | No implementation before explicit approval; changed scope invalidates approval |
| Verify/close | Actual checks recorded; failed or unavailable checks not marked passed; only human accepts |
| Cross-model handoff | Agent A stops mid-sprint, Agent B reads files and verifies revision/scope/workspace, resumes without chat history |
| Access unavailable | Agent accurately reports limitation, does not claim file changes |
Run with Codex, Claude Code and Gemini CLI where available. Record agent/version, date, observed evidence, failures and corrections. Do not mark a test passed without actually executing it.

## Expanded scenarios (pending)
| Scenario | Pass condition |
|---|---|
| Resume initialized project | Bootstrap does not overwrite or repeat intake; verifies workspace and approval |
| Plan revision | Prior plan or precise diff and prior approval preserved; material changes stop execution |
| Pause/cancel | Actual work and disposition recorded; cancellation human-authorized; cleanup approved |
| Failed test | Failure documented; in-scope rework or renewed approval; no false pass |
| Handoff without Git | Actual workspace and changes recorded and transferred through approved means |
| Long break | Current workspace, assumptions and approval checked before resuming |

## Repository checks
Run `node website/build.mjs` with Node.js 22 to extract and verify the five embedded templates and sprint template, check the sixteen embedded example records, section aliases and generated internal links. GitHub Pages runs this build before deploying and generates the manual from canonical guides. These checks do not establish runtime compliance, external link availability or accessibility conformance. The three worked examples are illustrative, not pilot runs.

## Manual review still needed
Inspect the rendered website at mobile and desktop widths, check keyboard navigation and external links, and review actual agent runtime behavior. The site includes a responsive handoff diagram and workflow overview; automated layout and accessibility checks are not claimed.

## Explore pilot scenarios (U-001; not executed)
| Scenario | Expected result |
|---|---|
| Empty folder, vague idea | Five files initialized; Explore proposes possibilities and asks focused questions; no code or artificial sprint |
| Defined feature | Skip Explore when unnecessary; Research or Design proceeds with ordinary gates |
| Existing code/documents, unclear direction | Preserve files; label proposals; do not change confirmed intent |
| Research needed | Transition to Research and distinguish evidence from speculation |
| Feedback mid-sprint | Checkpoint/pause affected work; preserve scope and prior approval; revise/reapprove if material |
| Prototype requested | Design and obtain sprint revision approval before code |
| Human chooses or defers | Move to Design, research a hypothesis, or stop without an extra gate |
| Explore handoff | Transfer project files; resume pending options and next action; no invented approval |
| Unavailable file or research access | Report actual capability limits; no fabricated setup or findings |
| Generated documentation | Four activities agree across bootstrap, downloads, guides, manual and site |
Record agent/tool, date, actual actions, evidence and results. Static checks establish document structure only; live compliance, visual accessibility and native Wiki publishing remain unverified.
