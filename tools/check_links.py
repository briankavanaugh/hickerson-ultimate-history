#!/usr/bin/env python3
"""Check every internal link and anchor in the split files and the dist/ file.

Fails (exit code 1) on: links to missing files, links to missing anchors,
and anchor ids used more than once across the book (they must be unique so
the single-file edition works).

Usage:  python tools/check_links.py
"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')
LINK = re.compile(r"\]\(([^)\s]+)\)")
SKIP = {"REVIEW.md", "CONTRIBUTING.md"}


def main():
    src = [p for p in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)
           if os.sep + "dist" + os.sep not in p]
    anchors, problems = {}, []
    all_ids = collections.Counter()
    for p in src:
        ids = ANCHOR.findall(open(p, encoding="utf-8").read())
        anchors[os.path.normpath(p)] = set(ids)
        if os.path.basename(p) not in SKIP:
            all_ids.update(ids)
    for i, n in all_ids.items():
        if n > 1:
            problems.append(f"duplicate anchor id '{i}' ({n} times)")
    for p in src:
        if os.path.basename(p) in SKIP:
            continue  # documentation files: their examples are not real links
        text = open(p, encoding="utf-8").read()
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path, _, frag = target.partition("#")
            tgt = os.path.normpath(os.path.join(os.path.dirname(p), path)) if path else os.path.normpath(p)
            rel = os.path.relpath(p, ROOT)
            if os.path.isdir(tgt):
                continue
            if tgt not in anchors:
                problems.append(f"{rel}: link to missing file '{target}'")
            elif frag and frag not in anchors[tgt]:
                problems.append(f"{rel}: link to missing anchor '{target}'")
    for p in glob.glob(os.path.join(ROOT, "dist", "*.md")):
        text = open(p, encoding="utf-8").read()
        ids = set(ANCHOR.findall(text))
        for target in LINK.findall(text):
            if target.startswith("#") and target[1:] not in ids:
                problems.append(f"dist: link to missing anchor '{target}'")
    for line in problems[:200]:
        print(line)
    print(f"{len(src)} files, {sum(all_ids.values()):,} anchors, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
