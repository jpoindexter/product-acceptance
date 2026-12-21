---
name: evals-ndcg
description: "Measure graded retrieval order with NDCG@k. Use linear relevance gains divided by log base two of rank plus one."
---

# Measure graded retrieval order with NDCG@k

1. Use linear relevance gains divided by log base two of rank plus one.
2. Sum through k and divide by the best possible discounted sum from all judgments. Report undefined zero ideals outside the mean.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

Use the [local ranking calculator](../../references/calculators.md#ranking) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

With gains one then three, compare against three then one. Swapping them should raise normalized gain to one while the hit count stays fixed.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 137–139.
