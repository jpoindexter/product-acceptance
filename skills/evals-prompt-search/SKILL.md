---
name: evals-prompt-search
description: "Evaluate automated prompt optimization without contaminating the test."
---

# Evaluate automated prompt optimization without contaminating the test

1. Freeze a validated objective, budget, demonstration pool and development set. Protect a separate test split and nonnegotiable constraints.
2. Compare candidate instructions against a manual baseline on development cases. Review high scores for shortcuts and failures on less frequent behaviors.
3. Return search history, selected version and one untouched comparison with variance and cost. Disclose if the optimizer had access to evaluation answers.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 209–210, 222–223.
