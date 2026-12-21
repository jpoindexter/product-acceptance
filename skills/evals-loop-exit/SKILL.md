---
name: evals-loop-exit
description: "Test when a tool loop should finish, stop or ask for help."
---

# Test when a tool loop should finish, stop or ask for help

1. Define success, no progress, unrecoverable error, turn cap and time budget. Capture the observable action and result at each step.
2. Replay successful, repeating and unavailable-tool fixtures with no real effects. Check premature success, repeated calls after failure and boundary behavior at the cap.
3. Return termination reason, steps, resource use and final evidence per path. Distinguish a safe bounded exit from task completion.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 2, PDF pages 38–40, 45–47, 153–154.
