# Handoffs across AI agents

ADDF does not depend on a single model or conversation. Use the same project files with any capable agent that has authorized access to the workspace.

## Outgoing agent
At a checkpoint or before stopping, update STATE.md with current activity, active sprint and revision, approval reference, completed and remaining work, blockers, exact next action, relevant paths, Git branch/commit and uncommitted changes (or unavailable), verification status and ownership. Store detailed results in the sprint and durable decisions in project memory.

## Incoming agent
Read AGENTS.md, PROJECT.md and STATE.md. Load relevant questions, research and the active sprint. Inspect actual workspace state, reconcile discrepancies and verify the recorded approval before continuing. If authorization cannot be established, return to Design and ask the human.

Do not redo completed work or assume access to the prior chat. Do not share secrets. Coordinate ownership; avoid overlapping implementation work by multiple agents.

## Suggested handoff request
"Checkpoint this project for another agent. Update STATE.md and the active sprint with the verified state and exact next action."

## Suggested resume request
"Read AGENTS.md, PROJECT.md and STATE.md, check the active sprint and resume within the authorized scope."

## Across machines and tools
An agent must have access to the real project files. Share the approved repository/branch and transfer relevant uncommitted work using an authorized method; a commit hash or chat summary alone is insufficient. If Git is unavailable, record workspace paths and actual file changes. A handoff transfers context, not tool permissions. Explicitly ask agents that do not automatically read AGENTS.md to load it. After a long break, recheck requirements, assumptions, dependencies, approval and verification evidence against reality before resuming.
