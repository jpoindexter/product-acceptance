---
name: evals-oversight
description: "Match AI oversight to whether users can detect and repair mistakes."
---

# Match AI oversight to whether users can detect and repair mistakes

1. For each promised task identify who can specify the requirement, inspect the evidence and reverse an error. Include an inexperienced user and a costly exception.
2. Compare an obvious wrong result with a plausible wrong result the user cannot verify. Decide where clarification, independent checking or expert review is needed.
3. Return a risk-by-journey table with required evidence and an owner for unresolved decisions. Do not assume a user will catch a silent error.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 1, PDF pages 16–18, 24–25.
