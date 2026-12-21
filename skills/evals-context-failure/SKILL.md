---
name: evals-context-failure
description: "Distinguish anchoring, context truncation and instruction drift. Use for Multi-turn diagnosis."
---

# Distinguish anchoring, context truncation and instruction drift

1. Locate a missed constraint and inspect what the model actually received. Check whether a previous assumption contradicts the latest request or the constraint left the context.
2. Compare a standalone request containing all needed facts, the original history, and a version with the missing fact restored or conflicting assumption removed. Keep other variables fixed.
3. Return the pattern of outcomes, remaining explanations and a targeted change to context handling or instruction placement. Do not assign a multi-turn cause if the standalone control also fails.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 119–123, 126–127.
