---
name: evals-search-baseline
description: "Decide whether semantic or hybrid retrieval beats keyword search. Use for BM25, embeddings and hybrid retrieval."
---

# Decide whether semantic or hybrid retrieval beats keyword search

1. Prepare exact terms, rare identifiers and paraphrases with verified relevant passages. Freeze corpus, labels, cutoff and budget.
2. Compare keyword retrieval to embeddings and a combined ranking. Inspect misses by query type and preserve the score or evidence behind each rank. For reciprocal rank fusion, sum 1/(constant + rank) over lists containing each passage, fixing the constant across runs.
3. Return coverage, ordering, latency and cost deltas by slice. Adopt added complexity only for verified gains on relevant requests.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 2, PDF pages 33–35, 43–44, 129–131.
