---
name: evals-feedback-to-prompt
description: "Convert reviewer notes into a controlled prompt experiment. Use for Prompt refinement."
---

# Convert reviewer notes into a controlled prompt experiment

1. Link each note to the source evidence, observed defect and desired behavior. Group repeated concerns and set aside contradictory preferences for review.
2. Propose the smallest instruction change per group. Compare before and after on the annotated examples, an unaffected control and distinct unseen cases.
3. Return the proposed diff, case-level changes and open conflicts. Keep reviewed examples in development once they shaped the edit.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 10, PDF pages 182–183, 192–196.
