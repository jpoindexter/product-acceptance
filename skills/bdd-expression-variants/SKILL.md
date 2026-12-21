---
name: bdd-expression-variants
description: "Accept controlled wording variants in Cucumber Expressions. List allowed literals, optional fragments and typed arguments."
---

# Accept controlled wording variants in Cucumber Expressions

1. List allowed literals, optional fragments and typed arguments.
2. Exercise singular, plural and alternative forms against all registered bindings. Preserve a single interpretation for each accepted phrase.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

Accept one ticket and two tickets. Reject a near match for ticket refunds and show identical argument types for both valid forms.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 8, PDF pages 248–253.
