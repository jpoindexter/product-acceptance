---
name: evals-chunk-experiment
description: "Select a retrieval chunking strategy under a context budget."
---

# Select a retrieval chunking strategy under a context budget

1. Anchor relevance to original spans and hold queries, retrieval settings and context budget constant. Choose size, overlap and structure-aware variants.
2. Remap labels to each index. Check boundary-spanning answers, duplicate context, token use, retrieval coverage and downstream answer quality.
3. Return a comparison table and smallest sufficient configuration by document type. Confirm the choice on unused questions before adoption.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 139–142.
