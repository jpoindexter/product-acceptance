---
name: bdd-fixture-cleanup
description: "Verify API fixture teardown without concealing the scenario result. Keep an ownership ledger of created resources."
---

# Verify API fixture teardown without concealing the scenario result

1. Keep an ownership ledger of created resources.
2. Remove only owned fixtures in dependency order and confirm the documented post-delete visibility. Report assertion and cleanup outcomes separately.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

One assertion fails and cleanup times out. Preserve both failures, the owned ID and a reconciliation step before any retry.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 13, PDF pages 388–392.
