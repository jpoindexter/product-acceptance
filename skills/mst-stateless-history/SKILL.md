---
name: mst-stateless-history
description: "Find hidden dependencies in a supposedly stateless rule. Run the same final action after two histories with identical visible inputs."
---

# Find hidden dependencies in a supposedly stateless rule

1. Run the same final action after two histories with identical visible inputs.
2. Compare responses and subsequent eligibility. Locate the shortest preceding change that affects the result.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A removed benefit is restored only if no replacement was selected. Add a history variable and demonstrate the formerly indistinguishable paths.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 73–82.
