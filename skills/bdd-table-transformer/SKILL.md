---
name: bdd-table-transformer
description: "Map a Cucumber data table into domain objects. Define an explicit header-to-field conversion and one transformation per value type."
---

# Map a Cucumber data table into domain objects

1. Define an explicit header-to-field conversion and one transformation per value type.
2. Validate the entire input before constructing domain actions. Preserve row numbers and report all conversion errors together.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A valid first row precedes an impossible date. Return the failing cell and prove no partial creation occurred. Reorder columns to check name-based binding.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 8, PDF pages 256–260.
