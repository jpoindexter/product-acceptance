---
name: evals-prefix-cache
description: "Evaluate reusable prompt prefixes for repeated inference."
---

# Evaluate reusable prompt prefixes for repeated inference

1. Separate invariant instructions and examples from per-request context. Compare serialized prefixes, including whitespace, tool schemas and variable fields.
2. Test a stable ordering against the baseline. Compare cold and warm runs with identical tasks. Check that user data remains isolated and policy precedence is unchanged.
3. Return measured cached tokens, latency and cost, or an explicitly unverified opportunity if usage data is missing. Never assume a provider discount.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 211–212.
