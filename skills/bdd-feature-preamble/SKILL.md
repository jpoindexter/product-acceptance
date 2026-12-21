---
name: bdd-feature-preamble
description: "Write a feature introduction that exposes hidden obligations. Identify who benefits, the capability and its purpose."
---

# Write a feature introduction that exposes hidden obligations

1. Identify who benefits, the capability and its purpose.
2. Scan descriptions and comments for rules with observable consequences. Move each binding exception into an example and retain rationale in prose.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A comment says archived files cannot be edited. Add a refusal example that checks unchanged contents and trace it back to the rule.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 7, PDF pages 196–202.
