---
name: addf
description: Provider-neutral ADDF guide to research, plan, authorize, implement, review and resume file-first software projects while preserving human control.
---

# ADDF — portable project operating skill (candidate)

This document describes the framework; a host must explicitly support and discover it before any integration claim is made. It needs no provider keys or orchestrator. Project-local `SECURITY.md`, `AGENTS.md`, `STATE.md` and approved sprint records are authoritative over this general guide.

1. Read security restrictions before project context. Load only the safe files needed.
2. Identify project state, three-mode write permissions, active sprint, and permission level.
3. Within one visible chat, route Research/Design/Develop safely using the [main framework router](../../../../prompts/ROUTE.md) if installed; otherwise follow the project's `AGENTS.md`.
4. For consequential choices request actual human Gate D. For implementation produce the full seven-section `dry_run.md` and request exact human Gate I with the existing ADDF authorization text and Level 0–4 scope.
5. Before edits verify current files, branch/worktree, approved paths/commands/dependencies, and plan revision; otherwise stop.
6. Run only authorized checks, record results without exaggerating. Request an actual human Gate A using `human_review.md`; CI is never human acceptance.
7. When switching providers, chats or worktrees, re-verify persisted state and permissions rather than trusting copied chat context.

**Compatibility:** Conceptual/portable guidance only. No claims that consumer subscriptions, same-thread switching or any particular client integration have been live verified. Host-specific adapters are optional.
