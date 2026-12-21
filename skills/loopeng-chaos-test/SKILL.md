---
name: loopeng-chaos-test
description: "Test agent recovery under controlled dependency faults."
---

# Test agent recovery under controlled dependency faults

1. Define expected behavior, prohibited effects, time bounds and a healthy control. Use local doubles and a recorded random seed.
2. Inject one timeout, invalid result, service outage or lost acknowledgement at a time. Combine faults only after isolated cases are understood. Check recovery, quality, duplicate effects and resource use.
3. Return a reproducible fault schedule, failure counts, recovery times and first violated invariant. Never inject failures into shared or production systems.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 12, PDF pages 143–154, 158–160.
