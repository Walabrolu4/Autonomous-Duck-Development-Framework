# Project memory and handoffs

## AGENTS.md
The operating contract: activities, approval, security, verification and handoffs. Read it first.

## PROJECT.md
Confirmed purpose, users, scope, requirements, architecture, constraints and durable decisions. Reference authoritative existing documents.

## STATE.md
Current progress, roadmap, risks, next action, active sprint, approval reference and handoff context. During Explore, record the goal, tentative possibilities, pending human choices and next action; leave this section empty when irrelevant. Update at meaningful checkpoints.

## QUESTIONS.md
Consequential unknowns, contradictions, assumptions and exploratory hypotheses. Label options as proposals. Give each a Q-ID, owner, impact, status, blocking flag and resolution.

## RESEARCH.md
Investigated evidence, sources, options, trade-offs, recommendations and confidence. Speculation is not a finding. Link each investigation to relevant Q-IDs.

## sprints/
One Markdown file per actual sprint, named NNN-short-name.md. Store objective, plan, scope, acceptance criteria, approval history, execution evidence and human review together.

Existing project documents remain in their original locations. Add more files only when their size or purpose genuinely justifies them, with human agreement. Do not duplicate information across files.

## Source of truth
AGENTS.md contains the sprint structure; the generated sprint template is a convenience, not an installed dependency. Project intent belongs in PROJECT.md, evidence in RESEARCH.md, gaps in QUESTIONS.md, current progress and handoff in STATE.md, and sprint-specific approvals and evidence in the sprint record. Link between files rather than repeating entire records.

## Handoffs across AI agents

ADDF does not depend on a single model or conversation. Use the same project files with any capable agent that has authorized access to the workspace.

### Outgoing agent
At a checkpoint or before stopping, update STATE.md with current activity, active sprint and revision, approval reference, completed and remaining work, blockers, exact next action, relevant paths, Git branch/commit and uncommitted changes (or unavailable), verification status and ownership. Store detailed results in the sprint and durable decisions in project memory.

### Incoming agent
Read AGENTS.md, PROJECT.md and STATE.md. Load relevant questions, research and the active sprint. Inspect actual workspace state, reconcile discrepancies and verify the recorded approval before continuing. If implementation authorization cannot be established, return to Design and ask the human. If handing off Explore without a sprint, resume pending possibilities and questions from STATE.md; do not infer permission to implement.

Do not redo completed work or assume access to the prior chat. Do not share secrets. Coordinate ownership; avoid overlapping implementation work by multiple agents.

### Suggested handoff request
"Checkpoint this project for another agent. Update STATE.md and the active sprint with the verified state and exact next action."

### Suggested resume request
"Read AGENTS.md, PROJECT.md and STATE.md, check the active sprint and resume within the authorized scope."

### Across machines and tools
An agent must have access to the real project files. Share the approved repository/branch and transfer relevant uncommitted work using an authorized method; a commit hash or chat summary alone is insufficient. If Git is unavailable, record workspace paths and actual file changes. A handoff transfers context, not tool permissions. Explicitly ask agents that do not automatically read AGENTS.md to load it. After a long break, recheck requirements, assumptions, dependencies, approval and verification evidence against reality before resuming.
