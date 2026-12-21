---
name: mst-select-states
description: "Reduce raw program states to meaningful test states without losing behavior."
---

# Reduce raw program states to meaningful test states without losing behavior

1. Compare histories by enabled actions, response rules and subsequent possibilities. Keep raw values as parameters if only the input data differs.
2. Split histories when a shared next action changes the calculation or legal continuation. Add a checkpoint if ordinary coverage can skip verifying a reset.
3. Return a state dictionary with a distinguishing future action for each split. Challenge each merge using two histories and the same suffix.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 91–94.
