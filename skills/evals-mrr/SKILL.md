---
name: evals-mrr
description: "Measure first useful retrieval with mean reciprocal rank. Find the first positive judgment per query and assign its reciprocal rank."
---

# Measure first useful retrieval with mean reciprocal rank

1. Find the first positive judgment per query and assign its reciprocal rank.
2. Use zero for a miss at the declared cutoff. Average across queries including misses and state the cutoff.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

Use the [local ranking calculator](../../references/calculators.md#ranking) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

First hits at ranks one and two plus a miss give MRR 0.5. A second hit on the first query must leave the result unchanged.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 136–137.
