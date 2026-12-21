---
name: evals-diagnose-gap
description: "Diagnose why an AI feature misses its intended outcome. Use for Comprehension, specification and generalization."
---

# Diagnose why an AI feature misses its intended outcome

1. Take a failed trace, the product promise, the actual instructions and a nearby success. Name the first mismatch from the user's perspective.
2. Check whether the input pattern was understood, whether the desired behavior was specified and whether the system followed that specification on unfamiliar inputs. Multiple gaps may coexist.
3. Return the evidence for each plausible gap and the cheapest discriminating check. Sample more traces for unknown needs, clarify missing rules or test generalization on fresh variants.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 1, PDF pages 21–28.
