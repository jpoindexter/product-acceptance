---
name: loopeng-consensus-gate
description: "Enforce a required agreement rule. Apply this for Loop Engineering pattern 55. Freeze the proposal revision and eligible roles."
---

# Enforce a required agreement rule

1. Freeze the proposal revision and eligible roles.
2. Count unique votes against the declared rule and handle abstention, dissent and timeout explicitly.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Two approvals cover different revisions. Keep the action pending and list which approvals the current version still needs.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 293.
