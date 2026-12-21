---
name: evals-prompt-contract
description: "Turn a vague prompt into a testable behavior contract."
---

# Turn a vague prompt into a testable behavior contract

1. Separate stable task instructions, constraints, examples and output schema from variable user data. Identify one ambiguous omission from an observed failure.
2. Write the missing rule and choose a positive example plus a near miss. Keep changing data delimited and examples outside the held-out set.
3. Return a versioned template, expected behavior on both cases and an unseen variant that would expose overfitting. Compare against the old prompt on the same inputs.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 2, PDF pages 40–43, 205–207.
