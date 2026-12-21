---
name: evals-prefix-invalidation
description: "Audit prompt cache invalidation from changing prefixes. Compare serialized requests from the beginning until the first differing token."
---

# Audit prompt cache invalidation from changing prefixes

1. Compare serialized requests from the beginning until the first differing token.
2. Move stable permitted content before volatile fields when semantics allow. Measure actual billed cache hits separately from potential reuse.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

An early timestamp invalidates a long shared prefix. Compare matched requests after relocation and ensure user-specific data remains isolated.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 210–212.
