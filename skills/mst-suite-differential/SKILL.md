---
name: mst-suite-differential
description: "Compare generated suites by observable obligations. Normalize paths from different models into common action and result IDs."
---

# Compare generated suites by observable obligations

1. Normalize paths from different models into common action and result IDs.
2. Map each requirement to a complete witnessed path and total the setup plus action costs. Identify unique coverage on both sides.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

Two models visit the same states but only one restores a withdrawn benefit. Show its shortest distinguishing sequence and preserve it before adopting the smaller suite.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, appendices II–IV, PDF pages 248–257.
