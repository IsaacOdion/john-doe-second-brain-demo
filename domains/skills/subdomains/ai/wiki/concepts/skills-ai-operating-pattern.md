---
tags: [concept]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# AI capability operating pattern

The **AI capability operating pattern** is Mimi's reusable method for prompt design, model selection and evaluation rubrics. It exists so a new client problem starts from tested judgement instead of a blank page ([[automation-audit-field-notes|Automation audit field notes]]).

## Why it matters

Mimi treats a model as a junior colleague with perfect memory and no judgement: brilliant at drafting, classification and summarising, dangerous when allowed to promise prices or refunds. Her AI craft is mostly boundary design — deciding what the model may decide alone, what it may only draft, and what it must never touch. ([[automation-audit-field-notes|Automation audit field notes]])

## Worked example

For Northgate Legal she scored three candidate models against forty anonymised intake emails. The cheapest model matched the flagship on classification but invented a filing deadline twice, so it was restricted to tagging while the stronger model drafts partner-reviewed summaries. ([[automation-audit-field-notes|Automation audit field notes]])

## Decision rules

| Situation | Mimi's response |
|---|---|
| Model invents a fact | Drop it to classification-only until re-scored |
| Output goes to a client | Human approves wording, price and promise |
| New model released | Re-run the forty-case rubric before switching |

## Failure mode

Her first AI triage bot answered a BloomBox customer with a refund policy that did not exist. The fix was not a better prompt; it was removing the bot's authority to discuss money at all. ([[automation-audit-field-notes|Automation audit field notes]])

## Review questions

- What evidence would make this pattern wrong for the next client?
- Which rule here was bought by a failure, and is the failure still possible?
- Can Adaeze run this without Mimi in the room?
