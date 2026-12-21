---
name: bdd-step-completion
description: "Prove asynchronous step completion before reporting success. Trace each asynchronous step from binding through actor activities to the runner completion signal."
---

# Prove asynchronous step completion before reporting success

1. Trace each asynchronous step from binding through actor activities to the runner completion signal.
2. Delay the final verification and force a rejection. Compare the step status with the eventual result.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A submission succeeds but its delayed confirmation fails. Require a failed step on that same scenario and prevent the next action from racing the unfinished check.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 14, PDF pages 415–420.
