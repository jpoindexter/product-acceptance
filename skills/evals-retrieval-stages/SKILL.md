---
name: evals-retrieval-stages
description: "Separate candidate retrieval failures from reranking and context loss."
---

# Separate candidate retrieval failures from reranking and context loss

1. Record a query, versioned corpus, relevant evidence IDs, candidate list, reranked list and actual model context after truncation.
2. Locate the earliest loss of required evidence. Inspect candidate recall, ranking and the token cutoff separately. Compare against a hand-selected adequate context. For iterative search inspect query revisions, evidence gained per call and the stopping decision.
3. Return a per-query evidence trail and the stage worth changing. Do not penalize generation alone for information it never received.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 128–131, 135–139, 145.
