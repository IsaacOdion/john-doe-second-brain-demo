---
tags: [answer]
created: 2026-12-17
updated: 2026-12-18
sources: ["[[obsidian-vault-operating-notes]]","[[git-sync-troubleshooting-log]]","[[make-scenario-handover-checklist]]"]
status: active
---

# How does John keep the vault trustworthy?

He separates immutable sources from wiki synthesis, cites evidence, runs lint before sync and treats broken links as defects.

The answer rests on the domain sources rather than on a summary, so a reader can follow the evidence back to the originals ([[obsidian-vault-operating-notes|Obsidian vault operating notes]]).

## Contents

- [[#Why it matters|Why it matters]]
- [[#Worked example|Worked example]]
- [[#Decision rules|Decision rules]]
- [[#Failure mode|Failure mode]]
- [[#Review questions|Review questions]]

## Why it matters

In John operating the instruments work, **How does John keep the vault trustworthy?** is not an abstract preference. It changes what a person sees when work arrives, who feels responsible for the next step, and how quickly an exception becomes visible. The relevant people are John, studio partner Maya Chen and the client staff who inherit each automation after handover, and the setting is Obsidian for knowledge, Git for sync, Airtable for operational queues and Make for multi-step routing ([[obsidian-vault-operating-notes|Obsidian vault operating notes]]).

The page exists because the same lesson kept appearing under different names. A clinic queue, a retail alert and a legal inbox look unrelated until the hidden pattern is named: work waits where ownership, state or evidence is unclear. Naming the pattern lets John reuse judgement without pretending every client is identical.

## Worked example

John starts with ten cases and follows each one from arrival to closure. For every case he records the arrival channel, first owner, waiting time, duplicate entry, decision point and final state. Only then does he ask whether automation would help.

In the worked example behind this page, the measures were lint before every sync, one runbook per automation, weekly backup checks and a monthly restore test. The important detail is not the number itself; it is that the team could inspect the queue without asking John to interpret it. A system that needs its builder in the room has not finished becoming a system ([[obsidian-vault-operating-notes|Obsidian vault operating notes]]).

## Decision rules

| Situation | John response | Reason |
|---|---|---|
| Work arrives through several channels | Give it one record and one current owner | Duplicate records create duplicate truths |
| A case cannot proceed | Move it to a visible exception lane | Silent waiting looks like progress |
| A new field is proposed | Remove or automate an old burden | Adoption has an attention cost |
| A dashboard is requested | Show blocked work before ranking people | Visibility should build trust, not fear |
| Evidence conflicts | Preserve both claims and cite both sources | A tidy falsehood is worse than a visible disagreement |

## Failure mode

A sync conflict once came from Obsidian rewriting graph state while a teammate changed the same file; treating settings like notes nearly caused the wrong version to win. That failure is retained here because a second brain should compound judgement, including the judgement bought by embarrassment. The warning sign is a beautiful interface that cannot answer three plain questions: what is stuck, who owns it, and what happens next?

> [!warning] Conflict
> Efficiency and trust can pull in opposite directions. John resolves the tension by showing blocked work and decisions, not by scoring individuals.

## Review questions

- What new case would prove this page wrong?
- Which exception is becoming normal?
- What burden did the latest change create, and who carries it?
- Can a new team member follow the evidence back to the source without help?
- What should be removed before anything else is added?

John next step is to document restore steps, test a clean clone and keep workspace state out of the shared vault. Until then, this answer remains a working synthesis, open to correction by better cases ([[obsidian-vault-operating-notes|Obsidian vault operating notes]]).
