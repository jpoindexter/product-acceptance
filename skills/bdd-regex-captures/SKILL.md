---
name: bdd-regex-captures
description: "Audit regular expression step captures. Anchor the intended sentence and mark which groups supply handler arguments."
---

# Audit regular expression step captures

1. Anchor the intended sentence and mark which groups supply handler arguments.
2. Keep structural alternatives noncapturing. Inspect actual captured values, including optional and escaped text.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A currency prefix introduces a new group and shifts the amount argument. Compare the argument vector before and after the change with and without the prefix.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 8, PDF pages 253–256.
