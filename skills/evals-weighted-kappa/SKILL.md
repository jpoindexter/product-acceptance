---
name: evals-weighted-kappa
description: "Compute quadratic weighted kappa on an ordered scale. Declare the complete ordered scale before scoring."
---

# Compute quadratic weighted kappa on an ordered scale

1. Declare the complete ordered scale before scoring.
2. Compute mean squared category distance for paired ratings and for independently sampled marginals. Subtract their ratio from one. Show raw distances and skipped pairs.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

Use the [local agreement calculator](../../references/calculators.md#agreement) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

On a three-level scale a two-step miss costs four times a one-step miss. Verify the direction by reversing the complete scale and requiring the same score.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 79–80.
