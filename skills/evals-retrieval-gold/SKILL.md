---
name: evals-retrieval-gold
description: "Build verified query, answer and source labels for a RAG benchmark."
---

# Build verified query, answer and source labels for a RAG benchmark

1. Sample source sections across formats and topics. Choose a verifiable fact, write a natural query and link a minimal supporting span and answer.
2. Check specificity, answerability and realism independently. Search for other valid sources and remove ambiguous or duplicate cases. Keep real user queries in a separate slice.
3. Return versioned query IDs, acceptable answers, relevant passage IDs and rejection reasons. Preserve source offsets across chunking experiments.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 131–135, 143–144.
