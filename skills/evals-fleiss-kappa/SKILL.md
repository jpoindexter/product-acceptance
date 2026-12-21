---
name: evals-fleiss-kappa
description: "Calculate Fleiss’ kappa for equal-size review panels. Count labels per item for a fixed number of ratings."
---

# Calculate Fleiss’ kappa for equal-size review panels

1. Count labels per item for a fixed number of ratings.
2. Divide the number of ordered agreeing pairs by all distinct ordered pairs per item. Average and adjust for chance using pooled category shares.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

Use the [local agreement calculator](../../references/calculators.md#agreement) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

For AAA and ABB the item agreements are 1 and one third. Pooled chance is five ninths, giving kappa 0.25. Reject unequal panel sizes.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 79–80.
