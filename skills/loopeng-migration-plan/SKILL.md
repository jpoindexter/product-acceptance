---
name: loopeng-migration-plan
description: "Check a data migration agent’s plan for loss and unsafe retries."
---

# Check a data migration agent’s plan for loss and unsafe retries

1. Inventory source and destination schemas, stable keys, transformations, exclusions and baseline counts using approved fixtures. Define what must remain unchanged.
2. Rehearse batches with duplicate keys, an interrupted commit and an unexpected schema difference. Reconcile counts, representative values and checksums before advancing.
3. Return a batch ledger, invalidated assumptions, restart cursor and rollback limitations. Matching totals alone cannot rule out corrupted records.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 5, PDF pages 42–46.
