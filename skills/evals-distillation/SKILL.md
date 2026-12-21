---
name: evals-distillation
description: "Assess distillation for a repetitive high-volume task."
---

# Assess distillation for a repetitive high-volume task

1. Specify the target behavior, trusted teacher, expected request volume and cost ceiling. Separate source families before generating or selecting examples.
2. Review teacher labels against human controls, remove unreliable examples and design a student comparison on unseen slices including rare exceptions.
3. Return the break-even volume, quality floor and data requirements. Count labeling, training and maintenance costs and check for inherited teacher errors.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 212–214, 222–223.
