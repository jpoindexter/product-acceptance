---
name: evals-judge-drift
description: "Detect whether a quality shift comes from the judge or application."
---

# Detect whether a quality shift comes from the judge or application

1. Pin the judge model, prompt, rubric and parser. Preserve a human-labeled anchor set and a fresh sample of current traffic.
2. Score old and new judges against the same examples. Compare class errors on anchors and inspect new disagreements by slice with human review.
3. Return a drift diagnosis and recalibration trigger. Avoid comparing scores across judge versions without a common bridge set.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 9, PDF pages 174–176.
