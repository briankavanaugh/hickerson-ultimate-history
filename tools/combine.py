#!/usr/bin/env python3
"""Build the single-file edition (dist/) from the split Markdown files.

The split files are the source of truth. This script concatenates them in
table-of-contents order, demotes each file's headings one level, adds an
anchor per file, and rewrites cross-file links to in-page anchors.

Usage:  python tools/combine.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dist", "Hickerson - Ultimate History of Network Radio Programming (complete).md")

NAV_LINE = re.compile(r"^\[Contents\]\([^)]*\).*$", re.M)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def ordered_files():
    """Files in the order README.md's Contents lists them."""
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    files = []
    for target in LINK.findall(readme):
        if target.startswith(("http", "#")) or not target.endswith(".md"):
            continue
        path = os.path.normpath(target)
        if path.split(os.sep)[0] not in ("front-matter", "shows", "appendices") and path != "supplements.md":
            continue
        if path not in files and os.path.exists(os.path.join(ROOT, path)):
            files.append(path)
    return files


def stem(path):
    return os.path.splitext(os.path.basename(path))[0]


def rewrite_links(text):
    def repl(m):
        target = m.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        path, _, frag = target.partition("#")
        if not path.endswith(".md"):
            return m.group(0)
        if frag:
            return f"](#{frag})"
        if os.path.basename(path).lower() == "readme.md":
            return "](#contents)"
        return f"](#file-{stem(path)})"
    return LINK.sub(repl, text)


def demote(text):
    return re.sub(r"^(#{1,5}) ", lambda m: "#" + m.group(1) + " ", text, flags=re.M)


def main():
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    # Drop the repository-only section from the book edition.
    readme = re.sub(r"\n## Contributing\n.*?(?=\n## )", "\n", readme, flags=re.S)
    readme = readme.replace("## Contents", '<a id="contents"></a>\n\n## Contents', 1)
    parts = [rewrite_links(readme).rstrip()]
    for path in ordered_files():
        text = open(os.path.join(ROOT, path), encoding="utf-8").read()
        text = NAV_LINE.sub("", text).strip()
        parts.append(f'<a id="file-{stem(path)}"></a>\n\n' + demote(rewrite_links(text)))
    out = "\n\n".join(parts)
    out = re.sub(r"\n{3,}", "\n\n", out).rstrip() + "\n"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print(f"wrote {os.path.relpath(OUT, ROOT)} ({len(out.encode('utf-8')):,} bytes, {len(ordered_files())} files)")


if __name__ == "__main__":
    sys.exit(main())
