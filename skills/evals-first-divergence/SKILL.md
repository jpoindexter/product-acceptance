---
name: evals-first-divergence
description: "Pinpoint the initiating failure in a multi-turn trace. Label what the system knew at each turn."
---

# Pinpoint the initiating failure in a multi-turn trace

1. Label what the system knew at each turn.
2. Find the first unjustified action, replace only that response in a controlled replay and compare later outcomes with the same prior history.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

A wrong city enters at turn two and contaminates three later searches. Count the initiating error once and retain each affected turn as a consequence.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 119–123.
