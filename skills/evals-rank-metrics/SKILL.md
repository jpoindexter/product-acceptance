---
name: evals-rank-metrics
description: "Measure retrieval coverage and ordering at a fixed cutoff. Use for Precision@k, Recall@k, MRR and NDCG@k."
---

# Measure retrieval coverage and ordering at a fixed cutoff

1. Fix k, relevance judgments, deduplication and treatment of absent labels. Preserve both pre-rerank and final rankings.
2. Compute relevant hits divided by k, unique hits over all known relevant items, and mean reciprocal rank across queries using 1/rank of the first hit and zero on a miss. For graded labels sum gains discounted by log2(rank + 1) and divide by ideal discounted gain at k.
3. Report averages by query with zero-ideal or unknown denominators marked separately. State the gain function and ideal pool. Inspect high-ranked partial matches hiding missing evidence.

See the [worked cases](../../references/evals-examples.md) for a hand-checkable example.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 135–139.
