---
name: evals-grounding
description: "Separate answer faithfulness from relevance in a RAG system. Use for Retrieval-augmented generation."
---

# Separate answer faithfulness from relevance in a RAG system

1. Read the actual context, query and answer. Split the answer into claims and link each to supporting or conflicting evidence.
2. Grade unsupported statements, contradictions and omissions independently of whether the answer addresses the request. Include an on-topic invention and an accurate tangent.
3. Return two verdicts with evidence spans, unresolved claims and the first missing source. Distinguish lack of support from a proven falsehood.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 142–144.
