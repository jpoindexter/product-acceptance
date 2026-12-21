---
name: bdd-wait-interaction
description: "Represent synchronization as a reusable Screenplay interaction. Name the awaited condition, actor ability, polling bound and failure diagnostic."
---

# Represent synchronization as a reusable Screenplay interaction

1. Name the awaited condition, actor ability, polling bound and failure diagnostic.
2. Wait on a fresh observation and compose the interaction immediately before its dependent action.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A button is present but disabled. Require an enabled observation before the click and return the last observed state if time expires.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 12, PDF pages 353–357.
