---
name: bdd-step-data
description: "Convert Cucumber tables to validated domain data."
---

# Convert Cucumber tables to validated domain data

1. Identify list, key-value or multi-record shape and define header meanings.
2. Map each value explicitly, distinguishing empty, absent and invalid values. Validate headers before calling domain actions.
3. Return typed rows with row-specific errors. Test a malformed row and a change of column order.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 8.4.5. PDF pages 256–260.
