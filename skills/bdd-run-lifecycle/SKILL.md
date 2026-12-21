---
name: bdd-run-lifecycle
description: "Control shared test resources across parallel Cucumber scenarios."
---

# Control shared test resources across parallel Cucumber scenarios

1. Separate resources owned by the run, worker and individual scenario. Identify mutable shared flags that race.
2. Use run events or supported suite hooks for resource startup and shutdown, with fresh isolated data per case. Capture scenario metadata for diagnostics.
3. Return an event timeline. Exercise overlapping cases and a startup failure to check double initialization, stranded resources and cross-case leakage.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 8.5.2, 8.6.1. PDF pages 262–267.
