---
name: loopeng-schema-upgrade
description: "Test compatibility across tool revisions. Apply this for Loop Engineering pattern 27. Inventory consumers, queued calls and cache entries by schema revision."
---

# Test compatibility across tool revisions

1. Inventory consumers, queued calls and cache entries by schema revision.
2. Replay a valid old payload through the migration path and validate the response under the caller’s contract.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A renamed required field drops a destination. Require an explicit migration or rejection before dispatch. Record the oldest supported revision.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 288.
