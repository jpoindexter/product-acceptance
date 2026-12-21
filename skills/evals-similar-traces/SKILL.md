---
name: evals-similar-traces
description: "Find related failures when keyword search misses paraphrases."
---

# Find related failures when keyword search misses paraphrases

1. Start from a verified failure and a short behavioral description. Search by example and description, preserving result IDs and ranks.
2. Inspect top hits and topic-matched negatives. If subject matter dominates, compare features specific to the behavior after validating their extraction.
3. Return deduplicated confirmed cases, rejected neighbors and a refined query. Search yield measures discovery efficiency, never population prevalence.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 11, PDF pages 185–186, 201–202.
