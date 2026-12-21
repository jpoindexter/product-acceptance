---
name: loopeng-shared-board
description: "Test asynchronous agent work on a shared blackboard."
---

# Test asynchronous agent work on a shared blackboard

1. Define claimable items, allowed readers and writers, revision checks, lease expiration and evidence required to close an item.
2. Simulate two claims on one item, a stale write, a worker crash and late completion after reassignment. Preserve conflicting results for resolution.
3. Return the ownership timeline and final board state. Require one accepted revision and reconcile any uncertain effects before releasing a claim.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 69–76, 291–293.
