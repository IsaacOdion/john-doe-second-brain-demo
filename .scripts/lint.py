#!/usr/bin/env python3
"""Structural health check for the second-brain vault. Read-only.

Usage:
    python .scripts/lint.py                 # whole vault
    python .scripts/lint.py --domain skills # one parent + its subdomains
    python .scripts/lint.py --json          # machine-readable report

Exit 0 when clean, 1 on any error. Warnings and suggestions never fail.
Schema documents (.schema/, AGENTS.md, README.md) are not linted for links:
their placeholder examples are not vault links.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

CATEGORIES = {"summaries": "summary", "entities": "entity",
              "concepts": "concept", "answers": "answer"}
STRUCTURAL = {"index", "log", "overview", "SUBDOMAIN"}
STATUSES = {"active", "stub", "superseded"}
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]")
LOG_RE = re.compile(r"^## \[(\d{4}-\d{2}-\d{2})\] (ingest|query|lint|note) \| (.+)$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

findings = []  # dicts: severity, path, message, fix


def add(severity, path, message, fix):
    findings.append({"severity": severity, "path": str(path),
                     "message": message, "fix": fix})


def parse_frontmatter(text):
    """Minimal YAML subset: scalars, [a, b] lists, quoted wikilink lists."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    raw, body = text[4:end], text[end + 4:]
    fm = {}
    for line in raw.splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        m = re.match(r"^([\w-]+):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        val = re.sub(r"\s+#.*$", "", val) if "[[" not in val else val
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            items = re.findall(r'"([^"]*)"|\'([^\']*)\'|([^,\[\]]+)', inner) if inner else []
            fm[key] = [next(g for g in t if g != "").strip() for t in items]
        else:
            fm[key] = val.strip("\"'")
    return fm, body


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`]*`", "", text)


def valid_date(s):
    if not isinstance(s, str) or not DATE_RE.match(s):
        return False
    try:
        datetime.date.fromisoformat(s)
        return True
    except ValueError:
        return False


class Vault:
    def __init__(self, root):
        self.root = root
        self.parents = sorted(p for p in (root / "domains").glob("*") if p.is_dir()) \
            if (root / "domains").is_dir() else []
        self.containers = []  # dicts: path, parent, slug(None=parent), wiki
        for parent in self.parents:
            self.containers.append({"path": parent, "parent": parent.name,
                                    "slug": None, "wiki": parent / "wiki"})
            subs = parent / "subdomains"
            if subs.is_dir():
                for sub in sorted(p for p in subs.glob("*") if p.is_dir()):
                    self.containers.append({"path": sub, "parent": parent.name,
                                            "slug": sub.name, "wiki": sub / "wiki"})
        self.pages = []       # wiki pages
        self.sources = []     # true source + journal files
        for c in self.containers:
            if c["wiki"].is_dir():
                for f in sorted(c["wiki"].rglob("*.md")):
                    rel = f.relative_to(c["wiki"])
                    kind = rel.parts[0] if len(rel.parts) > 1 else f.stem
                    self.pages.append({"file": f, "container": c, "kind": kind})
        for parent in self.parents:
            src = parent / "source"
            if src.is_dir():
                self.sources += [f for f in sorted(src.rglob("*"))
                                 if f.is_file() and f.name != ".gitkeep"]
        journal = root / "journal"
        if journal.is_dir():
            self.sources += [f for f in sorted(journal.rglob("*"))
                             if f.is_file() and f.name != ".gitkeep"]
        # link resolution maps
        self.by_stem, self.by_path = {}, {}
        targets = [p["file"] for p in self.pages] + self.sources + \
            [c["path"] / "SUBDOMAIN.md" for c in self.containers if c["slug"]]
        for f in targets:
            if not f.exists():
                continue
            self.by_stem.setdefault(f.stem, []).append(f)
            rel = f.relative_to(root).as_posix()
            self.by_path[rel[:-3] if rel.endswith(".md") else rel] = f
            self.by_path[rel] = f

    def rel(self, f):
        return f.relative_to(self.root).as_posix()

    def resolve(self, target, from_container=None):
        """Return (file or None, ambiguous bool)."""
        target = target.strip()
        if "/" in target:
            if target in self.by_path:
                return self.by_path[target], False
            suffix = [f for p, f in self.by_path.items()
                      if p.endswith("/" + target)]
            uniq = sorted(set(suffix))
            if len(uniq) == 1:
                return uniq[0], False
            return None, len(uniq) > 1
        # bare name: container-local structural page wins
        if from_container is not None and target in STRUCTURAL:
            local = from_container["wiki"] / f"{target}.md"
            if local.exists():
                return local, False
            if target == "SUBDOMAIN" and from_container["slug"]:
                local = from_container["path"] / "SUBDOMAIN.md"
                if local.exists():
                    return local, False
        matches = self.by_stem.get(target, [])
        if len(matches) == 1:
            return matches[0], False
        return None, len(matches) > 1

    def container_of(self, f):
        for c in self.containers:
            try:
                f.relative_to(c["wiki"])
                return c
            except ValueError:
                pass
        return None

    def is_source(self, f):
        return f in self.sources

    def source_owner_ok(self, f, parent):
        rel = self.rel(f)
        return rel.startswith(f"domains/{parent}/source/") or rel.startswith("journal/")


def check_shape(v):
    for parent in v.parents:
        for req in ["source", "wiki/index.md", "wiki/log.md", "wiki/overview.md"] + \
                   [f"wiki/{c}" for c in CATEGORIES]:
            if not (parent / req).exists():
                add("error", v.rel(parent), f"parent domain missing {req}",
                    "scaffold it per AGENTS.md layout")
    seen_slugs = {}
    for c in v.containers:
        if not c["slug"]:
            continue
        key = (c["parent"], c["slug"])
        if key in seen_slugs:
            add("error", v.rel(c["path"]), "duplicate subdomain slug within parent",
                "rename one subdomain")
        seen_slugs[key] = c
        if (c["path"] / "source").exists():
            add("error", v.rel(c["path"]), "subdomain has a source/ tree",
                "sources live in the parent domain only")
        if (c["wiki"] / "log.md").exists():
            add("error", v.rel(c["path"]), "subdomain has its own log.md",
                "child activity goes in the parent log")
        if (c["path"] / "subdomains").exists():
            add("error", v.rel(c["path"]), "nested subdomain (one level only)",
                "flatten to a sibling subdomain or themed subfolder")
        for req in ["SUBDOMAIN.md", "wiki/index.md"] + [f"wiki/{x}" for x in CATEGORIES]:
            if not (c["path"] / req).exists():
                add("error", v.rel(c["path"]), f"subdomain missing {req}",
                    "scaffold it per AGENTS.md layout")


def check_manifest(v):
    mpath = v.root / ".scripts/source-manifest.json"
    try:
        manifest = json.loads(mpath.read_text()) if mpath.exists() else {}
    except json.JSONDecodeError as e:
        add("error", ".scripts/source-manifest.json", f"invalid JSON: {e}",
            "restore from git; never hand-edit the manifest")
        return
    recorded = set(manifest)
    for f in v.sources:
        rel = v.rel(f)
        if rel not in recorded:
            add("error", rel, "source file not recorded in manifest",
                "record it via log.py --record-source during publish")
            continue
        digest = hashlib.sha256(f.read_bytes()).hexdigest()
        if manifest[rel].get("sha256") != digest:
            add("error", rel, "source hash mismatch — file changed since archiving",
                "sources are immutable; a correction is a new source file")
    for rel, entry in manifest.items():
        if not (v.root / rel).exists():
            sev = "warning" if entry.get("superseded_by") else "error"
            add(sev, rel, "manifest entry has no file on disk",
                "restore the source file; never delete sources")
    raw = v.root / "raw"
    if raw.is_dir():
        for f in sorted(raw.rglob("*")):
            if f.is_file() and f.name != ".gitkeep":
                age = (datetime.date.today() -
                       datetime.date.fromtimestamp(f.stat().st_mtime)).days
                add("warning", v.rel(f), f"unprocessed file in raw/ ({age} day(s) old)",
                    "classify and ingest it; the inbox ends empty")


def check_basenames(v):
    # Scan the whole vault, not just wiki categories and sources: a stray
    # empty page created by clicking an unresolved link lands at the vault
    # root (or in raw/) and hijacks the name just as surely as a wiki page.
    # Structural pages (index/log/overview/SUBDOMAIN) repeat by design and
    # are path-qualified; .schema templates and .obsidian config are not
    # vault pages.
    seen = {}
    for f in sorted(v.root.rglob("*.md")):
        rel = f.relative_to(v.root)
        if rel.parts[0] in (".obsidian", ".schema"):
            continue
        if f.stat().st_size == 0:
            add("error", v.rel(f), "empty Markdown file",
                "likely an accidental create-page click; delete it, "
                "do not commit it")
        if f.stem in STRUCTURAL:
            continue
        if f.stem in seen:
            add("error", v.rel(f),
                f"basename '{f.stem}' collides with {v.rel(seen[f.stem])}",
                "rename or delete one so bare wikilinks resolve uniquely; "
                "an empty duplicate is safe to delete")
        else:
            seen[f.stem] = f


def check_pages(v):
    inbound = {}
    page_fm = {}
    for p in v.pages:
        f, c, kind = p["file"], p["container"], p["kind"]
        text = f.read_text(encoding="utf-8", errors="replace")
        fm, body = parse_frontmatter(text)
        page_fm[f] = fm
        # H1
        h1 = re.search(r"^# (.+)$", body, flags=re.M)
        if not h1:
            add("error", v.rel(f), "no H1 title", "add a human-readable H1")
        elif h1.group(1).strip() == f.stem and "-" in f.stem:
            add("error", v.rel(f), "H1 is a slug, not a title",
                "use a human-readable title")
        # quote markup
        if body.count("<q>") != body.count("</q>") or '<q>"' in body or '"</q>' in body:
            add("error", v.rel(f), "malformed <q> quote markup",
                "use <q>*…*</q> with no doubled quotation marks")
        # frontmatter
        if kind in CATEGORIES or kind == "overview":
            expected = CATEGORIES.get(kind, "overview")
            if fm is None:
                add("error", v.rel(f), "missing frontmatter",
                    "add tags/created/updated/sources/status")
            else:
                tags = fm.get("tags")
                if tags != [expected]:
                    add("error", v.rel(f), f"tags {tags!r} != [{expected}] for this folder",
                        "exactly one page-type tag matching the folder")
                for field in ("created", "updated"):
                    if not valid_date(fm.get(field)):
                        add("error", v.rel(f), f"{field} missing or not ISO date",
                            "use YYYY-MM-DD")
                if valid_date(fm.get("created")) and valid_date(fm.get("updated")) \
                        and fm["updated"] < fm["created"]:
                    add("error", v.rel(f), "updated before created", "fix the dates")
                if fm.get("status") not in STATUSES:
                    add("error", v.rel(f), f"status {fm.get('status')!r} invalid",
                        "one of active|stub|superseded")
                if kind in ("summaries", "answers") and valid_date(fm.get("created")) \
                        and not f.name.startswith(fm["created"] + "-"):
                    add("error", v.rel(f), "filename date != created (ingest) date",
                        "rename file or fix created")
                sources = fm.get("sources")
                if not isinstance(sources, list):
                    add("error", v.rel(f), "sources missing or not a list",
                        'sources: ["[[true-source-file]]"]')
                else:
                    if kind != "overview" and not sources:
                        add("error", v.rel(f), "sources is empty",
                            "cite at least one true source")
                    for entry in sources:
                        m = LINK_RE.search(entry)
                        if not m:
                            add("error", v.rel(f), f"sources entry not a wikilink: {entry!r}",
                                'use "[[true-source-file]]"')
                            continue
                        target, amb = v.resolve(m.group(1), c)
                        if target is None:
                            add("error", v.rel(f),
                                f"sources citation '{m.group(1)}' "
                                f"{'ambiguous' if amb else 'does not resolve'}",
                                "cite a true source file by unique basename or path")
                        elif not v.is_source(target):
                            add("error", v.rel(f),
                                f"sources citation '{m.group(1)}' is not a true source",
                                "cite source/ or journal/ files, never wiki pages")
                        elif not v.source_owner_ok(target, c["parent"]):
                            add("error", v.rel(f),
                                f"sources citation '{m.group(1)}' belongs to another domain",
                                "link that domain's wiki page instead")
                if fm.get("status") == "stub" and valid_date(fm.get("updated")):
                    age = (datetime.date.today() -
                           datetime.date.fromisoformat(fm["updated"])).days
                    if age > 90:
                        add("suggestion", v.rel(f), f"stub page untouched for {age} days",
                            "develop it or supersede it")
        # prose links
        for em in re.finditer(r"\[\[\s*(?:\|[^\]]*)?\]\]", strip_code(body)):
            add("error", v.rel(f), f"empty-target wikilink {em.group(0)!r}",
                "give the link a real target or remove it")
        for m in LINK_RE.finditer(strip_code(body)):
            target_name, alias = m.group(1), m.group(2)
            target, amb = v.resolve(target_name, c)
            if target is None:
                add("error", v.rel(f),
                    f"wikilink [[{target_name}]] {'ambiguous' if amb else 'broken'}",
                    "fix the target or path-qualify it")
                continue
            if target != f:
                inbound[target] = inbound.get(target, 0) + 1
            tcontainer = v.container_of(target)
            if v.is_source(target) and not v.source_owner_ok(target, c["parent"]):
                add("error", v.rel(f),
                    f"link to another domain's source [[{target_name}]]",
                    "link that domain's wiki page; the claim stays with its source")
            if tcontainer is not None and target.parent.name == "summaries" \
                    and kind != "index":
                add("error", v.rel(f),
                    f"link to summary page [[{target_name}]] outside an index",
                    "summaries are archives, never cited; cite the true source")
            if target == f:
                add("error", v.rel(f), f"self-link [[{target_name}]]",
                    "a page never links to itself; use plain text")
            if target.stem in STRUCTURAL and "/" not in target_name:
                add("error", v.rel(f),
                    f"bare structural link [[{target_name}]] is ambiguous in Obsidian",
                    "path-qualify it with an alias, e.g. [[domains/skills/wiki/overview|Overview]]")
            if target.stem in STRUCTURAL and "/" in target_name and not alias:
                add("error", v.rel(f),
                    f"structural link [[{target_name}]] lacks an alias",
                    "path-qualified structural links carry a natural alias")
            if alias and alias.strip() == target_name.rsplit("/", 1)[-1]:
                add("error", v.rel(f),
                    f"link [[{target_name}|{alias}]] alias is just the slug",
                    "use a human-readable alias, not the hyphenated slug")
            if not alias and (
                    v.is_source(target)
                    or (tcontainer is not None
                        and target.parent.name in CATEGORIES)):
                add("error", v.rel(f),
                    f"link [[{target_name}]] lacks a human-readable alias",
                    "use [[slug|Natural alias]] in prose, citations included; "
                    "bare slugs never show in page content")
            if tcontainer is not None and target.suffix == ".md":
                _, tbody = parse_frontmatter(
                    target.read_text(encoding="utf-8", errors="replace"))
                if not re.sub(r"^#.*$", "", tbody, flags=re.M).strip():
                    add("error", v.rel(f),
                        f"link [[{target_name}]] leads to an empty page",
                        "give the target real content or remove the link")
    # orphans
    for p in v.pages:
        if p["kind"] in CATEGORIES or p["kind"] == "overview":
            if inbound.get(p["file"], 0) == 0:
                add("error", v.rel(p["file"]), "orphan page: no inbound links",
                    "catalogue it in its container index")
    return page_fm


def check_indexes(v, page_fm):
    for c in v.containers:
        index = c["wiki"] / "index.md"
        if not index.exists():
            continue
        text = index.read_text(encoding="utf-8", errors="replace")
        section, entries = "", []
        for line in text.splitlines():
            hm = re.match(r"^#{2,3} (.+)$", line)
            if hm:
                section = hm.group(1).strip()
            for m in LINK_RE.finditer(line):
                target, amb = v.resolve(m.group(1), c)
                date_m = re.search(r"\(updated (\d{4}-\d{2}-\d{2})\)", line)
                status_m = re.search(r"\((active|merged|retired),", line)
                entries.append({"name": m.group(1), "target": target,
                                "section": section, "line": line,
                                "date": date_m.group(1) if date_m else None,
                                "status": status_m.group(1) if status_m else None})
        own = [p["file"] for p in v.pages if p["container"] is c
               and (p["kind"] in CATEGORIES or p["kind"] == "overview")]
        linked = {e["target"] for e in entries if e["target"]}
        for f in own:
            if f not in linked:
                add("error", v.rel(index), f"page {v.rel(f)} missing from index",
                    "add a one-line entry with summary and updated date")
        child_indexes = {}
        if not c["slug"]:
            for sub in v.containers:
                if sub["slug"] and sub["parent"] == c["parent"]:
                    child_indexes[sub["wiki"] / "index.md"] = sub
        for e in entries:
            if e["target"] is None:
                continue  # broken link already reported
            if e["target"] in child_indexes:
                sub = child_indexes[e["target"]]
                fm, _ = parse_frontmatter(
                    (sub["path"] / "SUBDOMAIN.md").read_text(errors="replace")) \
                    if (sub["path"] / "SUBDOMAIN.md").exists() else (None, "")
                status = (fm or {}).get("status")
                want_section = "Subdomains" if status == "active" else "Retired or merged"
                if e["section"] != want_section:
                    add("error", v.rel(index),
                        f"subdomain {sub['slug']} listed under '{e['section']}', "
                        f"status is {status}",
                        f"move it to ## {want_section}")
                if e["status"] != status:
                    add("error", v.rel(index),
                        f"subdomain {sub['slug']} index status {e['status']!r} "
                        f"!= SUBDOMAIN.md {status!r}", "make them agree")
                if fm and e["date"] and e["date"] != fm.get("updated"):
                    add("error", v.rel(index),
                        f"subdomain {sub['slug']} index date != SUBDOMAIN.md updated",
                        "update the index line")
                continue
            if e["target"] not in own:
                add("error", v.rel(index),
                    f"index entry [[{e['name']}]] is not a page of this container",
                    "parent indexes never list child pages and vice versa")
                continue
            fm = page_fm.get(e["target"]) or {}
            if e["date"] and fm.get("updated") and e["date"] != fm["updated"]:
                add("error", v.rel(index),
                    f"index date for {e['target'].stem} != page updated {fm['updated']}",
                    "update the index line in the same operation")
        for child_index, sub in child_indexes.items():
            if child_index not in linked:
                add("error", v.rel(index),
                    f"subdomain {sub['slug']} not listed in parent index",
                    "add it under ## Subdomains with status and date")


def check_subdomains(v):
    for c in v.containers:
        if not c["slug"]:
            continue
        f = c["path"] / "SUBDOMAIN.md"
        if not f.exists():
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        fm, body = parse_frontmatter(text)
        if fm is None:
            add("error", v.rel(f), "missing frontmatter", "add subdomain metadata")
            continue
        if fm.get("subdomain") != c["slug"]:
            add("error", v.rel(f), "subdomain field != folder slug", "make them agree")
        if fm.get("parent") != c["parent"]:
            add("error", v.rel(f), "parent field != parent folder", "make them agree")
        for field in ("title", "description"):
            if not fm.get(field):
                add("error", v.rel(f), f"{field} missing", "fill in the metadata")
        if fm.get("status") not in ("active", "merged", "retired"):
            add("error", v.rel(f), f"status {fm.get('status')!r} invalid",
                "one of active|merged|retired")
        for field in ("created", "updated"):
            if not valid_date(fm.get(field)):
                add("error", v.rel(f), f"{field} missing or not ISO date",
                    "use YYYY-MM-DD")
        if fm.get("status") == "merged":
            target = fm.get("merged_into")
            ok = bool(target) and (
                (v.root / target).exists() or
                any(s["slug"] == target and s["parent"] == c["parent"]
                    for s in v.containers))
            if not ok:
                add("error", v.rel(f), "merged_into missing or unresolvable",
                    "name the successor subdomain")
        for section in ("Purpose", "Scope", "Boundaries"):
            if not re.search(rf"^## {section}\s*$", body, flags=re.M):
                add("error", v.rel(f), f"missing ## {section} section",
                    "SUBDOMAIN.md carries Purpose/Scope/Boundaries")
        if not re.search(r"^# .+$", body, flags=re.M):
            add("error", v.rel(f), "no H1 title", "add the subdomain title")
        # boundary links in SUBDOMAIN.md must resolve
        for m in LINK_RE.finditer(strip_code(body)):
            target, amb = v.resolve(m.group(1), c)
            if target is None:
                add("error", v.rel(f),
                    f"wikilink [[{m.group(1)}]] {'ambiguous' if amb else 'broken'}",
                    "fix the target or path-qualify it")


def check_root_links(v):
    """Links outside wiki containers (README, journal) must also resolve.
    Schema documents (.schema/, AGENTS.md) are exempt: placeholder examples."""
    files = []
    if (v.root / "README.md").exists():
        files.append(v.root / "README.md")
    journal = v.root / "journal"
    if journal.is_dir():
        files += sorted(journal.rglob("*.md"))
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        for m in LINK_RE.finditer(strip_code(text)):
            target, amb = v.resolve(m.group(1))
            if target is None:
                add("error", v.rel(f),
                    f"wikilink [[{m.group(1)}]] {'ambiguous' if amb else 'broken'}",
                    "fix the target or path-qualify it")


def check_logs(v):
    for c in v.containers:
        if c["slug"]:
            continue
        f = c["wiki"] / "log.md"
        if not f.exists():
            continue
        dates = []
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("## "):
                m = LOG_RE.match(line)
                if not m or not valid_date(m.group(1)):
                    add("error", v.rel(f), f"malformed log entry heading: {line!r}",
                        "## [YYYY-MM-DD] ingest|query|lint|note | Title")
                else:
                    dates.append(m.group(1))
        if dates != sorted(dates):
            add("error", v.rel(f), "log entries out of date order",
                "append-only, newest at the bottom; never reorder")


def check_suggestions(v):
    for c in v.containers:
        for cat in CATEGORIES:
            d = c["wiki"] / cat
            if d.is_dir():
                n = len([p for p in v.pages if p["container"] is c
                         and p["kind"] == cat])
                if n >= 5 and not any(x.is_dir() for x in d.iterdir()):
                    add("suggestion", v.rel(d),
                        f"{n} pages in one category with no themed subfolders",
                        "propose subfolder clustering at the next batch")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--domain", help="lint one parent domain (+ subdomains)")
    ap.add_argument("--json", action="store_true", help="machine-readable report")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                    help="vault root (default: parent of .scripts/)")
    args = ap.parse_args()
    v = Vault(Path(args.root).resolve())
    if args.domain and args.domain not in [p.name for p in v.parents]:
        print(f"unknown domain: {args.domain}", file=sys.stderr)
        return 2
    check_shape(v)
    check_manifest(v)
    check_basenames(v)
    page_fm = check_pages(v)
    check_indexes(v, page_fm)
    check_subdomains(v)
    check_root_links(v)
    check_logs(v)
    check_suggestions(v)
    out = findings
    if args.domain:
        prefix = f"domains/{args.domain}/"
        out = [f for f in findings if f["path"].startswith(prefix)]
    errors = [f for f in out if f["severity"] == "error"]
    warnings = [f for f in out if f["severity"] == "warning"]
    suggestions = [f for f in out if f["severity"] == "suggestion"]
    if args.json:
        print(json.dumps({"ok": not errors, "errors": errors,
                          "warnings": warnings, "suggestions": suggestions},
                         indent=2))
    else:
        for label, group in (("ERROR", errors), ("WARNING", warnings),
                             ("SUGGESTION", suggestions)):
            current = None
            for f in sorted(group, key=lambda x: x["path"]):
                container = "/".join(f["path"].split("/")[:2])
                if container != current:
                    print(f"\n[{container}]")
                    current = container
                print(f"{label} {f['path']}: {f['message']} — {f['fix']}")
        print(f"\nlint: {len(errors)} error(s), {len(warnings)} warning(s), "
              f"{len(suggestions)} suggestion(s)"
              + (" — clean" if not errors else ""))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
