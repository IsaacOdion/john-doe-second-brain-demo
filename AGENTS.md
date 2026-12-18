# AGENTS.md — Mimi Coker second brain

Mimi Coker is an AI automation agency owner. This vault shows
how an LLM can maintain an interlinked Markdown wiki between a person and their
raw sources, so knowledge compounds instead of being rediscovered per query.
Mimi curates, asks and approves; the LLM summarises, cross-references, files
and keeps the books.

## Three layers

1. **True sources** — immutable originals in each domain's `source/` folder and
   the root `journal/`. These are the only valid citation targets.
2. **Wiki** — summaries, entities, concepts, answers, overviews, indexes and
   logs. Every substantive claim cites a true source. Summaries are archives,
   never evidence.
3. **Schema** — this contract and `.schema/`. Changes are proposed, not made
   unilaterally.

## Domains

| Domain | Owns |
|---|---|
| Personal | Identity, principles, reflections and life lessons. |
| Skills | Capability and craft: what Mimi can do well. |
| Projects | Built artefacts and portfolio evidence. |
| Outreach | Client acquisition, scripts, follow-up and campaign lessons. |
| Tools | Operating instruments: setup, how-tos and troubleshooting. |
| Psychology | How people think, decide, trust, resist and respond. |

Classify by dominant purpose, not topic. Every source has one canonical home;
cross-domain wikilinks carry the connections. New material lands in `raw/`,
is routed to one parent domain, and the inbox ends empty.

## Publishing rules

- Human-readable aliases in prose; path-qualify structural pages.
- One evidence marker per paragraph, list or callout.
- First person only for Mimi’s own writing; neutral synthesis for other authors.
- Tables of contents use Obsidian heading links.
- Run `python3 .scripts/lint.py` before sharing or syncing.
