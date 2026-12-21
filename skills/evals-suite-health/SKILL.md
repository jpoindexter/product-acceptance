---
name: evals-suite-health
description: "Audit an AI regression set for stale cases and example leakage."
---

# Audit an AI regression set for stale cases and example leakage

1. Map each case to a current behavior and dependency. Compare it against application examples, example retrieval pools, judge demonstrations and tuning data by source family.
2. Identify dead paths, changed references, duplicate coverage and exposed cases. Preserve history and separate obsolete behavior from a real regression.
3. Return keep, repair, retire or replace decisions and a fresh independent comparison set. Never silently rewrite expected outcomes to fit the candidate.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 9, PDF pages 167–170, 205–206.
