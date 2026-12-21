---
name: loopeng-transitions
description: "Validate an agent state machine before connecting tools."
---

# Validate an agent state machine before connecting tools

1. List states, required fields, legal transitions and who may trigger each. Include timeout, cancellation, failed validation and terminal states.
2. Replay valid and invalid event sequences against the proposed rules. Reject unknown transitions and malformed state before mutation. Verify every reachable nonterminal state has a bounded exit.
3. Return a transition table, missing guards and the shortest counterexample. Verify rejected events leave the prior state unchanged.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 3, PDF pages 24–28, 291.
