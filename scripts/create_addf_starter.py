#!/usr/bin/env python3
"""Create a new Minimal or Standard ADDF kit from canonical, unchanged templates.

No network/subprocess. Never overwrite an existing destination. No deletion.
Not a release or approval: run in a disposable destination first.
"""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "starter-kit" / "blank"
PROFILES = ROOT / "starter-kit" / "profiles"
ESSENTIAL = {
    "AGENTS.md", "SECURITY.md", "DOMAIN.md", "STATE.md", "COMMANDS.md",
    "planning/sprints/sprint_001/requirements.md",
    "planning/sprints/sprint_001/blueprint.md",
    "planning/sprints/sprint_001/acceptance.md",
    "planning/sprints/sprint_001/dry_run.md",
    "planning/sprints/sprint_001/implementation_log.md",
    "planning/sprints/sprint_001/human_review.md",
    "planning/sprints/sprint_001/retrospective.md",
    "DECISIONS.md", "QUESTIONS.md", "RISKS.md", "START_HERE.md",
}


def profile_files(profile):
    if profile not in ("minimal", "standard"):
        raise ValueError("unsupported profile")
    raw = (PROFILES / (profile + ".manifest")).read_text(encoding="utf-8")
    names = [s.strip() for s in raw.splitlines()
             if s.strip() and not s.lstrip().startswith("#")]
    if len(names) != len(set(names)):
        raise ValueError("duplicate manifest entry")
    if not ESSENTIAL.issubset(names):
        raise ValueError("profile omits essential ADDF approvals or safety files")
    for name in names:
        rel = Path(name)
        source = (SOURCE / rel).resolve()
        if rel.is_absolute() or ".." in rel.parts or not source.is_relative_to(SOURCE.resolve()):
            raise ValueError("unsafe manifest entry: " + name)
        if not source.is_file():
            raise ValueError("missing canonical template: " + name)
    return names


def create(profile, destination):
    """Copy only canonical listed files into a brand-new directory."""
    names = profile_files(profile)
    destination = Path(destination)
    if destination.exists() or destination.is_symlink():
        raise FileExistsError("destination already exists; refusing overwrite: " +
                              str(destination))
    # Explicitly refuse destinations under the repository itself.
    if destination.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError("use a new path outside the framework repository")
    destination.mkdir(parents=True, exist_ok=False)
    try:
        for name in names:
            out = destination / name
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / name, out)
    except Exception:
        # Avoid partial auto-deletion: leave the partial destination visible.
        raise
    return names


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--profile", choices=("minimal", "standard"), required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    names = create(args.profile, args.output)
    print(f"Created {args.profile} ADDF kit at {args.output} ({len(names)} files)")
    print("Template only: configure SECURITY.md and project state before use.")
    print("Implementation still requires a human-approved original ADDF dry run.")


if __name__ == "__main__":
    main()
