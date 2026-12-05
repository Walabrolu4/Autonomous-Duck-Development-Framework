# ADDF 3.6 — Starter kit profiles (proposed)

**Existing canonical kit:** `starter-kit/blank/` is unchanged, and remains the complete ADDF 3.5 baseline. These profiles now have **candidate deterministic generators** that copy unmodified canonical files into a new directory. They are not separately approved file-contract schemas or certified host integrations.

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

## Candidate generator (new project only)

From the framework repository, run one of:

```sh
python3 scripts/create_addf_starter.py --profile minimal --output /tmp/my-addf-minimal
python3 scripts/create_addf_starter.py --profile standard --output /tmp/my-addf-standard
```

The generator consumes [Minimal](profiles/minimal.manifest) or [Standard](profiles/standard.manifest) file manifests, copies directly from `starter-kit/blank/`, never invokes a provider, and refuses destinations that already exist or reside inside this framework repository. The canonical Full kit remains available by copying `starter-kit/blank/` directly. Both generated profiles contain the original sprint requirements, blueprint, acceptance, dry run, implementation log, human review, and retrospective files, as well as `START_HERE.md`, `DECISIONS.md`, `QUESTIONS.md`, and `RISKS.md` referenced by the canonical operating contract. The original permission rules still apply.

**Important:** The files are still templates. Customize `SECURITY.md`, `AGENTS.md`, `DOMAIN.md`, `STATE.md`, and the sprint pack before use. Add `DECISIONS.md` when a significant decision or new dependency is requested; record `QUESTIONS.md`, `RISKS.md`, and retrospective records when the relevant workflow requires them. Do not consider these profiles production-certified until a real-project migration trial and human review are complete.

## Validate the generated project

Once created and customized, run the validator from the framework checkout, passing the new project directory and the **matching** profile:

```sh
python3 scripts/validate_addf.py /tmp/my-addf-minimal --profile minimal
python3 scripts/validate_addf.py /tmp/my-addf-standard --profile standard
```

These profiles check the corresponding durable project-brain files and sprint contracts. `--profile template` is reserved for unconfigured template fixtures; it skips the human-evidence audits and must not be used to claim a real project's approval state. Warnings about unfilled placeholders are expected until the project is configured. No profile validator authenticates human consent or authorizes implementation.
