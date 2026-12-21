---
name: evals-leaderboard
description: "Rank multiple AI configurations on shared product cases."
---

# Rank multiple AI configurations on shared product cases

1. Freeze the same inputs, evidence and criteria across configurations. Prespecify handling of ties, missing outputs and absolute failures.
2. Blind and vary presentation order. Rank alternatives within each input, assign average ranks to ties and compare paired coverage before aggregating.
3. Return per-slice ranks, support and reversals under alternative task mixes. Report absolute failures even for the highest-ranked configuration.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 2, PDF pages 48–49.
