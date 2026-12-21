---
name: bdd-actor-notes
description: "Verify deferred actor data across Screenplay tasks. Map each named note to the actor that writes it and the task that resolves it."
---

# Verify deferred actor data across Screenplay tasks

1. Map each named note to the actor that writes it and the task that resolves it.
2. Record the value at execution in a fixture and test missing, overwritten and cross-actor keys.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

One actor records a fresh address after a task is constructed. Verify the executing task uses the intended version and a second actor cannot read that note.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 14, PDF pages 412–418.
