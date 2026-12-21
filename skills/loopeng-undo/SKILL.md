---
name: loopeng-undo
description: "Test undo and honest recovery for agent changes."
---

# Test undo and honest recovery for agent changes

1. Classify each effect as reversible, compensable or irreversible. Capture the target revision, before-state and owner before proposing a change.
2. Exercise undo in isolation after success, after another actor edits the target and after a previous undo. Check dependencies and independent readback.
3. Return a restoration or compensation record with conflicts and permanent effects. Never overwrite another change or imply that deleting a local record reverses delivery.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 240–242, 291, 298.
