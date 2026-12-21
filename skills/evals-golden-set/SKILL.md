---
name: evals-golden-set
description: "Build a compact AI regression suite from behaviors worth preserving."
---

# Build a compact AI regression suite from behaviors worth preserving

1. Choose core journeys, past incidents and difficult boundaries. Capture input, expected behavior, valid variations, evidence and the reason each case matters.
2. Fix dependencies and validate the oracle on a known failure plus nearby success. Keep targeted regression cases apart from the sample used for prevalence estimates.
3. Return a versioned suite with case owners, review triggers and expected failure signals. Retire obsolete expectations explicitly.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 9, PDF pages 164–169.
