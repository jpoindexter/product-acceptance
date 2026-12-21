---
name: evals-transition-heatmap
description: "Identify failure hotspots between agent steps."
---

# Identify failure hotspots between agent steps

1. Choose a stable state vocabulary and label each trace at its first supported failure. Record the last successful state or a start marker, plus the failed state.
2. Count one cell per failed trace from previous to failed state. Compare column totals and, where available, failures per eligible traversal. Isolate unknown predecessors.
3. Return the matrix, hotspot trace IDs and a passing comparison from the same transition. Compare versions using consistent state definitions and exposure.

See the [worked cases](../../references/evals-examples.md) for a hand-checkable example.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 153–157.
