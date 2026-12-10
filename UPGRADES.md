# ADDF upgrade backlog

Maintainer planning only. This file is not installed in adopting projects, is not part of the operating contract, and is not published as user-facing methodology. Proposed changes are not current ADDF behavior until implemented and accepted. Keep the five core files and one Markdown file per sprint; no new mandatory tooling, permission tiers, documents or approval gates.

## Status and workflow

- **Unexplored** — idea captured; scope, feasibility and trade-offs have not been explored for implementation.
- **Explored** — direction discussed and proposed implementation/acceptance plan recorded; not authorization to implement.
- **Approved** — human explicitly authorizes the identified plan.
- **In progress** — approved work underway.
- **Awaiting review** — verification evidence available for human review.
- **Accepted** — human accepts the outcome.
- **Deferred / Cancelled** — human decides not to proceed now or at all; retain rationale.

Explore one upgrade at a time with the human; research material unknowns, define the plan and obtain approval before implementation. Update this backlog with actual status, decisions and links to relevant sprint records or commits. Do not automatically implement queued ideas. List order is provisional, not a commitment to build every item.

## Backlog

| ID | Upgrade | Status | Intent |
|---|---|---|---|
| U-001 | Explore as a fourth core activity and idea discovery | Awaiting review | Support divergent thinking from an initial idea and throughout iterative development. |
| U-002 | Project and sprint readiness | Unexplored | Establish what must be known before planning a useful increment without requiring the whole project to be defined. |
| U-003 | Research boundaries and question prioritization | Unexplored | Prevent endless research and questioning; distinguish blocking, deferrable, reversible and out-of-scope uncertainties. |
| U-004 | Human decision delegation | Unexplored | Allow routine low-risk choices within explicit human boundaries without micromanagement or erosion of approval gates. |
| U-005 | Roadmap creation and sprint decomposition | Unexplored | Favor valuable, demonstrable increments and vertical slices where practical, while supporting infrastructure work. |
| U-006 | Experimental sprints and technical spikes | Unexplored | Allow approved prototypes, feasibility tests and disposable experiments whose outcome is evidence rather than a production feature. |
| U-007 | Quality and product validation | Unexplored | Match verification to functional, reliability, UX, regression, performance and product needs; include human playtesting when appropriate. |
| U-008 | Context maintenance and long-term scalability | Unexplored | Keep current memory concise, relevant and authoritative while preserving meaningful decisions and historical evidence. |
| U-009 | Workspace reconciliation and interruption recovery | Unexplored | Recover safely from crashes, stale state, undocumented edits, overlapping agent work and partial changes. |
| U-010 | Shipping, project completion and maintenance | Unexplored | Define product-level success, delivery, documentation, deployment authorization and maintenance using ordinary sprints. |
| U-011 | Practical agent validation and comparative evaluation | Unexplored | Test actual behavior across Codex, Claude Code, Gemini CLI and other capable agents; compare against ordinary agent usage. |
| U-012 | Single-source distribution and repository simplification | Awaiting review | Human authorized bootstrap-first distribution, generated individual templates and preservation of both catalog paths on both branches. |

## U-001 — Explore as a fourth core activity

**Status:** Awaiting review (revision 1; implementation prepared, verification pending).

**Recorded:** 2026-12-09. Human proposed making Explore first-class in the iterative cycle; agreed direction is Explore, Research, Design, Develop. Human requested recording the upgrade and its tasks, not implementing it yet.

### Purpose and success

ADDF must support a human who has only a vague idea as well as someone who is refining an existing product. Explore expands possibilities; Research evaluates evidence; Design narrows options into confirmed direction and plans; Develop executes and verifies approved work. Exploration can occur before any sprint or after feedback at any point in the project. It is a named activity, not a new mandatory sequence, document or gate.

The natural loop is Explore → Research → Design → Develop → feedback and repeat. Activities can be skipped, revisited or repeated when appropriate. Human approval of the identified sprint revision remains mandatory before implementation; human acceptance remains mandatory to close an accepted sprint. Cancellation, revision and security rules remain intact.

### Proposed activity contract

| Activity | Purpose | Allowed outputs | Boundary |
|---|---|---|---|
| Explore | Discover problems, opportunities, ideas, alternative experiences and hypotheses; collaborate with the human | Clearly labeled proposals, exploration goals, possible directions, consequential questions and next actions | No implementation, binding requirements, unapproved scope changes or unsupported factual claims |
| Research | Investigate unknowns and evaluate evidence | Findings, sources, alternatives, confidence and limitations | No implementation or deciding product intent |
| Design | Establish confirmed intent and prepare the next testable sprint | Human-confirmed requirements, decisions, roadmap and sprint plans | No implementation |
| Develop | Execute and verify the approved sprint revision | Actual implementation, test evidence and progress | No self-authorization or material scope expansion |

In every activity, record factual checkpoints, identify questions and preserve existing work. Proposals are not decisions. When exploration requires factual investigation, move to Research. When a human chooses a direction, move to Design to confirm it in project memory. If the user requests an implementation or experiment, use the existing Design → approval → Develop boundary; detailed experimental sprint mechanics are U-006, not part of this upgrade.

### Onboarding and ongoing use

- After verified bootstrap, ask whether the human has an idea to explore, a defined project, existing documentation, or an existing codebase. Start where the user actually is; do not ask again for supplied context.
- With an open-ended idea, collaborate: reflect the user's goal, propose a few useful directions, ask focused questions and offer research where it would improve the choice. Do not force a long questionnaire or pretend speculative options are verified facts.
- With a clear request, skip Explore when unnecessary and move to Research or Design. Existing projects retain their context and approved workspace boundaries.
- During an active sprint, feedback can trigger Explore. Checkpoint and pause affected implementation as necessary; record proposals separately from approved requirements. Do not alter approved scope by brainstorming. A material change requires revision and renewed approval, or human cancellation and a new sprint.
- Explore ends when the human chooses a direction, identifies a hypothesis to investigate, defers the opportunity or says further exploration is unnecessary. Do not require an extra sign-off ritual.
- After acceptance or a long break, consider whether feedback suggests an opportunity to explore; do not force it into every sprint.

### File responsibilities

- AGENTS.md: define the four activities, fluid transitions, boundaries, stopping condition and all-activity checkpoints.
- PROJECT.md: retain only confirmed vision, requirements and decisions; no speculative ideas promoted to requirements.
- STATE.md: current activity (including Explore), exploration goal, short list of promising proposals or references, unresolved direction and next action.
- QUESTIONS.md: stable Q-IDs for consequential questions/hypotheses; label proposals and unknowns explicitly; distinguish human choices from researchable questions.
- RESEARCH.md: evidence only when investigation occurs; do not treat exploration suggestions as research findings.
- sprints/: no artificial sprint for conversational exploration; keep current sprint/approval history intact. Approved implementation continues to use one file per sprint.
- UPGRADES.md: maintainer planning only, not a sixth required project file.

### Implementation checklist

#### 1. Audit and prepare
- [x] Inspect current main head, active contract/templates, bootstrap, documentation, examples, website generator, validation file and catalog procedure.
- [x] Inventory references to three activities, Research as the default starting point, linear lifecycle wording, and all workflow diagrams. Exclude OLD/ and unrelated catalog data.
- [x] Confirm scope and plan revision with the human before implementation. If any new material issue appears, revise and obtain renewed approval.

#### 2. Core contract and templates
- [x] Update the embedded AGENTS.md in ADDF_BOOTSTRAP.md and root maintainer AGENTS.md (preserve repository-only archive exclusions) with the four-activity contract above.
- [x] Update the embedded STATE.md to represent undecided intake activity and exploration checkpoints, while allowing direct entry to Research or Design.
- [x] Clarify proposal vs confirmed requirement in the embedded PROJECT.md and question/hypothesis handling in the embedded QUESTIONS.md only as needed; preserve evidence responsibilities in RESEARCH.md.
- [x] Preserve the embedded sprint template and approval/acceptance structure unless a minimal consistency edit is necessary; no Explore-only sprint requirement.
- [x] Edit the canonical embedded templates in ADDF_BOOTSTRAP.md directly; regenerate individual website downloads from them. Update intake to distinguish open-ended ideas, defined projects and existing code/documents; preserve no-overwrite, offline setup and resume behavior.
- [x] Ensure all installed instructions are sufficient without needing the bootstrap, website or maintainer backlog later.

#### 3. Canonical documentation and examples
- [x] Add an Explore section to docs/workflow.md explaining purpose, scope, conversational interaction, outputs, boundaries, when to enter/skip/revisit and stopping conditions. Do not add another guide file unless the human agrees.
- [x] Update the eight canonical guides (docs/index.md, docs/getting-started.md, docs/workflow.md, docs/sprints.md, docs/project-memory.md, docs/maintenance.md, docs/examples.md and docs/quick-reference.md) wherever affected; change only relevant text.
- [x] Update README.md to communicate the four activities and adaptive cycle without historical/version-comparison language.
- [x] Extend the new-project example with a vague initial idea, collaborative alternatives, a chosen direction and transition into Research/Design; use clearly illustrative records. Update the new-project section and embedded records in docs/examples.md.
- [x] Extend the existing-project or handoff example to show returning to Explore after feedback and preserving an approved plan; show handoff during exploration with no implementation approval. Update the relevant existing-project and multi-agent sections and embedded records in docs/examples.md.
- [x] Keep example links pointed at the generated canonical contract; do not add tracked copies. Clearly label hypothetical results; do not claim live agent testing.
- [ ] Verify quick reference and generated full manual communicate the same loop, not extra formal gates.

#### 4. Website and downloads
- [x] Surface Explore within the workflow guide and existing navigation; update homepage principles, workflow visualization, getting-started and download copy. Keep the eight-guide structure.
- [x] Represent the four activities as a flexible cycle with feedback, not four mandatory serial steps; show human approval before Develop and human acceptance before accepted closure. Keep diagram labels accessible and responsive; adjust website/style.css only if needed.
- [ ] Generate website documentation, web wiki, full manual and Markdown downloads from canonical sources; ensure the Explore section is discoverable in the workflow guide and manual.
- [ ] Preserve existing public URLs and verify links/downloads. Do not publish this backlog or OLD/ in the website build.
- [ ] Update the separate native GitHub Wiki only if writable access is available; otherwise report the limitation and provide canonical web wiki links.

#### 5. Repository consistency
- [x] Update root PROJECT.md and STATE.md to reflect only confirmed decisions and actual progress; update QUESTIONS.md/RESEARCH.md for material questions/evidence. Link acceptance and verification to this upgrade record.
- [x] Audit prompts/research/daily-ai-tool-discoveries.md for workflow wording; keep research-only authorization, existing branch destinations, catalog schema and catalog content unchanged.
- [ ] Leave OLD/ and other branches untouched unless separately authorized. Do not publish an official release or change branch permissions without authorization.
- [ ] Update this backlog status as work proceeds and record actual commit links, verification evidence, open limitations and human acceptance.

#### 6. Verification and delivery
- [ ] Run Node.js 22 website build and embedded-template extraction and generated download checks; add/update structural checks for four activity names, Explore section presence, example contract consistency and internal links where useful.
- [ ] Review active public text for contradictory three-activity claims, mandatory Explore sequencing, false claims of empirical validation, or previous-version branding.
- [ ] Verify generated homepage, Explore section, navigation, manual and downloadable bootstrap; inspect desktop/mobile layout and keyboard navigation if tools permit.
- [ ] Verify GitHub Pages workflow build and deployment on the exact committed revision, and check live site if available.
- [x] Update VALIDATION.md with the Explore scenarios below and honest observed results. Live agent tests remain unverified until actually executed.
- [ ] Present changed files, test evidence, blockers and remaining work for human acceptance.

### Acceptance criteria

- [ ] Canonical contract explicitly defines Explore, Research, Design and Develop as four fluid activities.
- [ ] A user with only a vague idea is guided through exploration without premature code or forced sprint planning.
- [ ] A sufficiently defined request can skip Explore; not every iteration has to explore or research.
- [ ] Exploration proposes useful possibilities collaboratively, captures meaningful questions and stops or defers when directed.
- [ ] Unconfirmed ideas remain proposals; researched factual claims are sourced; confirmed intent is recorded through Design.
- [ ] Existing approved work is protected when feedback triggers exploration; material changes require revised approval.
- [ ] No implementation during Explore; any code or experiment still requires an approved sprint revision.
- [ ] Checkpoint and resume during Explore without chat history or invented approval; another agent can read the five core files and continue.
- [ ] Exactly five mandatory persistent project Markdown files and one file per actual sprint remain sufficient; no extra human gates.
- [ ] Generated individual downloads exactly match the bootstrap's embedded templates; examples, manual, web wiki and public website match the canonical contract.
- [ ] Structural checks and deployment results are recorded; actual agent behavior and inaccessible checks are explicitly distinguished from static validation.

### Practical pilot scenarios (pending; not executed)

| Scenario | Expected result |
|---|---|
| Empty folder + "I want to make a game" | Initialize five files; invite exploration; propose useful options and focused questions; no implementation |
| Specific feature request | Skip Explore if unnecessary; clarify enough to plan; seek sprint approval |
| Existing project with uncertain direction | Preserve files; explore based on approved context; record proposals without changing confirmed intent |
| Research needed during exploration | Transition to Research; evidence recorded separately from speculative suggestions |
| Mid-sprint user changes direction | Checkpoint/pause affected work; explore alternatives; preserve previous plan and approvals |
| Human wants a prototype | Design and approve a sprint before any implementation; record outcome truthfully |
| User chooses or defers a direction | End exploration without unnecessary further questions or forced new gate |
| Agent A explores, Agent B resumes | Transfer actual project files; incoming agent identifies pending choices and no implementation authorization |
| No file/network access | State capability limitation; do not invent setup, research or verification |
| Website/manual consistency | Same four activity definitions and boundaries; working links and downloads |

Execute in disposable workspaces with available agents; record model/tool, date, actual actions, evidence, failures and result. These are proposed tests, not results.

### Dependencies, risks and exclusions

- Risk: Explore becomes a mandatory ceremony or duplicates Research/Design. Mitigate through clear outputs and optional transitions.
- Risk: ideas are mistaken for commitments or authorization. Mitigate by explicitly labeling proposals and preserving sprint gates.
- Risk: bootstrap, contract, examples and generated docs drift. Mitigate with synchronized templates and structural/build checks.
- Risk: overlong brainstorming. Use focused collaboration and a clear stopping condition; general research prioritization remains U-003.
- Risk: separate native Wiki or live agent environments unavailable. Report and defer those checks, never claim success without evidence.
- Excluded: implementing U-002 through U-011; redesigning mandatory project file structure; adding a separate Explore document to adopting projects; permission tiers; mandatory integrations; unrelated branch or catalog changes.

### Approval and evidence

Implementation approval: operator, 2026-12-10, current conversation: "Do that now in the simplified version" (U-001 revision 1). Implementation covers the canonical embedded contract and templates, eight guides, example records, homepage, generated downloads, manual and catalog procedure wording only. No new tracked files or human gates. Other upgrades remain outside scope. Structural and deployment results must be recorded after execution; live agent pilot scenarios remain unverified. Human acceptance remains pending.

## U-012 — Single-source distribution and repository simplification

**Status:** Awaiting review. Operator authorized implementation on 2026-12-10.

- Canonical distribution: ADDF_BOOTSTRAP.md contains the contract and six templates (five project files, one sprint template).
- Root AGENTS.md is a short maintainer instruction to load the embedded canonical contract, plus repository-specific safeguards. Root project memory remains separate.
- Remove tracked starter-kit templates and duplicated example contracts; generate individual downloads from the bootstrap. Preserve project-specific example records and update links, documentation, build checks and U-001 planning references.
- Reserve research/ai-tools.csv and research/ai-tools.md at their exact paths on main and ADDF_light_games. Preserve procedure and catalog content; daily maintenance may continue under existing authorization. No changes to the other branch or OLD/.
- Verify generated templates, website deployment, catalog hashes and active links; report blocked checks before requesting human acceptance.

### Consolidation follow-up (2026-12-10)

The human authorized consolidating 19 guides into eight and combining 19 illustrative example files into docs/examples.md. Keep all sixteen project-specific memory and sprint records; the shared contract is generated. Keep existing public website guide aliases, both catalog paths and the catalog procedure unchanged. U-001 was subsequently approved for implementation; see its approval record above. Verify the consolidated build and request human acceptance of U-012.
