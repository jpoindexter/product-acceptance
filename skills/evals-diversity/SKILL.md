---
name: evals-diversity
description: "Detect repetition among AI suggestions over a relevant time window."
---

# Detect repetition among AI suggestions over a relevant time window

1. Specify whether the concern is redundancy within one batch or repeated suggestions across sessions. Define eligible pairs before measuring.
2. Compare normalized content using exact duplicates and available semantic similarity. Inspect high-scoring pairs for paraphrases and legitimate repeated requirements.
3. Return pair count, similarity distribution and examples by window alongside correctness. Mark fewer than two comparable items as insufficient.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 112–113.
