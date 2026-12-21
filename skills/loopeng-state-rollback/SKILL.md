---
name: loopeng-state-rollback
description: "Reconcile effects after restoring state. Apply this for Loop Engineering pattern 45. Identify the last consistent snapshot."
---

# Reconcile effects after restoring state

1. Identify the last consistent snapshot.
2. List external operations since that revision and classify each as absent, confirmed or unknown. Restore a fixture and reconcile before resuming.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A local rollback forgets an issued refund. Keep its remote receipt associated with the restored order and prevent a duplicate payment.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 291.
