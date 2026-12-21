---
name: evals-cascade-threshold
description: "Choose a confidence threshold for escalating to a stronger model. Use for Model cascade calibration."
---

# Choose a confidence threshold for escalating to a stronger model

1. Use paired proxy and reference results on calibration data. Define agreement, minimum support and required quality. Verify the reference against human cases.
2. Group identical confidence scores. Sweep cutoffs from high to low, computing accepted coverage, agreement among accepted cases and total cost including fallback. Choose greatest feasible coverage or defer all.
3. Return the cutoff and a separate untouched test result by slice. Label agreement as a proxy for correctness. Do not extrapolate when confidence has no predictive value.

See the [worked cases](../../references/evals-examples.md) for a hand-checkable example.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 213–220.
