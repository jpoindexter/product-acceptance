---
name: evals-precision-at-k
description: "Compute Precision@k under short rankings and duplicates. Freeze the cutoff and a duplicate policy."
---

# Compute Precision@k under short rankings and duplicates

1. Freeze the cutoff and a duplicate policy.
2. Count distinct relevant hits inside the original k positions and divide by k. Mark unjudged hits explicitly and report how many lists were short.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

Use the [local ranking calculator](../../references/calculators.md#ranking) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

With k of three and just two returned relevant IDs, fixed-slot precision is two thirds. Returning the same relevant ID twice cannot earn two hits.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 135–136.
