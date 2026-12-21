---
name: loopeng-tool-pipeline
description: "Compose a reliable sequence of dependent tool calls."
---

# Compose a reliable sequence of dependent tool calls

1. Draw the input and output mapping for each step. Mark deterministic handoffs, human decisions and the first irreversible effect.
2. Validate each intermediate result before passing it on. Inject a failure at every boundary and compare a composed operation with independent calls for interruption and diagnostic clarity.
3. Return a stage contract with stop, partial completion and reconciliation behavior. Never let a convenience wrapper bypass a required approval.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 6, PDF pages 54–56, 60, 287.
