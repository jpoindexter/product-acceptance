---
name: evals-confusion-audit
description: "Audit a judge’s error direction and denominators. Use human labels as rows and judge outputs as columns."
---

# Audit a judge’s error direction and denominators

1. Use human labels as rows and judge outputs as columns.
2. Reconcile all four cells and non-responses. Calculate sensitivity on human positives and specificity on human negatives. Flag absent classes.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

Of 90 good and ten bad answers an always-pass judge scores 90 percent accuracy and zero specificity. Reject it as a failure detector.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 103–106.
