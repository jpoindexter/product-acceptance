---
name: loopeng-repository-context
description: "Select relevant code context for a large-repository agent."
---

# Select relevant code context for a large-repository agent

1. Start from a failing test, symbol or stack frame. Follow definitions, callers, dependency edges and nearest tests. Mark the evidence each selection supplies.
2. Fit targeted excerpts, module summaries and file pointers into a context budget. Hide an important caller in a different module and test whether retrieval still finds it.
3. Return a context manifest, missing contracts and expansion trigger. Compare localization accuracy and tokens with a broad-read baseline.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 14, PDF pages 182–188, 313–314.
