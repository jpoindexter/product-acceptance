---
name: evals-model-upgrade
description: "Recheck prompt complexity when changing model versions."
---

# Recheck prompt complexity when changing model versions

1. Freeze representative cases and save the old model and prompt as baseline. Run the new model with the unchanged instructions first when authorized.
2. Remove one legacy workaround at a time on development cases. Preserve policy and tool constraints. Compare quality, format, cost and latency against both baselines.
3. Return a model-by-prompt comparison, necessary instructions and rollback version. Recheck regressions on held-out cases.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 9, PDF pages 169–171.
