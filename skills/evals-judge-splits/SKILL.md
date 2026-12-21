---
name: evals-judge-splits
description: "Partition scarce human labels for judge development and final testing."
---

# Partition scarce human labels for judge development and final testing

1. Group related sessions and near duplicates before splitting. Count actual passes and failures in each relevant cohort.
2. Reserve a small demonstration pool, a development set with both classes for iteration and an untouched final test. Keep IDs, versions and access history separate.
3. Return a split manifest with class support and contamination checks. Replace a test set that informed prompt edits and disclose missing strata.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 100–102.
