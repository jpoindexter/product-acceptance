---
name: evals-annotation-round
description: "Run an independent annotation round for AI evaluation."
---

# Run an independent annotation round for AI evaluation

1. Freeze the example IDs, evidence, rubric version and reviewer assignments. Include ordinary examples and disputed boundaries.
2. Collect labels and brief evidence independently before showing prior grades or model opinions. Preserve abstentions and missing rows.
3. Return an immutable first-round table, per-criterion disagreements and a plan for fresh examples after revision. Keep adjudication separate from raw agreement.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 71–74, 86–89.
