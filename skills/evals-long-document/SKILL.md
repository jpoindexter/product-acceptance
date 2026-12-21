---
name: evals-long-document
description: "Evaluate a long-document pipeline for missed or misplaced evidence."
---

# Evaluate a long-document pipeline for missed or misplaced evidence

1. Place known evidence near the beginning, middle, end and across boundaries. Mark the spans required for each expected output. Separate fixed-size fact lookup from tasks where the required output grows with the document.
2. Vary chunk size at fixed task complexity. Verify local outputs against relevant snippets and compare the merged result for loss, duplication and conflicts.
3. Return per-position and per-stage misses, the largest tested reliable chunk and unresolved cross-section dependencies. A local judge cannot certify global completeness.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 158–159.
