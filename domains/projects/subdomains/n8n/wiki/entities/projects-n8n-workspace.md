---
tags: [entity]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[brightpath-coaching-lead-leakage-brief]]"]
status: active
---

# n8n builds workspace

<span class="entity">n8n builds workspace</span> is where Mimi keeps deployment notes, patching rota and the client-by-client hosting rationale. Nothing reaches a client until it has survived this bench ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]]).

## How it is used

For a law-firm pilot, intake documents are classified on a small self-hosted n8n instance inside the firm's own infrastructure. The workflow is less glamorous than the Make version and the partners sleep better, which was the actual requirement. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])

## Ground rules

- Experiments are dated and named after the client problem, not the tool.
- A failed test is filed with its result, not deleted; the failure is the tuition receipt.
- Anything promoted from the workspace into production gets an owner and an alert route first.

## Failure mode

An early self-hosted instance ran unpatched for two months because ownership was assumed rather than assigned. Maintenance ownership is now a contract line, not a handshake. ([[brightpath-coaching-lead-leakage-brief|Brightpath coaching lead leakage brief]])
