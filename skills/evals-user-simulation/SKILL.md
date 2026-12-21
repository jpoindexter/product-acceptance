---
name: evals-user-simulation
description: "Design realistic simulated conversations for missing coverage."
---

# Design realistic simulated conversations for missing coverage

1. Define a private user goal, known facts, patience, possible corrections and stopping conditions. Keep the evaluator answer key out of the dialogue.
2. Vary one persona or scenario dimension at a time. Cap turns and record timeouts, unnatural cooperation and contradictions separately from agent errors.
3. Return a labeled synthetic transcript set with realism checks against human conversations. Exclude simulator failures from application grades and report how many.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 121–124.
