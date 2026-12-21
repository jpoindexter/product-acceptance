---
name: loopeng-parallel-join
description: "Check that parallel agent operations can safely rejoin."
---

# Check that parallel agent operations can safely rejoin

1. List reads, writes, shared quotas and result dependencies. Identify read-only operations eligible to overlap and operations that must serialize.
2. Replay reversed completion order, one missing result, duplicate completion and cancellation. Combine by task identity, checking freshness and incompatibilities before downstream use.
3. Return the dependency graph, final ordering and handling of partial results. Confirm equivalent behavior against a sequential control.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 45–48, 285, 297.
