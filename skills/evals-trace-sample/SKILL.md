---
name: evals-trace-sample
description: "Build a representative starting set of application traces. Use for LLM error analysis."
---

# Build a representative starting set of application traces

1. Define a unit from user request through final state. Record product version, time window, eligible population and available metadata without copying private payloads.
2. Sample ordinary traffic across relevant user and task slices. Keep targeted incidents and synthetic probes identifiable. Check duplicates and missing steps.
3. Return a trace manifest, source proportions, blind spots and replacement plan. Do not estimate live prevalence from an enriched failure set.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 3, PDF pages 52–57, 66–68.
