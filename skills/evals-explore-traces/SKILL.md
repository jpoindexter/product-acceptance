---
name: evals-explore-traces
description: "Use trace distributions to discover overlooked failure patterns."
---

# Use trace distributions to discover overlooked failure patterns

1. Validate units, versions, duplicate keys and missing feedback. Plot distributions for length, calls, latency and outcomes at a consistent unit.
2. Cross-tabulate a candidate slice against a comparable control with sample sizes. Read both successful and failing traces including exceptions to the apparent trend.
3. Return a ranked set of testable hypotheses, confounders and evidence IDs. Correlation or voluntary feedback alone cannot establish cause.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 11, PDF pages 198–201.
