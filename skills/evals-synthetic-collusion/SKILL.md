---
name: evals-synthetic-collusion
description: "Detect shared errors between synthetic reviewers. Record shared model, prompt and training-example dependencies."
---

# Detect shared errors between synthetic reviewers

1. Record shared model, prompt and training-example dependencies.
2. Sample both unanimous and disputed cases for independent human review. Estimate common wrong decisions by stratum and flag thin samples.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

Two synthetic judges agree on every case but both miss an unsupported claim. Keep the shared miss visible alongside the high agreement.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 87–88.
