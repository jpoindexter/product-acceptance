---
name: evals-nominal-alpha
description: "Compute nominal Krippendorff’s alpha with incomplete panels. Exclude items with fewer than two ratings and report their count."
---

# Compute nominal Krippendorff’s alpha with incomplete panels

1. Exclude items with fewer than two ratings and report their count.
2. For each remaining item divide ordered mismatches by its rating count minus one. Sum and divide by all retained ratings. Compare with pooled disagreement without replacement.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

Use the [local agreement calculator](../../references/calculators.md#agreement) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

For AA, AB and one unpaired B, drop the singleton. Observed and expected disagreement both equal 0.5 so alpha is zero. Explain missingness separately.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 80–81.
