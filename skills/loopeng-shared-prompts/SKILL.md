---
name: loopeng-shared-prompts
description: "Change shared agent prompt components without breaking consumers."
---

# Change shared agent prompt components without breaking consumers

1. Inventory shared format, policy and schema fragments with versioned consumers. Identify conflicts with role-specific instructions.
2. Render a proposed change for every affected role. Check the final ordering, schema compatibility, prompt size and unchanged behavior on representative fixtures.
3. Return the dependency list, affected behaviors and rollback revision. Keep a local exception from silently altering every agent.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 13, PDF pages 167–168, 296–297.
