---
name: evals-improvement-loop
description: "Plan a measurable AI quality improvement cycle."
---

# Plan a measurable AI quality improvement cycle

1. Pick a user-visible failure and name the decision a measurement will change. Freeze a baseline version, case population and failure definition.
2. Review traces, quantify the failure with a checked evaluator, then vary one intervention. Compare the same cases and inspect regressions on adjacent behaviors.
3. Return the baseline, candidate, uncertainty, costs and next review trigger. Feed novel failures back into discovery even when the average improves.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 1, PDF pages 18–20, 26–28, 221–223.
