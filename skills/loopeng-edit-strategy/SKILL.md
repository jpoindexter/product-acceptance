---
name: loopeng-edit-strategy
description: "Choose a safe edit strategy for automated refactoring."
---

# Choose a safe edit strategy for automated refactoring

1. Identify the semantic target, all references, similarly named symbols, strings and generated files. Capture baseline behavior and a clean rollback point.
2. Compare targeted replacement, structured patch, syntax-aware rename and full rewrite on a representative fixture. Check ambiguous anchors, repeated execution and stale files.
3. Return the chosen method, expected changed locations and verification that unrelated content survived. Reject a patch applied to a different revision.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 14, PDF pages 181–189.
