---
name: evals-rubric
description: "Write a binary human rubric for one AI failure mode."
---

# Write a binary human rubric for one AI failure mode

1. Define one observable condition, the evidence a reviewer sees and when the question applies. Split combined judgments that could disagree independently.
2. Give pass and fail anchors with a minimally different borderline pair. Specify missing evidence, ambiguity and escalation separately.
3. Return a versioned decision rule and a fresh calibration batch. If reviewers need private context, add the evidence or narrow the claim.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 71–73, 83–86.
