# ADDF 3.6 — Starter kit profiles (proposed)

**Existing canonical kit:** `starter-kit/blank/` is unchanged, and remains the complete ADDF 3.5 baseline. These profiles are adoption guides, not replacements or newly implemented file-contract schemas.

| Profile | Best for | Start from |
| --- | --- | --- |
| Minimal | Small experiments or short prototypes | [minimal profile](profiles/minimal.md) |
| Standard | Typical independent software projects | [standard profile](profiles/standard.md) |
| Full | Mature, regulated, long-lived or complex systems | Existing `blank/` + feature/release cycles |

All profiles retain Research, Design, Develop, permission levels 0–4, dry run and human final review. In the minimal profile, optional documentation may be written *on demand*, but no implementation is authorized without its sprint pack and dry run.

## Migration requirements
1. Back up the project and review its existing security policy, git state and project contracts.
2. Map existing decisions, approvals, release/feature/sprint artifacts into a proposed new profile **without deleting originals**.
3. Identify missing required files and conflicting state; record differences and obtain approval before migrating.
4. Ensure the selected profile retains the same authorization and human review semantics.
5. Test the migration with a disposable copy, compare files/links, then explicitly approve any deletion or restructuring.
6. Moving from Minimal to Standard/Full is additive; moving downward is a separate destructive-scope migration and is not automatic.

Do not copy Light Games' `GAME.md` or game sprint contracts into the general ADDF schema.
