---
name: evals-self-consistency
description: "Check whether repeated sampling and voting improve AI decisions. Use for Self-consistency."
---

# Check whether repeated sampling and voting improve AI decisions

1. Choose a task with comparable answers, define equivalence and ties, and fix the number of trials and cost ceiling.
2. Compare one attempt with majority or plurality decisions on matched fresh cases. Inspect unanimous errors and near ties against independent labels.
3. Return accuracy change, additional cost and latency, tie policy and failure slices. Agreement across correlated samples is insufficient evidence of truth.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 207–208.
