---
name: evals-length-slices
description: "Find where conversation length degrades task completion."
---

# Find where conversation length degrades task completion

1. Define a turn consistently and choose length bands before inspecting results. Separate abandoned, capped and completed sessions.
2. Compare session success and first-failure position across bands, controlling for intent and task difficulty. Include recovery turns and sparse counts.
3. Return a length profile and matched replay proposal. A long session can be the result of earlier failure, so avoid inferring causation from length alone.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 119–120, 123–127.
