---
name: bdd-collection-check
description: "Validate every displayed result against a search or filter rule."
---

# Validate every displayed result against a search or filter rule

1. Choose data with matching and nonmatching records. Define expected cardinality, ordering and duplicates where relevant.
2. Resolve the collection after loading and map fields relative to each row. Reject accidental empty results before universal assertions.
3. Report unexpected, absent and duplicate identities. Test a mixed result and a legitimate empty search separately.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 11.3.9. PDF pages 334–336.
