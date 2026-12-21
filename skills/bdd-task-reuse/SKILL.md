---
name: bdd-task-reuse
description: "Extract a reusable subtask across journeys. Align two task sequences by business intent."
---

# Extract a reusable subtask across journeys

1. Align two task sequences by business intent.
2. Factor the invariant segment around explicit inputs and outputs, leaving journey-specific prerequisites outside. Compare traces for both callers after extraction.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A reorder uses a saved address while a gift requires a new one. Share item selection without inheriting either delivery choice.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 15, PDF pages 430–435.
