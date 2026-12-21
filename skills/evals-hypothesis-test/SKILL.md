---
name: evals-hypothesis-test
description: "Test a suspected cause from AI trace analysis."
---

# Test a suspected cause from AI trace analysis

1. Write the proposed mechanism, affected slice and a prediction that would be wrong under a plausible alternative. Freeze the criterion before testing.
2. Use independent traces and a matched control. Change one suspected cause in an authorized replay, holding versions and other inputs fixed.
3. Return before and after counts, counterexamples and a conclusion limited to the design. Keep a causal explanation provisional when only observational evidence exists.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 11, PDF pages 200–204.
