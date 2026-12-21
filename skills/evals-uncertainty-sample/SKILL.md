---
name: evals-uncertainty-sample
description: "Select informative review cases without biasing prevalence. Rank cases by measured uncertainty or independent disagreement."
---

# Select informative review cases without biasing prevalence

1. Rank cases by measured uncertainty or independent disagreement.
2. Allocate a separate random sample and preserve selection reasons. Compare discoveries per review minute while estimating prevalence from the random stream.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

A queue of 20 borderline items contains ten errors. Report that queue yield separately from the population and retain confidently wrong random examples.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 10, PDF pages 183–185.
