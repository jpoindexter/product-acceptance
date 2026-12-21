---
name: evals-tool-arguments
description: "Check that tool arguments preserve user intent and valid references."
---

# Check that tool arguments preserve user intent and valid references

1. Map each required field to user evidence, previous tool output or an allowed default. Flag values requiring clarification.
2. Check schema, types and bounds first. Then validate units, entity identity, missing filters and cross-field meaning using local fixtures. Include a well-typed wrong ID.
3. Return a field-level discrepancy table and the first invalid transformation. Separate invalid requests from errors in execution.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 149–152.
