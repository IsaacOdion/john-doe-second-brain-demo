---
tags: [concept]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[brightpath-coaching-lead-leakage-brief]]"]
status: active
---

# Make builds operating pattern

The **Make builds operating pattern** is Mimi's reusable method for production scenarios running for clients. It exists so a new client problem starts from tested judgement instead of a blank page ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]]).

## Why it matters

Production Make scenarios are where Mimi's promises meet reality. Each build record names the trigger, the error route, the human who gets paged, and the monthly operation budget — because a scenario nobody monitors is a liability with a schedule. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Worked example

ProposalPilot turns Northgate's discovery calls into draft proposals within forty minutes, down from three hours of partner time. The scenario's proudest feature is boring: when transcription fails, it parks, alerts and waits instead of guessing. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Decision rules

| Situation | Mimi's response |
|---|---|
| Scenario goes live | Error route and alert owner named first |
| Operations spike | Check for loops before raising the budget |
| Client demo scheduled | Run the failure drill the day before |

## Failure mode

A client's onboarding scenario emailed the same welcome pack four times after a retry storm. Idempotency keys are now standard, and the incident write-up lives with the build. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Review questions

- What evidence would make this pattern wrong for the next client?
- Which rule here was bought by a failure, and is the failure still possible?
- Can Adaeze run this without Mimi in the room?
