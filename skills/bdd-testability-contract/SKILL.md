---
name: bdd-testability-contract
description: "Define stable observation points for a dynamic interface. Identify the business entity, visible ready signal and unique actionable control."
---

# Define stable observation points for a dynamic interface

1. Identify the business entity, visible ready signal and unique actionable control.
2. Agree on a durable semantic selector or test hook. Check it after rerender and with two similar entities.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

Sorting two rows reverses their positions. The same record must still be addressed and its completion observable without a fixed delay.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 10, PDF pages 316–318.
