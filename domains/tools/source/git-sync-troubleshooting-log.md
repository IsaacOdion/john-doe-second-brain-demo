# Git sync troubleshooting log

*Source note.*

When a pull is blocked, Mimi checks which tracked file changed locally, whether Obsidian rewrote it, and whether discarding it would lose writing. Settings files and notes receive different treatment.

## Context

This note sits inside Mimi’s operating Airtable, Make, n8n, AI and the vault work. The people involved are Mimi, operations manager Adaeze Nwosu, builder Ibrahim Bello and the client staff who inherit each automation after handover. The working setting is Obsidian for knowledge, Git for sync, Airtable for operating records, Make for client-facing scenarios and n8n for API-heavy workflows. Those details matter because the same technique behaves differently when the queue, deadline and social pressure change.

Mimi recorded the note after reviewing recent cases rather than after a brainstorm. She separated what people said they wanted from what the work showed: where cases waited, which decisions were made in chat, which fields nobody trusted, and which exceptions quietly became the normal path.

## What the cases showed

- The visible problem was rarely the whole problem. A missing field, late alert or unclear owner usually pointed to an earlier handoff that nobody had named.
- People protected themselves with private lists when the shared system could not answer a basic status question.
- The smallest useful change was usually a clearer state, a named owner or an exception lane, not a larger automation.
- Every improvement created a new burden somewhere else, so Mimi recorded who would feel that burden before calling the change finished.

The working measures were lint before every sync, one runbook per automation, weekly failed-run review and a monthly restore test. Mimi treats those numbers as case evidence, not as a promise that the same result transfers unchanged to another team.

## A failure worth keeping

A sync conflict once came from Obsidian rewriting graph state while a teammate changed the same file; treating settings like notes nearly caused the wrong version to win. The failure stayed in the source because deleting it would make the later wiki sound wiser than the process really was. It also gives the next project a concrete warning: inspect the queue people actually use, including the private workaround, before redesigning the official one.

> [!warning] Conflict
> The official process and the lived process disagreed. Mimi kept both versions visible until case evidence showed which one governed the work.

## Decision

Mimi decided to prefer visible queues, explicit owners and reversible changes. Automation comes after the state model is clear. If a step cannot explain what happens when information is missing, it is not ready to run unattended.

A participant put the lesson this way: <q>*The automation is not finished when it runs. It is finished when somebody else can recover it.*</q>

## Open questions

1. Which exception happens often enough to deserve its own state?
2. What old burden can be removed when a new field or alert is added?
3. Who notices failure first, and how quickly can that person stop the flow?
4. What evidence would prove that the change helped rather than merely looked tidy?

## Next review

Next, Mimi will document restore steps, test a clean clone and keep workspace state out of the shared vault. The review will compare new cases with this note, preserve disagreements and update the wiki only where the evidence changes the conclusion.


## Notes

- Owner: Mimi Coker
- Status: active
- Review rhythm: monthly
