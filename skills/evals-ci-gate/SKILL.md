---
name: evals-ci-gate
description: "Design a regression decision for nondeterministic AI builds. Use for Continuous integration."
---

# Design a regression decision for nondeterministic AI builds

1. Freeze the baseline, candidate and evaluation versions. Separate critical invariants from noisy behavioral metrics and set the trial budget in advance.
2. Compare on matched cases across repeats. Count per-case failures, new regressions, recoveries and grader errors. Investigate unstable checks before treating them as blockers.
3. Return a proposed block, review or proceed rule with affected IDs and rerun conditions. A green suite only covers known behaviors.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 9, PDF pages 164–169.
