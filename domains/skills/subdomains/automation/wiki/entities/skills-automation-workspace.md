---
tags: [entity]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# Automation capability workspace

<span class="entity">Automation capability workspace</span> is where Mimi keeps process maps, queue sketches and the twenty-case test sets she runs before any build. Nothing reaches a client until it has survived this bench ([[automation-audit-field-notes|Automation audit field notes]]).

## How it is used

A coaching client's lead process had five inboxes and no owner. Before building anything she ran twenty historical leads through a paper version of the new flow; two states turned out to be the same state wearing different names, and the design lost a step before it gained a tool. ([[automation-audit-field-notes|Automation audit field notes]])

## Ground rules

- Experiments are dated and named after the client problem, not the tool.
- A failed test is filed with its result, not deleted; the failure is the tuition receipt.
- Anything promoted from the workspace into production gets an owner and an alert route first.

## Failure mode

She once automated a follow-up sequence so thoroughly that a grieving client received three cheerful nudges. The sequence now checks a human-set pause flag before every send. ([[automation-audit-field-notes|Automation audit field notes]])
