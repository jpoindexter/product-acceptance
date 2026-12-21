---
name: evals-targeted-relabel
description: "Measure a particular fix when initial notes record only the first failure."
---

# Measure a particular fix when initial notes record only the first failure

1. Choose one failure mode and define which traces give it an opportunity to occur. Mark the eligible cohort before reviewing outcomes.
2. Revisit every eligible trace for that mode, including those previously tagged with a different first failure. Repeat on matched candidate traces using the same rule.
3. Return old and new rates, paired changes and blocked observations. Never interpret a missing exploratory note as absence of the defect.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 3, PDF pages 52–55, 65–68.
