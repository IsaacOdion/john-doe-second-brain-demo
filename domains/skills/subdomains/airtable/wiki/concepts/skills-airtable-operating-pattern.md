---
tags: [concept]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# Airtable capability operating pattern

The **Airtable capability operating pattern** is Mimi's reusable method for base design, interfaces and formula craft. It exists so a new client problem starts from tested judgement instead of a blank page ([[automation-audit-field-notes|Automation audit field notes]]).

## Why it matters

Airtable is Mimi's default operating record because clients can actually read it. Her craft is schema restraint: few tables, honest field names, interfaces that show the next action instead of every column ever created. ([[automation-audit-field-notes|Automation audit field notes]])

## Worked example

Rebuilding BrightPath's CRM, she deleted eleven fields the team had faithfully filled for a year and never once read. Adoption rose immediately — the form finally matched the job, and the two fields that mattered, owner and next action, became impossible to miss. ([[automation-audit-field-notes|Automation audit field notes]])

## Decision rules

| Situation | Mimi's response |
|---|---|
| Field nobody reads | Delete it or automate its filling |
| Interface shows everything | Rebuild around the next action |
| Formula nobody can explain | Replace with a lookup a human can audit |

## Failure mode

An early base had a rollup that counted every project as completed, flattering the dashboard for a quarter. She now reconciles headline numbers against raw records monthly. ([[automation-audit-field-notes|Automation audit field notes]])

## Review questions

- What evidence would make this pattern wrong for the next client?
- Which rule here was bought by a failure, and is the failure still possible?
- Can Adaeze run this without Mimi in the room?
