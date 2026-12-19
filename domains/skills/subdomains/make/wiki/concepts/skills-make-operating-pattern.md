---
tags: [concept]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# Make capability operating pattern

The **Make capability operating pattern** is Mimi's reusable method for scenario design, error handling and handovers. It exists so a new client problem starts from tested judgement instead of a blank page ([[automation-audit-field-notes|Automation audit field notes]]).

## Why it matters

Make is where Mimi builds the connective tissue between systems. Her scenarios are designed backwards from failure: error routes first, retries with backoff, and a dead-letter queue a human actually checks. ([[automation-audit-field-notes|Automation audit field notes]])

## Worked example

The Northgate proposal scenario watches a call transcript, drafts a proposal and files it for partner review. When the transcription service timed out during a live demo, the error route parked the job, alerted Adaeze, and the partner never saw a half-built document. ([[automation-audit-field-notes|Automation audit field notes]])

## Decision rules

| Situation | Mimi's response |
|---|---|
| Scenario has no error route | It does not ship |
| Retry could double-send | Add an idempotency check before retrying |
| Client cannot see failures | Mirror failures into Airtable, not just Make logs |

## Failure mode

A scenario once looped on its own output and burned a month of operations in a weekend. Every scenario since carries a run cap and a kill switch the client can reach. ([[automation-audit-field-notes|Automation audit field notes]])

## Review questions

- What evidence would make this pattern wrong for the next client?
- Which rule here was bought by a failure, and is the failure still possible?
- Can Adaeze run this without Mimi in the room?
