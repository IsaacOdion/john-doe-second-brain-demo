#!/usr/bin/env python3
"""Substring search over the vault's Markdown. Read-only.

Usage:
    python .scripts/search.py "formula pattern"            # all domains + journal
    python .scripts/search.py "outreach" --domain outreach # one parent tree
    python .scripts/search.py "leak" --path domains/skills # any subtree
    python .scripts/search.py "Mimi Coker" --wiki-only          # exclude sources

Prints path:line: matching text. Case-insensitive.
"""
import argparse
import sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("query", help="substring to search for")
    ap.add_argument("--domain", help="restrict to one parent domain tree")
    ap.add_argument("--path", help="restrict to a subtree, relative to vault root")
    ap.add_argument("--wiki-only", action="store_true",
                    help="exclude source/ archives and journal")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                    help="vault root (default: parent of .scripts/)")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    if args.path:
        bases = [root / args.path]
    elif args.domain:
        bases = [root / "domains" / args.domain]
        if not bases[0].is_dir():
            print(f"unknown domain: {args.domain}", file=sys.stderr)
            return 2
    else:
        bases = [root / "domains", root / "journal"]

    files = []
    for base in bases:
        if base.is_file():
            files.append(base)
        elif base.is_dir():
            files += sorted(base.rglob("*.md"))
    query = args.query.lower()
    hits = 0
    for f in files:
        rel = f.relative_to(root).as_posix()
        if args.wiki_only and ("/source/" in f"/{rel}" or rel.startswith("journal/")):
            continue
        try:
            lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for i, line in enumerate(lines, 1):
            if query in line.lower():
                print(f"{rel}:{i}: {line.strip()}")
                hits += 1
    if hits == 0:
        print("no matches", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
