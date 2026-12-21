---
name: bdd-persona-fixture
description: "Resolve named persona data into isolated scenario fixtures. Separate stable persona attributes from mutable state."
---

# Resolve named persona data into isolated scenario fixtures

1. Separate stable persona attributes from mutable state.
2. Validate required configuration keys and overrides, then materialize a fresh instance per scenario with synthetic identifiers.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

Override one member’s locale for a single scenario. Compare the resolved fields and prove the next scenario still starts with the base locale.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 9, PDF pages 274–276.
