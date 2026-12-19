---
tags: [entity]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# Make capability workspace

<span class="entity">Make capability workspace</span> is where Mimi keeps scenario blueprints, error-route checklists and operation-usage reviews for each client. Nothing reaches a client until it has survived this bench ([[automation-audit-field-notes|Automation audit field notes]]).

## How it is used

The Northgate proposal scenario watches a call transcript, drafts a proposal and files it for partner review. When the transcription service timed out during a live demo, the error route parked the job, alerted Adaeze, and the partner never saw a half-built document. ([[automation-audit-field-notes|Automation audit field notes]])

## Ground rules

- Experiments are dated and named after the client problem, not the tool.
- A failed test is filed with its result, not deleted; the failure is the tuition receipt.
- Anything promoted from the workspace into production gets an owner and an alert route first.

## Failure mode

A scenario once looped on its own output and burned a month of operations in a weekend. Every scenario since carries a run cap and a kill switch the client can reach. ([[automation-audit-field-notes|Automation audit field notes]])
