---
name: evals-right-size
description: "Evaluate cheaper models for individual pipeline stages."
---

# Evaluate cheaper models for individual pipeline stages

1. Rank stages by volume, cost and error consequence. Select a bounded high-volume stage and a stronger baseline.
2. Compare smaller alternatives on representative and difficult cases with all later stages held constant. Include retries, escalations and downstream corrections.
3. Return cost per verified success, latency and quality by slice. Preserve the stronger path wherever the candidate misses the required bar.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 210–211, 221–222.
