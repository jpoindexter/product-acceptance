---
name: evals-tool-selection
description: "Evaluate whether an agent chooses the right tool or abstains."
---

# Evaluate whether an agent chooses the right tool or abstains

1. Map each intent to allowed tools, valid alternatives, prerequisites and cases needing clarification. Include both mandatory lookup and no-call controls.
2. Compare the first attempted action to that set. Separate missed calls, redundant calls and wrong choices. Check whether overlapping descriptions explain confusion.
3. Return a selection matrix by intent and a proposed description change with counterexamples. A right answer by guessing cannot satisfy a required lookup.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 146–150, 161–162.
