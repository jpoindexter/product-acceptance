---
name: evals-candidate-set
description: "Evaluate several AI suggestions for the same input. Use for Pass@k and Success@k."
---

# Evaluate several AI suggestions for the same input

1. Fix k, candidate order, duplicate handling and what qualifies as correct. Decide whether the user selects one result or needs a useful set.
2. For each input record any success in k, valid fraction of k and distinct relevant items recovered over known relevant items. Keep missing references visible.
3. Aggregate by input and slice. Return cases where a single good candidate hides many unusable options or repeated items inflate apparent coverage.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 112–113.
