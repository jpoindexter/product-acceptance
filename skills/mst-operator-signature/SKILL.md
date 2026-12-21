---
name: mst-operator-signature
description: "Diagnose a mistaken comparison from a truth signature. Hold the cut fixed."
---

# Diagnose a mistaken comparison from a truth signature

1. Hold the cut fixed.
2. Probe one representable value below, equal and above, in that order. Match observed booleans to the six simple operators and retest a distant point to challenge the hypothesis.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

False, true, true suggests greater-than-or-equal at that cut. If all three are true, investigate a shifted threshold or masking condition before changing the operator.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 146–154.
