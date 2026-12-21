---
name: evals-judge-stability
description: "Measure verdict flips when a judge grades the same trace repeatedly."
---

# Measure verdict flips when a judge grades the same trace repeatedly

1. Select clear passes, clear failures and borderline cases with independent labels. Freeze prompt, model and evidence and set a repeat count.
2. Compare repeated grades on identical cases, recording invalid replies, label switches and changes in supporting evidence separately. Check whether variation concentrates on a rubric boundary.
3. Return per-case vote counts and flip prevalence, plus a revision or human fallback for unstable cases. A consistent wrong answer remains wrong.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 113–115.
