---
name: evals-correct-rate
description: "Estimate application success after accounting for judge errors. Use for Rogan–Gladen correction with TPR and TNR."
---

# Estimate application success after accounting for judge errors

1. Use a held-out human comparison for the same judge, criterion and population. Compute sensitivity s among true passes and specificity t among true failures. Report support for both.
2. For a new batch with observed judge pass share q, calculate (q + t − 1)/(s + t − 1). Withhold for missing classes, nontransferable calibration or weak separation. The book uses a 0.05 denominator floor.
3. Return raw and adjusted shares, counts and assumptions. Show the unbounded value and flag clipping to [0,1]. Investigate incompatible rates before drawing conclusions. Pair with an uncertainty estimate.

See the [worked cases](../../references/evals-examples.md) for a hand-checkable example.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 103–111.
