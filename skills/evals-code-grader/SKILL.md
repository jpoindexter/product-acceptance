---
name: evals-code-grader
description: "Implement deterministic checks for AI outputs with equivalent valid forms."
---

# Implement deterministic checks for AI outputs with equivalent valid forms

1. Translate one observable obligation into a typed predicate. Choose whether order, case, units or extra fields affect meaning.
2. Parse the output safely as data and normalize only irrelevant variation. Test a valid alternative, a superficially valid wrong value and an unreadable response. Distinguish invalid product output from a broken grader.
3. Return the rule, fixtures, expected verdicts and unresolved semantic checks. Avoid evaluating generated commands or queries against live systems.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 93–96, 115–116.
