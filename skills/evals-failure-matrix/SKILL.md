---
name: evals-failure-matrix
description: "Measure recurring failure modes across a trace collection."
---

# Measure recurring failure modes across a trace collection

1. Use a reviewed codebook to assign each applicable mode independently to each trace. Keep absent, inapplicable and unreviewed cells distinct.
2. Audit disputed and multi-label rows against the source. Count unique affected traces over reviewed eligible traces per mode. Flag overlap and high-impact rare failures.
3. Return the trace-by-mode matrix, denominators, severity and prioritized cases for evaluation. Never add overlapping rates as if mutually exclusive.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 3, PDF pages 64–68.
