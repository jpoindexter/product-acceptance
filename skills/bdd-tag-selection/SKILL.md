---
name: bdd-tag-selection
description: "Audit the scenarios selected by a Cucumber tag expression. Expand inherited tags into each concrete case."
---

# Audit the scenarios selected by a Cucumber tag expression

1. Expand inherited tags into each concrete case.
2. Evaluate the intended expression over the case list and compare exact IDs with a dry run. Report accidental exclusions and empty selections.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A feature-level release tag includes a pending example group. Require the documented exclusion and verify a valid neighboring case still runs.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 7, PDF pages 210–214.
