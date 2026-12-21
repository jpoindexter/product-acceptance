---
name: evals-decompose
description: "Test whether splitting a model call improves reliability."
---

# Test whether splitting a model call improves reliability

1. Identify the first repeated failure inside a combined task. Define an observable intermediate result with a small validation rule.
2. Compare the combined call with a split path on matched examples. Substitute a correct intermediate result to isolate error propagation.
3. Return stage and end-to-end outcomes, additional calls, latency and maintenance cost. Keep the split only if it improves the intended decision.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 207–208.
