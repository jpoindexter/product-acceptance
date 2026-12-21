---
name: evals-hard-negatives
description: "Build retrieval cases that distinguish near-identical passages."
---

# Build retrieval cases that distinguish near-identical passages

1. Pick a target fact and locate passages that share terminology but differ on a decisive entity, date or condition.
2. Write a natural question that overlaps the distractors while requiring the target fact. Verify which passages actually answer it and relabel accidental positives.
3. Return positive and negative IDs, decisive evidence and a matching easy control. Compare rank changes across both groups.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 133–135.
