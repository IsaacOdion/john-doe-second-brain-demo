---
tags: [concept]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[brightpath-coaching-lead-leakage-brief]]"]
status: active
---

# Zapier builds operating pattern

The **Zapier builds operating pattern** is Mimi's reusable method for lightweight integrations and feedback loops. It exists so a new client problem starts from tested judgement instead of a blank page ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]]).

## Why it matters

Zapier is Mimi's tool for small, fast glue: form to CRM, payment to spreadsheet, feedback to the right human. She reaches for it when the workflow is simple and the client needs it this week, not this quarter. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Worked example

A feedback workflow routes happy customers to a review request and unhappy ones to a human within the hour, with a discount code only after a person has replied. Sentiment does the sorting; people do the apologising. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Decision rules

| Situation | Mimi's response |
|---|---|
| Workflow needs branching logic | Move it to Make or n8n |
| Zap fails silently | Add a failure alert to a human channel |
| Client outgrows task limits | Re-price the build before it breaks |

## Failure mode

A Zap once sent the discount code before the apology, teaching a customer that complaining pays faster than loyalty. Order of operations is now part of every design review. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Review questions

- What evidence would make this pattern wrong for the next client?
- Which rule here was bought by a failure, and is the failure still possible?
- Can Adaeze run this without Mimi in the room?
