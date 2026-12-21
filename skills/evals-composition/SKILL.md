---
name: evals-composition
description: "Review generated images against count, identity and placement constraints. Use for Text-to-image evaluation."
---

# Review generated images against count, identity and placement constraints

1. Translate the approved request into a list of required objects, distinct attributes, counts and spatial relationships.
2. Inspect the actual output region by region. Check for merged identities, extra objects, missing attributes and swapped positions. Use a human reviewer for uncertain matches.
3. Return a constraint-by-region verdict and a targeted retest of one ambiguous relation. Keep aesthetic preference separate from factual composition.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 157–158.
