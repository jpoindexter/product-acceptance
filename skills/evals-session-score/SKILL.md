---
name: evals-session-score
description: "Grade a multi-turn conversation against the final user goal. Use for Multi-turn evaluation."
---

# Grade a multi-turn conversation against the final user goal

1. Reconstruct the initial task, later corrections and commitments. Define terminal evidence, acceptable exits and unresolved sessions.
2. Grade the whole conversation first. For unsuccessful or costly recoveries, trace the first turn where behavior diverged. Separate eventual completion from friction.
3. Return one verdict per session, evidence and turn-level causes. Calculate rates per session so a long conversation does not outweigh shorter ones.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 117–120, 123–127.
