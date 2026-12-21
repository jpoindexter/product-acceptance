---
name: mst-fault-masking
description: "Expose cancelling defects in combined calculations. Split the final value into independently specified contributions."
---

# Expose cancelling defects in combined calculations

1. Split the final value into independently specified contributions.
2. Evaluate a baseline, each factor alone and both together. Compare intermediate values even when the combined total matches.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A fee is two units high and a discount is two units high. Report both component errors alongside the apparently correct total.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 58–62.
