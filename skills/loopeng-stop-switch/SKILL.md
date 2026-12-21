---
name: loopeng-stop-switch
description: "Exercise rate-of-change guards and an emergency agent stop."
---

# Exercise rate-of-change guards and an emergency agent stop

1. Specify the affected scope, allowed effect volume per window, stop authority and independent status signal. Include limits across concurrent workers.
2. With local doubles try just below, at and above the allowed rate. Trigger a stop while jobs are queued and one action is in flight. Inspect dispatches, late acknowledgements and recovery.
3. Return stop latency, blocked actions and unresolved commitments. Resume only after fresh authorization and reconciliation. Stopping cannot undo completed effects.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 152–158, 295.
