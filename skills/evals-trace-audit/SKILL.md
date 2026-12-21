---
name: evals-trace-audit
description: "Find gaps in agent observability before attributing failures."
---

# Find gaps in agent observability before attributing failures

1. Reconstruct one successful and one failed request using request IDs, ordered events, permitted tool arguments, results, errors and final state.
2. Identify absent transitions, truncated evidence, missing timing and correlation gaps. Check that retries and parallel calls are distinguishable without retaining private payloads.
3. Return a minimal event contract and a list of claims that cannot be graded until gaps close. A missing event cannot establish that an action never happened.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 153–157, 171–172, 193–194.
