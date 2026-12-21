---
name: mst-use-case-extensions
description: "Generate tests from a use case and its numbered exceptions."
---

# Generate tests from a use case and its numbered exceptions

1. Write the main path, actor, entry conditions and successful exit. Attach each alternative to the precise step it changes.
2. For each extension follow the shared prefix, deviation and any return to the main flow. Vary retries at the final allowed attempt.
3. Return scenario IDs with distinct final states, omitted combinations and any history-sensitive behavior requiring a state model.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 82–86.
