---
name: mst-interval-encoding
description: "Validate an ODT interval translation by round trip. Record variable types, granularity and domain restrictions."
---

# Validate an ODT interval translation by round trip

1. Record variable types, granularity and domain restrictions.
2. Encode strict and inclusive endpoints explicitly. Decode each interval and compare membership at the two ends and adjacent representable values.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

An integer range above 2 through 5 becomes (2,5]. Require 2 and 6 outside, 3 and 5 inside. Reject a translation that silently includes 2.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, appendix V, PDF pages 257–259.
