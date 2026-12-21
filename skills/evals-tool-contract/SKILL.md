---
name: evals-tool-contract
description: "Repair tool definitions that cause ambiguous or impossible calls."
---

# Repair tool definitions that cause ambiguous or impossible calls

1. Collect traces of the same selection or argument error. Compare available capabilities, names, descriptions, required fields and implied defaults to the user request.
2. Clarify purpose, exclusions, accepted formats and prerequisites. Identify missing capabilities where no wording change can help.
3. Return a before-and-after specification and a mock comparison covering correct selection, a confusable neighbor and abstention when data is missing.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 2, PDF pages 35–38, 44–47, 149–152.
