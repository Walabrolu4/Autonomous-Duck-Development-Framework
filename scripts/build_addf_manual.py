#!/usr/bin/env python3
"""Build deterministic ADDF 3.6 review-manual preview from selected canonical wiki pages.

Read-only by default (--check). --write deliberately updates the preview.
This does not replace the original 3.5 wiki or publish a release.
"""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs/manual-36-manifest.txt"
OUTPUT = ROOT / "docs/ADDF_36_MANUAL_PREVIEW.md"


def build():
    names = [s.strip() for s in MANIFEST.read_text(encoding="utf-8").splitlines()
             if s.strip() and not s.startswith("#")]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate chapter in manifest")
    chapters = ["# ADDF 3.6 — Review Manual Preview",
                "",
                "> Candidate documentation assembled from original ADDF and proposed 3.6 addenda.",
                "> This is not an approved 3.6 release or a replacement for the canonical wiki.",
                ""]
    for index, rel in enumerate(names, start=1):
        path = (ROOT / rel).resolve()
        if not path.is_relative_to(ROOT) or path.suffix != ".md" or not path.is_file():
            raise ValueError("Missing/unsafe source chapter: " + rel)
        source = path.read_text(encoding="utf-8").strip()
        chapters.extend((f"## Chapter {index}: {rel}", "", source, ""))
    return "\n".join(chapters).rstrip() + "\n"


def main():
    p = argparse.ArgumentParser()
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--write", action="store_true")
    args = p.parse_args()
    content = build()
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            raise SystemExit("ADDF 3.6 manual preview drift: run --write and review")
        print("ADDF 3.6 manual preview matches canonical sources.")
    else:
        OUTPUT.write_text(content, encoding="utf-8")
        print("Wrote", OUTPUT)


if __name__ == "__main__":
    main()
