---
name: bdd-background-scope
description: "Scope shared Gherkin setup to the rules that need it. List prerequisites for each scenario."
---

# Scope shared Gherkin setup to the rules that need it

1. List prerequisites for each scenario.
2. Lift only the common business context into the narrowest applicable Background. Expand the result back to individual scenarios and compare initial states.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A member-only setup changes a guest example. Move the setup under the member rule and keep the guest precondition explicit.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 7, PDF pages 213–215.
