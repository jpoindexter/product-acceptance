---
name: evals-image-review
description: "Localize vision failures with region-level evidence."
---

# Localize vision failures with region-level evidence

1. Select representative images and record the precise regions, text, counts and spatial relations needed by the task.
2. Compare the original with the resolution and crop actually supplied. Check recognition, spatial judgment and inference independently using a nearby control.
3. Return a region-linked error table and an input-quality versus interpretation verdict. Do not infer fine detail from an unreadable crop.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 157–158.
