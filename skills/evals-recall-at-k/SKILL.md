---
name: evals-recall-at-k
description: "Measure Recall@k against the full known relevant pool. Build the relevant ID set independently of the returned list."
---

# Measure Recall@k against the full known relevant pool

1. Build the relevant ID set independently of the returned list.
2. Intersect with unique IDs in the first k positions and divide by known relevant count. List missed IDs and note incomplete judgments.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

Use the [local ranking calculator](../../references/calculators.md#ranking) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

Two hits out of five relevant records give recall 0.4 even if both top positions are correct. Leave empty gold sets undefined.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 135–136.
