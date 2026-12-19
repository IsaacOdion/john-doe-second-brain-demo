---
tags: [concept]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[brightpath-coaching-lead-leakage-brief]]"]
status: active
---

# n8n builds operating pattern

The **n8n builds operating pattern** is Mimi's reusable method for self-hosted workflows and data-sensitive clients. It exists so a new client problem starts from tested judgement instead of a blank page ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]]).

## Why it matters

n8n is Mimi's answer when a client wants automation without their data touring third-party clouds. Self-hosting trades convenience for control, and she is explicit with clients about who patches the server at midnight. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Worked example

For a law-firm pilot, intake documents are classified on a small self-hosted n8n instance inside the firm's own infrastructure. The workflow is less glamorous than the Make version and the partners sleep better, which was the actual requirement. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Decision rules

| Situation | Mimi's response |
|---|---|
| Client cites data sensitivity | Offer n8n with a maintenance retainer |
| Nobody owns patching | Do not self-host; use Make |
| Workflow needs exotic integrations | Check node availability before promising |

## Failure mode

An early self-hosted instance ran unpatched for two months because ownership was assumed rather than assigned. Maintenance ownership is now a contract line, not a handshake. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Review questions

- What evidence would make this pattern wrong for the next client?
- Which rule here was bought by a failure, and is the failure still possible?
- Can Adaeze run this without Mimi in the room?
