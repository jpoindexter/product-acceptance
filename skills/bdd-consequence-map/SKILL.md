---
name: bdd-consequence-map
description: "Find observable consequences in an undocumented legacy workflow. For each journey step identify who can observe the effect, where it appears and when it is final."
---

# Find observable consequences in an undocumented legacy workflow

1. For each journey step identify who can observe the effect, where it appears and when it is final.
2. Cross-check a transient message against an independent durable surface.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A booking banner shows success but the reservation disappears after refresh. Record the contradictory observations and leave the intended rule for owner review.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 14, PDF pages 400–405.
