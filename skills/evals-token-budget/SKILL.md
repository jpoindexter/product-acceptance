---
name: evals-token-budget
description: "Reduce model input and output tokens without hiding regressions."
---

# Reduce model input and output tokens without hiding regressions

1. Break observed token use into instructions, demonstrations, retrieved text, history and response. Choose a measurable quality floor.
2. Test one reduction at a time on long and short inputs. Check required evidence, omissions, truncation and output validity as well as tokens saved.
3. Return the smallest sufficient context and response budgets with cost per successful task and examples of harmful cuts.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 210–212.
