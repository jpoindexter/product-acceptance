---
name: evals-pass-at-k
description: "Measure observed Pass@k for ordered candidate sets. Fix the number of attempts and acceptance rule."
---

# Measure observed Pass@k for ordered candidate sets

1. Fix the number of attempts and acceptance rule.
2. Group by original request and score any success in the first k. Compare with first-attempt success and actual selection. Disclose incomplete groups.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

Two requests yield fail-pass and fail-fail. Pass@2 is one half while first-choice success is zero. Do not infer the product selected the successful answer.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 112–113.
