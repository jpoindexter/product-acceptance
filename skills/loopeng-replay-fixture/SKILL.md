---
name: loopeng-replay-fixture
description: "Build a deterministic offline replay fixture from a failing trace."
---

# Build a deterministic offline replay fixture from a failing trace

1. Collect the permitted initial state, versioned instructions, ordered observations, timing, call IDs and effect receipts. Redact private data without breaking references.
2. Replace dependencies with matching recorded responses. Refuse unexpected calls. Reconstruct the original result, then change one response to isolate the divergence.
3. Return a reproducible fixture, first mismatched event and unresolved runtime dependencies. Replaying a recording cannot prove the live service changed.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 11, PDF pages 126–139, 141–142.
