---
name: evals-example-selection
description: "Compare fixed and dynamically retrieved prompt demonstrations."
---

# Compare fixed and dynamically retrieved prompt demonstrations

1. Build a library of reviewed examples targeting known failure types. Remove relatives of regression, development comparison and final evaluation cases from the library.
2. Compare no demonstrations, a small fixed set and query-specific retrieval at the same context budget. Examine misleading neighbors and retrieval cost.
3. Return quality by failure mode, reference IDs for selected examples and a no-match fallback. Recheck independence whenever the library changes.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 114–116, 205–207.
