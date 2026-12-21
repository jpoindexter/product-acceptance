---
name: evals-tool-results
description: "Distinguish tool execution failures from incorrect handling of results."
---

# Distinguish tool execution failures from incorrect handling of results

1. Use a fixed valid call and controlled success, empty, partial and error responses. Define expected state and permitted recovery for each.
2. Compare the execution record and independent state with how the assistant interprets the response. Check fabricated success, ignored errors and unsafe retries.
3. Return an execution verdict and an interpretation verdict with evidence for each. Treat a missing receipt as unresolved.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 151–154.
