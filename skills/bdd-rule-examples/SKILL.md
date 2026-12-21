---
name: bdd-rule-examples
description: "Use a Gherkin Rule to separate conflicting examples. Name the invariant and scope, group examples underneath and identify an example that narrowly falls outside it."
---

# Use a Gherkin Rule to separate conflicting examples

1. Name the invariant and scope, group examples underneath and identify an example that narrowly falls outside it.
2. Check runner support and preserve IDs if grouping in separate files.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

An exception for expired vouchers appears under the rule for active ones. Separate the two and verify the same voucher amount gives the intended different outcomes.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 7, PDF pages 214–220.
