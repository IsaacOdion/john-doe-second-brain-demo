---
tags: [concept]
created: 2026-12-10
updated: 2026-12-19
sources: ["[[automation-audit-field-notes]]"]
status: active
---

# AI evaluation capability operating pattern

The **AI evaluation capability operating pattern** is Mimi's reusable method for rubrics, annotation quality and reviewer training. It exists so a new client problem starts from tested judgement instead of a blank page ([[automation-audit-field-notes|Automation audit field notes]]).

## Why it matters

Mimi's evaluation work taught her that a rubric is a contract about what 'good' means. She writes rubrics a tired reviewer can apply at midnight: observable criteria, examples of borderline cases, and no credit for vibes. ([[automation-audit-field-notes|Automation audit field notes]])

## Worked example

Scoring support replies for BloomBox, two reviewers disagreed on a third of cases until she split 'helpful' into 'answered the question', 'named the next step' and 'matched brand tone'. Agreement jumped, and the rubric — not the reviewers — had been the problem. ([[automation-audit-field-notes|Automation audit field notes]])

## Decision rules

| Situation | Mimi's response |
|---|---|
| Reviewers disagree | Fix the rubric before blaming reviewers |
| Criterion is a vibe | Rewrite it as something observable |
| Borderline case recurs | Add it to the rubric as a worked example |

## Failure mode

An early rubric rewarded long, confident answers, so the model learned to pad. Length is now scored separately from correctness, and padding actively loses marks. ([[automation-audit-field-notes|Automation audit field notes]])

## Review questions

- What evidence would make this pattern wrong for the next client?
- Which rule here was bought by a failure, and is the failure still possible?
- Can Adaeze run this without Mimi in the room?
