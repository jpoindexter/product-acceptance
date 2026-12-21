---
name: evals-structural-chunks
description: "Compare section-aware chunking with fixed windows. Preserve document and span IDs in both indexes."
---

# Compare section-aware chunking with fixed windows

1. Preserve document and span IDs in both indexes.
2. Sample questions requiring adjacent paragraphs, unrelated neighboring sections and oversized sections. Compare evidence completeness at a fixed token allowance.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

A section retrieves the right heading but its answer falls beyond truncation. Score delivered evidence separately from retrieval rank and test a fallback split.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 139–142.
