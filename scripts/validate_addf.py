#!/usr/bin/env python3
"""Read-only, stdlib-only structural audit for original ADDF 3.5 project files.

Passing means the checked files appear consistent, NOT that a human approved,
that source edits were authorized, or that an outcome was accepted.
"""
import argparse
import json
import re
from pathlib import Path

CORE = ("AGENTS.md", "DOMAIN.md", "STATE.md", "SECURITY.md")
FULL = ("COMMANDS.md", "DECISIONS.md", "QUESTIONS.md", "RISKS.md",
        "GIT_STRATEGY.md", "STYLE_GUIDE.md", "PROMPT_CHANGELOG.md")
MINIMAL = ("COMMANDS.md", "DECISIONS.md", "QUESTIONS.md", "RISKS.md",
           "START_HERE.md")
STANDARD = MINIMAL + ("GIT_STRATEGY.md", "STYLE_GUIDE.md",
                      "planning/backlog.md")
STATE_FIELDS = ("Active Scale", "Current Mode", "Active Release", "Active Feature",
                "Active Sprint", "Current Status", "Next Step")
DRY_SECTIONS = ("Files to Create", "Files to Modify", "Files to Move or Delete",
                "Commands to Run", "Dependencies Requested", "Risks", "Ambiguities")
LINK = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")
STATE_FIELD = re.compile(r"^\*\*(.+?):\*\*\s*(.*)$", re.M)
PLACEHOLDER = re.compile(r"\[[^\]]+\]|\`\[[^\]]+\]\`")


def inspect(root: Path, profile: str = "full"):
    root = root.resolve()
    issues = []
    checked = 0
    cache = {}

    def issue(level, code, path, message):
        issues.append(dict(level=level, code=code, file=str(path), message=message))

    def read(relative, mandatory=True):
        nonlocal checked
        if relative in cache:
            return cache[relative]
        path = root / relative
        if not path.resolve().is_relative_to(root):
            issue("fail", "PATH_ESCAPE", relative, "Path escapes project root")
            return None
        if not path.is_file():
            if mandatory:
                issue("fail", "MISSING_FILE", relative, "Required ADDF file missing")
            return None
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            issue("fail", "UNREADABLE_FILE", relative, "Cannot read UTF-8 file")
            return None
        checked += 1
        cache[relative] = text
        return text

    for name in CORE:
        read(name)
    profile_files = {"full": FULL, "minimal": MINIMAL,
                     "standard": STANDARD, "template": ()}
    if profile not in profile_files:
        raise ValueError("Unsupported ADDF validator profile")
    for name in profile_files[profile]:
        read(name)
    state = read("STATE.md", mandatory=False)
    if state is not None:
        found = dict(STATE_FIELD.findall(state))
        for field in STATE_FIELDS:
            if field not in found:
                issue("fail", "STATE_FIELD", "STATE.md", f"Missing {field}")
            elif not found[field].strip():
                issue("warn", "STATE_EMPTY", "STATE.md", f"Empty {field}")
        mode = found.get("Current Mode", "")
        if not PLACEHOLDER.search(mode) and not any(x in mode for x in
                ("Research Mode", "Design Mode", "Develop Mode", "None")):
            issue("warn", "MODE_UNKNOWN", "STATE.md", "Unrecognized current mode")

    sprints = sorted((root / "planning/sprints").glob("sprint_*")) if (root / "planning/sprints").is_dir() else []
    for sprint in sprints:
        if not sprint.is_dir():
            continue
        relative = sprint.relative_to(root)
        for name in ("requirements.md", "blueprint.md", "acceptance.md"):
            read(str(relative / name))
        dry = read(str(relative / "dry_run.md"), mandatory=False)
        if dry:
            for name in DRY_SECTIONS:
                if not re.search(r"^##\s+(?:\d+\.\s*)?" + re.escape(name) + r"\s*$", dry, re.M | re.I):
                    issue("fail", "DRY_SECTION", relative / "dry_run.md", f"Missing {name}")
            if "Dry run approved." in dry and "Permission Level" not in dry:
                issue("warn", "APPROVAL_UNSCOPED", relative / "dry_run.md",
                      "Approval text without permission-level reference")
        if dry and profile != "template":
            # Optional 3.6 audit only: recorded fields are NOT permission grants.
            # Legacy dry runs without this heading remain untouched.
            heading = re.compile(r"^## Implementation Authorization\s*$", re.M)
            headings = list(heading.finditer(dry))
            if len(headings) > 1:
                issue("fail", "GATE_I_DUPLICATE_SECTION",
                      relative / "dry_run.md",
                      "Multiple authorization sections are ambiguous")
            for heading_match in headings:
                section_end = re.search(r"^## ", dry[heading_match.end():], re.M)
                end = (heading_match.end() + section_end.start()
                       if section_end else len(dry))
                authorization = dry[heading_match.end():end]
                pairs = [(key.lower().strip().replace(" ", "_"), val.strip())
                         for key, val in re.findall(
                             r"^\*\*([^*]+):\*\*\s*(.*)$", authorization, re.M)]
                fields = {}
                duplicates = set()
                for key, value in pairs:
                    if key in fields:
                        duplicates.add(key)
                    fields[key] = value
                if duplicates:
                    issue("fail", "GATE_I_DUPLICATE_FIELD",
                          relative / "dry_run.md",
                          "Repeated authorization fields: " +
                          ", ".join(sorted(duplicates)))
                status = fields.get("status", "").lower()
                if status == "approved":
                    required = ("plan_revision", "permission_level",
                                "reviewer", "date", "scope_reference")
                    def complete(value):
                        return bool(value and value.lower() not in
                                    ("none", "pending", "unknown")
                                    and not PLACEHOLDER.search(value))
                    missing = [key for key in required
                               if not complete(fields.get(key))]
                    level = fields.get("permission_level", "")
                    if complete(level) and level not in ("1", "2", "3", "4"):
                        missing.append("valid permission_level 1–4")
                    dry_level = re.search(
                        r"^\*\*Permission Level:\*\*\s*(.*)$", dry, re.M)
                    if dry_level and complete(dry_level.group(1)) and (
                            dry_level.group(1).strip() != level):
                        missing.append("matching dry-run permission level")
                    if missing:
                        issue("fail", "GATE_I_EVIDENCE",
                              relative / "dry_run.md",
                              "Claimed Gate I missing/inconsistent: " +
                              ", ".join(missing))
                    issue("warn", "GATE_I_UNAUTHENTICATED",
                          relative / "dry_run.md",
                          "Recorded Gate I cannot prove human consent or plan identity")
                elif status not in ("pending", "rejected", "withdrawn"):
                    issue("warn", "GATE_I_STATUS", relative / "dry_run.md",
                          "Missing or unrecognized authorization status")
        review = read(str(relative / "human_review.md"), mandatory=False)
        if review and "Overall decision" not in review:
            issue("warn", "REVIEW_STRUCTURE", relative / "human_review.md",
                  "Review missing overall decision section")
        if review and profile != "template":
            # This only audits whether a claimed approval has supporting
            # fields; it cannot authenticate the reviewer or observation.
            claimed = re.search(
                r"^\*\*\[x\] (?:Approved|Approved with conditions)\*\*",
                review, re.M | re.I)
            if claimed:
                section = review.split("## Approval signature", 1)
                signature = section[1] if len(section) == 2 else ""
                reviewer = re.search(r"^\*\*Reviewer:\*\*\s*(.+)$",
                                     signature, re.M)
                date = re.search(r"^\*\*Date:\*\*\s*(.+)$",
                                 signature, re.M)
                def concrete(match):
                    return bool(match and match.group(1).strip()
                                and not PLACEHOLDER.search(match.group(1))
                                and match.group(1).strip().lower()
                                not in ("none", "pending", "unknown"))
                if not concrete(reviewer) or not concrete(date):
                    issue("fail", "REVIEW_EVIDENCE", relative / "human_review.md",
                          "Claimed acceptance lacks concrete reviewer and date")
                issue("warn", "REVIEW_UNAUTHENTICATED", relative / "human_review.md",
                      "Recorded review cannot establish real human identity or consent")

    # Limited Markdown link checks: only documented project-brain Markdown;
    # never recursively read arbitrary project source or secret files.
    for rel in ("README.md", "START_HERE.md"):
        text = read(rel, mandatory=False)
        if not text:
            continue
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target, re.I) or target.startswith("/") or target.startswith("#"):
                continue
            candidate = (root / rel).parent / target.split("?", 1)[0]
            if not candidate.resolve().is_relative_to(root):
                issue("fail", "LINK_ESCAPE", rel, f"Link leaves project: {target}")
            elif not candidate.exists():
                issue("warn", "BROKEN_LINK", rel, f"Unresolved local link: {target}")

    # A blank starter kit intentionally has placeholders.
    if profile != "template":
        for name in CORE + profile_files[profile]:
            text = read(name, mandatory=False)
            if text is not None and PLACEHOLDER.search(text):
                issue("warn", "TEMPLATE_PLACEHOLDER", name,
                      "Unfilled bracketed placeholder; verify before use")
    return {"status": "FAIL" if any(i["level"] == "fail" for i in issues)
            else "WARN" if issues else "PASS",
            "files_checked": checked, "findings": issues,
            "note": "Static contract evidence only; no human approvals authenticated."}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--profile", choices=("full", "standard", "minimal", "template"), default="full")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true",
                    help="Treat warnings as nonzero exit status")
    args = ap.parse_args()
    result = inspect(Path(args.root), args.profile)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"ADDF {result['status']}: {result['files_checked']} files checked")
        for item in result["findings"]:
            print(f"{item['level'].upper()}: {item['code']} {item['file']}: {item['message']}")
    raise SystemExit(1 if result["status"] == "FAIL" else
                     2 if args.strict and result["status"] == "WARN" else 0)


if __name__ == "__main__":
    main()
