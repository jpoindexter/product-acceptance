---
name: evals-cohen-kappa
description: "Calculate two-rater nominal agreement with Cohen’s kappa. Join the same cases for two independent reviewers."
---

# Calculate two-rater nominal agreement with Cohen’s kappa

1. Join the same cases for two independent reviewers.
2. Tabulate their labels and multiply corresponding marginal proportions to find chance agreement. Divide observed minus chance by one minus chance.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

Use the [local agreement calculator](../../references/calculators.md#agreement) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

For AA, AA, AB and BB, observed agreement is 0.75 and expected is 0.5. Return kappa 0.5. Identical constant ratings make the denominator zero.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 74–79.
