---
name: evals-cluster-control
description: "Validate a trace cluster against a matched background. Name a suspected failure and compare cluster cases with nonmembers matched by topic, length and version."
---

# Validate a trace cluster against a matched background

1. Name a suspected failure and compare cluster cases with nonmembers matched by topic, length and version.
2. Blind reviewers to membership and repeat on unseen traces.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

One cluster is mostly long conversations. If the apparent defect rate also occurs in equally long controls, withhold a cluster-specific conclusion.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 11, PDF pages 198–203.
