---
name: evals-guardrail
description: "Decide which AI checks should block a response in real time."
---

# Decide which AI checks should block a response in real time

1. Identify a concrete unacceptable outcome, cost of missed violations, acceptable false blocks and latency budget.
2. Compare a deterministic rule, bounded classifier and asynchronous review on known positives and valid near misses. Specify safe handling of detector timeouts. Specify whether to block, retry once without duplicate effects or use a simpler verified path.
3. Return the proposed synchronous decision, fallback and background audit with measured or pending tradeoffs. Offline monitoring cannot prevent an immediate effect.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 9, PDF pages 172–174.
