# Example: an inventory feature

This is an illustrative workflow, not a record of a completed implementation.

## Understand and research
The human wants a game inventory. The agent records capacity and stacking as Q-001 and Q-002 and investigates whether existing pickup code supports integration. The human confirms 20 slots and automatic stacking. Research records the relevant interfaces and limitations.

## Plan the sprint
Sprint 003 proposes item data, inventory logic, pickup integration and UI. Acceptance criteria cover capacity, stacking, removal and unaffected existing interactions. Persistence is excluded. The plan lists affected files, commands and risks.

## Human approval
The human approves revision 1. The agent records the actual approval, implements only the approved scope and records checks. If persistence becomes necessary, the agent requests a revised approval rather than adding it silently.

## Handoff and acceptance
If another agent takes over, it reads STATE.md and the sprint, validates actual work and continues from the next action. When verification is complete, the human accepts or requests rework. The agent updates the roadmap and project memory.

## Worked project records
These are synthetic, illustrative snapshots; no actual agent runs or test execution are claimed. Each includes the five core files and sprint records.
- [New project](examples-new.md)
- [Existing project](examples-existing.md)
- [Multi-agent handoff](examples-handoff.md)
