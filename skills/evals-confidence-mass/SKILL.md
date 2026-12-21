---
name: evals-confidence-mass
description: "Audit how much probability mass a normalized label hides. For a single-token closed set with complete log probabilities, exponentiate each returned class score and sum the raw probabilities."
---

# Audit how much probability mass a normalized label hides

1. For a single-token closed set with complete log probabilities, exponentiate each returned class score and sum the raw probabilities.
2. Compare the largest raw probability to its share conditional on valid labels. Report excluded mass.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

With valid probabilities 0.09 and 0.01 the leading conditional share is 90 percent but 90 percent of total mass is elsewhere. Withhold an automatic action until validated on representative cases.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 215–219.
