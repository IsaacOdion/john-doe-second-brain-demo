---
tags: [entity]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# AI capability workspace

<span class="entity">AI capability workspace</span> is where Mimi keeps a bench of test prompts, scored model outputs and red-team cases, refreshed whenever a provider ships a new model. Nothing reaches a client until it has survived this bench ([[automation-audit-field-notes|Automation audit field notes]]).

## How it is used

For Northgate Legal she scored three candidate models against forty anonymised intake emails. The cheapest model matched the flagship on classification but invented a filing deadline twice, so it was restricted to tagging while the stronger model drafts partner-reviewed summaries. ([[automation-audit-field-notes|Automation audit field notes]])

## Ground rules

- Experiments are dated and named after the client problem, not the tool.
- A failed test is filed with its result, not deleted; the failure is the tuition receipt.
- Anything promoted from the workspace into production gets an owner and an alert route first.

## Failure mode

Her first AI triage bot answered a BloomBox customer with a refund policy that did not exist. The fix was not a better prompt; it was removing the bot's authority to discuss money at all. ([[automation-audit-field-notes|Automation audit field notes]])
