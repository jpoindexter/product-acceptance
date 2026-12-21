---
name: evals-overlap-cost
description: "Measure redundant context from overlapping retrieval chunks. Map returned chunks to source revision and character spans."
---

# Measure redundant context from overlapping retrieval chunks

1. Map returned chunks to source revision and character spans.
2. Compare summed length with the union of covered spans per document. Hold retrieval budget constant while varying overlap and track answer evidence.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

Two 100-character chunks overlap by 40. Only 160 unique characters are present. Check whether a displaced third passage was required to answer.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 139–142.
