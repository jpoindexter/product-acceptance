---
name: evals-turn-replay
description: "Isolate a conversational failure by replaying the prefix."
---

# Isolate a conversational failure by replaying the prefix

1. Locate the earliest suspect reply. Freeze all prior messages, tool fixtures, memory, model and settings without including the failed continuation.
2. Repeat that next turn under the same conditions with effects stubbed. Compare against a nearby successful prefix and then change one suspected influence.
3. Return failure counts per prefix, run variance and the earliest reproducible divergence. Flag missing runtime state that makes the replay approximate.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 121–123, 126–127.
