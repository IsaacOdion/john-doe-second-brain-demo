#!/usr/bin/env python3
"""The only sanctioned log writer; also records sources in the hash manifest.

Usage:
    python .scripts/log.py --domain skills --type ingest \
      --title "Formula patterns" \
      --detail "source: domains/skills/source/formula-patterns.md (routed from root raw/)" \
      --detail "pages: summaries/2026-12-13-formula-patterns (created)" \
      --record-source domains/skills/source/formula-patterns.md

Appends `## [YYYY-MM-DD] type | Title` plus one bullet per --detail to
domains/<domain>/wiki/log.md (created with its H1 if missing). Existing
entries are never edited. --record-source may be repeated; each archived
source is hashed into .scripts/source-manifest.json. Recording a source
whose hash differs from an existing entry is refused: sources are immutable,
a correction is a new source file.
"""
import argparse
import datetime
import hashlib
import json
import sys
from pathlib import Path


def record_sources(root, paths, date, origin):
    mpath = root / ".scripts/source-manifest.json"
    manifest = json.loads(mpath.read_text()) if mpath.exists() else {}
    for p in paths:
        f = (root / p).resolve()
        if not f.is_file():
            print(f"record-source: no such file: {p}", file=sys.stderr)
            return False
        rel = f.relative_to(root).as_posix()
        digest = hashlib.sha256(f.read_bytes()).hexdigest()
        existing = manifest.get(rel)
        if existing and existing.get("sha256") != digest:
            print(f"record-source: {rel} already recorded with a different hash; "
                  "sources are immutable — archive the correction as a new file",
                  file=sys.stderr)
            return False
        if not existing:
            manifest[rel] = {"sha256": digest, "recorded": date, "origin": origin}
            print(f"recorded {rel} in source manifest")
    mpath.parent.mkdir(parents=True, exist_ok=True)
    mpath.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--domain", help="parent domain whose log to append to")
    ap.add_argument("--type", choices=["ingest", "query", "lint", "note"],
                    help="entry type")
    ap.add_argument("--title", help="entry title")
    ap.add_argument("--detail", action="append", default=[],
                    help="one bullet line (repeatable)")
    ap.add_argument("--date", default=datetime.date.today().isoformat(),
                    help="entry date YYYY-MM-DD (default: today)")
    ap.add_argument("--record-source", action="append", default=[],
                    metavar="PATH", help="archive-record a source file (repeatable)")
    ap.add_argument("--origin", default="routed from root raw/",
                    help="manifest origin note for recorded sources")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                    help="vault root (default: parent of .scripts/)")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    try:
        datetime.date.fromisoformat(args.date)
    except ValueError:
        print(f"invalid --date: {args.date}", file=sys.stderr)
        return 2

    if args.record_source and not record_sources(
            root, args.record_source, args.date, args.origin):
        return 1

    if not (args.domain or args.type or args.title):
        return 0 if args.record_source else ap.error(
            "--domain, --type and --title are required (or use --record-source alone)")
    if not (args.domain and args.type and args.title):
        ap.error("--domain, --type and --title must be given together")
    log = root / "domains" / args.domain / "wiki/log.md"
    if not (root / "domains" / args.domain).is_dir():
        print(f"unknown domain: {args.domain}", file=sys.stderr)
        return 2
    if not log.exists():
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(f"# {args.domain.capitalize()} log\n")
    entry = f"\n## [{args.date}] {args.type} | {args.title}\n"
    entry += "".join(f"- {d}\n" for d in args.detail)
    with log.open("a", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"appended to {log.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
