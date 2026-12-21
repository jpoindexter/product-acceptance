---
name: evals-coherence
description: "Detect forgotten constraints and stale commitments within a conversation."
---

# Detect forgotten constraints and stale commitments within a conversation

1. Build a turn ledger of active goals, accepted facts, changes, unresolved questions and completed actions. Mark when each constraint takes effect or expires.
2. Check each response against the ledger available at that moment. Look for repeated questions, early assumptions surviving correction and claims that completed work is pending.
3. Return the first contradiction or omission and a corrected continuation test. Do not penalize earlier turns for facts revealed later.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 117–121, 124–125.
