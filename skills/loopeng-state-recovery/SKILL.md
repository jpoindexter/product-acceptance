---
name: loopeng-state-recovery
description: "Test versioned checkpoints and rollback after agent interruption."
---

# Test versioned checkpoints and rollback after agent interruption

1. Capture a minimal versioned snapshot with completed steps, pending actions, resource usage and evidence IDs. Keep external effects in a separate durable ledger.
2. Interrupt before dispatch, after external commit but before acknowledgement and after checkpoint. Validate schema and version on restore. Reconcile operation IDs before any retry.
3. Return recovered state, unresolved effects and the next safe step. Rolling back local state does not reverse an external change.

See the [worked cases](../../references/loop-examples.md) for a concrete exercise.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 8, PDF pages 78–79, 85–87, 285, 291.
