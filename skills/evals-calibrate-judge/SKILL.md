---
name: evals-calibrate-judge
description: "Improve a judge using false passes and false rejections."
---

# Improve a judge using false passes and false rejections

1. On development cases cross-tabulate predictions against independent human labels. Separate actual passes wrongly rejected from actual failures accepted.
2. Inspect evidence for each error type. Change one criterion, example or context field and repeat on the same development cases. Track both class rates, abstentions and cost.
3. Return the iteration log and a stopping decision based on error consequences. Check the selected version once on untouched labels. Revisit label quality if progress stalls.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 100–103, 113–115.
