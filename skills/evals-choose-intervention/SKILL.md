---
name: evals-choose-intervention
description: "Select an AI improvement based on evidence, effort and available labels."
---

# Select an AI improvement based on evidence, effort and available labels

1. Identify the dominant residual failure and minimum acceptable quality. Inventory labeled examples, judge reliability and operational cost.
2. Compare clarifying the prompt, changing data or workflow and model-level adaptation against the same cases. Rule out missing evidence before changing the model.
3. Return the smallest credible intervention, prerequisite data, stopping condition and fallback. Optimize cost only while protecting user outcomes.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 205–210, 222–223.
