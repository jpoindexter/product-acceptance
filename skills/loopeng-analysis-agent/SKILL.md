---
name: loopeng-analysis-agent
description: "Evaluate a read-only data analysis agent from question to chart."
---

# Evaluate a read-only data analysis agent from question to chart

1. Specify approved data, field meanings, filters, date range and expected aggregate on a local fixture. Record allowed query scope and cost limits.
2. Check schema selection and calculation against an independent hand count. Include a missing value, an empty result and a truncated result. Match chart labels and units to verified values.
3. Return question, calculation, source snapshot and visual cross-check. Avoid extrapolating from a limited row sample or treating an empty result as zero.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix G, PDF pages 35–36, 320–321.
