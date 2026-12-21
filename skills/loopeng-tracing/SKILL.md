---
name: loopeng-tracing
description: "Design and qualify an agent trace backend."
---

# Design and qualify an agent trace backend

1. List the questions needed to explain a failed run. Specify parent-child spans for model calls, tools, state revisions and effects with redacted IDs, timing and cost.
2. Compare candidate tracing options on a nested failure, parallel steps and missing spans. Check correlation, retention, access, exportability, sampling loss and overhead.
3. Return a trace contract and evidence of which questions each backend can answer. Exclude secrets, private reasoning and unneeded payloads.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 11, PDF pages 124–132, 135–138.
