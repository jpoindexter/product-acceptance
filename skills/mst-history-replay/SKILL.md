---
name: mst-history-replay
description: "Test undo, redo and editing across states that appear identical."
---

# Test undo, redo and editing across states that appear identical

1. Capture a clean baseline and choose two ways to produce a visually similar intermediate state. Preserve identifiers, history and mode settings.
2. Apply the same subsequent edit to each, then exercise undo, redo and finalization where supported. Inspect content and retained history independently.
3. Return a minimized sequence with the earliest divergent state. Include a plain-mode control to isolate interaction effects.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 126–129.
