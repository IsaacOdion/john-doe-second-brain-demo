---
tags: [concept]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# Automation capability operating pattern

The **Automation capability operating pattern** is Mimi's reusable method for workflow design across tools, queues and owners. It exists so a new client problem starts from tested judgement instead of a blank page ([[automation-audit-field-notes|Automation audit field notes]]).

## Why it matters

Automation, for Mimi, is operations design that happens to use software. She maps the queue before touching a tool: who owns each state, where exceptions wait, and what a human sees when something stalls at 2 a.m. ([[automation-audit-field-notes|Automation audit field notes]])

## Worked example

A coaching client's lead process had five inboxes and no owner. Before building anything she ran twenty historical leads through a paper version of the new flow; two states turned out to be the same state wearing different names, and the design lost a step before it gained a tool. ([[automation-audit-field-notes|Automation audit field notes]])

## Decision rules

| Situation | Mimi's response |
|---|---|
| No named owner | Do not automate; assign ownership first |
| Exception has nowhere to wait | Build the exception lane before the happy path |
| Tool chosen before mapping | Stop and map twenty real cases |

## Failure mode

She once automated a follow-up sequence so thoroughly that a grieving client received three cheerful nudges. The sequence now checks a human-set pause flag before every send. ([[automation-audit-field-notes|Automation audit field notes]])

## Review questions

- What evidence would make this pattern wrong for the next client?
- Which rule here was bought by a failure, and is the failure still possible?
- Can Adaeze run this without Mimi in the room?
