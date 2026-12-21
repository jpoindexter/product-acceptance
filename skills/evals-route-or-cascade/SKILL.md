---
name: evals-route-or-cascade
description: "Compare up-front model routing with fallback after a cheap attempt."
---

# Compare up-front model routing with fallback after a cheap attempt

1. Define request features available before inference and confidence signals available afterward. Record matched outputs, cost and latency for each candidate.
2. Simulate direct assignment, cheap-first escalation and an all-strong baseline on the same held-out inputs. Charge both calls when escalating and count wrong routes by severity.
3. Return quality, tail latency, cost and fallback coverage by slice. Prefer the simpler policy when gains do not survive unseen data.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 213–215, 219–222.
