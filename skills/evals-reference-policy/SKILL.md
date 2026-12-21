---
name: evals-reference-policy
description: "Decide which parts of an AI result need trusted reference answers."
---

# Decide which parts of an AI result need trusted reference answers

1. Break the outcome into facts with unique targets, acceptable variants and actions with observable end states. Identify who can maintain a trusted answer for each.
2. Challenge literal reference matching with valid alternatives and check reference-free rules against convincing false positives. Use source state for facts wherever available.
3. Return a per-field grading contract, reference provenance and refresh trigger. Route unsupported or contested answers to review.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 2, PDF pages 47–50, 93–95.
