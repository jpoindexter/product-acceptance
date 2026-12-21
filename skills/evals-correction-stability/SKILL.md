---
name: evals-correction-stability
description: "Check whether a judge-corrected pass estimate is identifiable. Compute the denominator sensitivity plus specificity minus one."
---

# Check whether a judge-corrected pass estimate is identifiable

1. Compute the denominator sensitivity plus specificity minus one.
2. Compare raw pass share with the interval implied by the two class-conditional pass rates. Report the unbounded estimate and model assumptions before any clipping.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

Sensitivity 0.8 and specificity 0.7 with raw 0.9 imply 1.2. Flag incompatibility or sampling noise. Never present 100 percent as established success.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 103–111.
