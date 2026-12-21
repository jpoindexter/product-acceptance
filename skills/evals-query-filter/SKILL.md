---
name: evals-query-filter
description: "Reject synthetic retrieval questions that leak their source. Hide the source from a reviewer and flag copied wording, references to absent context and unsupported assumptions."
---

# Reject synthetic retrieval questions that leak their source

1. Hide the source from a reviewer and flag copied wording, references to absent context and unsupported assumptions.
2. Independently validate the answer against the source before keeping the query.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

A question asks about the second paragraph without supplying a document. Rewrite it as a standalone need and verify the evidence still answers it.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 131–135.
