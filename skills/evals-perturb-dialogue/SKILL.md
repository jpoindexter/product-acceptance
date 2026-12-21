---
name: evals-perturb-dialogue
description: "Test whether small conversational changes break a passing session."
---

# Test whether small conversational changes break a passing session

1. Start with verified successful conversations. Define natural edits such as a changed constraint, ambiguity or correction and the revised expected outcome.
2. Change one turn and regenerate the continuation. Keep an unedited control, fixed perturbation order and comparable retry budget.
3. Return paired outcomes, first breaking edit and edits to failure per trace. Report still-passing cases at the cap separately when summarizing brittleness.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 124–126.
