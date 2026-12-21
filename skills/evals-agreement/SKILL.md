---
name: evals-agreement
description: "Measure reviewer agreement while accounting for chance and missing labels. Use for Cohen’s kappa and inter-annotator agreement."
---

# Measure reviewer agreement while accounting for chance and missing labels

1. Join ratings by case and criterion. Inspect class prevalence, missingness and the number of raters before choosing a statistic.
2. For two nominal raters report the shared-item count, observed agreement p and expected agreement e from marginal label proportions. Compute Cohen’s kappa as (p − e)/(1 − e) when e < 1. Treat a zero denominator as undefined.
3. Report the contingency table and conflicts. Consider weighted kappa for ordered labels, Fleiss’ kappa for fixed multiple ratings or Krippendorff’s alpha for incomplete panels. Avoid universal cutoffs.

See the [worked cases](../../references/evals-examples.md) for a hand-checkable example.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 74–81.
