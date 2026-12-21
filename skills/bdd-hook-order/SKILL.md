---
name: bdd-hook-order
description: "Verify paired setup and teardown under partial failure. Write the expected sequence for global and tagged hooks."
---

# Verify paired setup and teardown under partial failure

1. Write the expected sequence for global and tagged hooks.
2. Record which resources each setup actually acquired. Force failure midway and unwind only acquired resources in dependency order.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

Browser startup fails after a fixture lease. Require one lease release and preservation of the startup error even if cleanup reports a second failure.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 8, PDF pages 262–266.
