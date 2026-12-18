---
tags: [entity]
created: 2026-12-10
updated: 2026-12-18
sources: ["[[obsidian-vault-operating-notes]]"]
status: active
---

# Obsidian operating setup

<span class="entity">Obsidian operating setup</span> is part of Mimi’s operating Airtable, Make, n8n, AI and the vault system. Mimi Markdown vault setup: immutable sources, wiki synthesis, graph by page type and lint before sync.

It connects most directly to [[lint-before-sync|Lint before sync]], because the artefact only matters when the underlying idea is clear ([[obsidian-vault-operating-notes|Obsidian vault operating notes]]).

## Contents

- [[#Why it matters|Why it matters]]
- [[#Worked example|Worked example]]
- [[#Decision rules|Decision rules]]
- [[#Failure mode|Failure mode]]
- [[#Review questions|Review questions]]

## Why it matters

In Mimi’s operating Airtable, Make, n8n, AI and the vault work, **Obsidian operating setup** is not an abstract preference. It changes what a person sees when work arrives, who feels responsible for the next step, and how quickly an exception becomes visible. The relevant people are Mimi, operations manager Adaeze Nwosu, builder Ibrahim Bello and the client staff who inherit each automation after handover, and the setting is Obsidian for knowledge, Git for sync, Airtable for operating records, Make for client-facing scenarios and n8n for API-heavy workflows ([[obsidian-vault-operating-notes|Obsidian vault operating notes]]).

The page exists because the same lesson kept appearing under different names. A cold lead, a stalled proposal and a support inbox look unrelated until the hidden pattern is named: work waits where ownership, state or evidence is unclear. Naming the pattern lets Mimi reuse judgement without pretending every client is identical.

## Worked example

Mimi starts with twenty cases and follows each one from arrival to closure. For every case she records the arrival channel, first owner, waiting time, duplicate entry, decision point and final state. Only then does she ask whether automation would help.

In the worked example behind this page, the measures were lint before every sync, one runbook per automation, weekly failed-run review and a monthly restore test. The important detail is not the number itself; it is that the team could inspect the queue without asking Mimi to interpret it. A system that needs its builder in the room has not finished becoming a system ([[obsidian-vault-operating-notes|Obsidian vault operating notes]]).

## Decision rules

| Situation | Mimi response | Reason |
|---|---|---|
| Work arrives through several channels | Give it one record and one current owner | Duplicate records create duplicate truths |
| A case cannot proceed | Move it to a visible exception lane | Silent waiting looks like progress |
| A new field is proposed | Remove or automate an old burden | Adoption has an attention cost |
| A dashboard is requested | Show blocked work before ranking people | Visibility should build trust, not fear |
| Evidence conflicts | Preserve both claims and cite both sources | A tidy falsehood is worse than a visible disagreement |

## Failure mode

A sync conflict once came from Obsidian rewriting graph state while a teammate changed the same file; treating settings like notes nearly caused the wrong version to win. That failure is retained here because a second brain should compound judgement, including the judgement bought by embarrassment. The warning sign is a beautiful interface that cannot answer three plain questions: what is stuck, who owns it, and what happens next?

> [!warning] Conflict
> Efficiency and trust can pull in opposite directions. Mimi resolves the tension by showing blocked work and decisions, not by scoring individuals.

## Review questions

- What new case would prove this page wrong?
- Which exception is becoming normal?
- What burden did the latest change create, and who carries it?
- Can a new team member follow the evidence back to the source without help?
- What should be removed before anything else is added?

Mimi’s next step is to document restore steps, test a clean clone and keep workspace state out of the shared vault. Until then, this entity remains a working synthesis, open to correction by better cases ([[obsidian-vault-operating-notes|Obsidian vault operating notes]]).
