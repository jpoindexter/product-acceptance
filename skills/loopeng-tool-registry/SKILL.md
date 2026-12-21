---
name: loopeng-tool-registry
description: "Test dynamic tool discovery across capability and schema changes."
---

# Test dynamic tool discovery across capability and schema changes

1. Build a versioned registry with purpose, schema, access scope and availability. Identify the minimum metadata for selection and full documentation needed at call time.
2. Simulate addition, removal, stale cached schemas and a permission change between discovery and execution. Revalidate the chosen operation against the current registry.
3. Return a discovery and invocation matrix, stale-version policy and safe refresh path. Unknown definitions and unavailable tools stay uncallable.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 6, PDF pages 56–58, 65–67, 288.
