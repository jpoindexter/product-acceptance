---
name: evals-outliers
description: "Investigate extreme tool use, latency or token consumption."
---

# Investigate extreme tool use, latency or token consumption

1. Define comparable cohorts by version and task. Check units, duplicates and censoring before computing a distribution.
2. Flag values outside the quartiles by 1.5 times the interquartile range or use a declared tail percentile. Read high and low extremes beside typical cases.
3. Return anomalous traces, plausible legitimate extremes and follow-up checks. Keep outliers in the original dataset and avoid declaring every extreme a failure.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 11, PDF pages 199–201.
