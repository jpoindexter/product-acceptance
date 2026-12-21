---
name: evals-map-pipeline
description: "Locate evaluation points in an LLM application."
---

# Locate evaluation points in an LLM application

1. Trace one request through messages, history, retrieval, model calls, tools and final effects. Mark conditional branches and where the model has discretion.
2. For each boundary record inputs, expected output, version and an independent observation. Contrast a simple path with an exception that can still produce a fluent reply.
3. Return a trace map and a proposed end-to-end check plus the smallest component probes needed to explain a failure.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 2, PDF pages 29–40, 146–149.
