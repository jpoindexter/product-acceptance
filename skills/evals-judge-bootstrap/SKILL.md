---
name: evals-judge-bootstrap
description: "Estimate uncertainty in a judge-corrected pass rate. Use for Bootstrap confidence interval."
---

# Estimate uncertainty in a judge-corrected pass rate

1. Fix the observed batch share. Record the resampling unit, seed and draw count. Sample human/prediction pairs together with replacement, grouping dependent observations by session.
2. Recompute sensitivity, specificity and the bounded adjusted rate per draw. Count missing-class and unstable draws separately. Withhold an unreliable interval if exclusions distort the sample.
3. Report the 2.5th and 97.5th percentiles and valid draw count. This interval conditions on the observed batch. Resample independent batch units too for population inference. Flag decisions crossed by the interval.

See the [worked cases](../../references/evals-examples.md) for a hand-checkable example.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 105–111.
