---
name: bdd-companion-object
description: "Choose between lean and companion page objects. Start with element descriptions used across multiple tasks."
---

# Choose between lean and companion page objects

1. Start with element descriptions used across multiple tasks.
2. Move related reusable interactions behind a companion when repetition appears. Keep single-use assertions in the scenario.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

Two workflows operate the same date picker with different deadlines. Reuse the picker operation and show each workflow still enforces its own deadline.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 15, PDF pages 444–447.
