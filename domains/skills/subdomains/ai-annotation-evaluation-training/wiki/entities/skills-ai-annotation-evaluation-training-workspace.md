---
tags: [entity]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# AI evaluation capability workspace

<span class="entity">AI evaluation capability workspace</span> is where Mimi keeps rubric drafts, disagreement logs and the borderline-case library used to train new reviewers. Nothing reaches a client until it has survived this bench ([[automation-audit-field-notes|Automation audit field notes]]).

## How it is used

Scoring support replies for BloomBox, two reviewers disagreed on a third of cases until she split 'helpful' into 'answered the question', 'named the next step' and 'matched brand tone'. Agreement jumped, and the rubric — not the reviewers — had been the problem. ([[automation-audit-field-notes|Automation audit field notes]])

## Ground rules

- Experiments are dated and named after the client problem, not the tool.
- A failed test is filed with its result, not deleted; the failure is the tuition receipt.
- Anything promoted from the workspace into production gets an owner and an alert route first.

## Failure mode

An early rubric rewarded long, confident answers, so the model learned to pad. Length is now scored separately from correctness, and padding actively loses marks. ([[automation-audit-field-notes|Automation audit field notes]])
