---
name: evals-open-code
description: "Read AI traces for the first observable failure without a predefined taxonomy. Use for Open coding."
---

# Read AI traces for the first observable failure without a predefined taxonomy

1. Read each complete interaction in order from the user's perspective. Identify the earliest deviation that can be supported with a span or observed effect.
2. Write a short free-form observation with trace ID and evidence. Separate downstream symptoms from independent issues and keep uncertain cases distinct from successes.
3. Return the notes and clean controls. Defer root-cause claims and category names until several traces can be compared.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 3, PDF pages 60–62.
