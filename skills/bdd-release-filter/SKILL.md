---
name: bdd-release-filter
description: "Verify that a release-specific report contains the intended scenarios."
---

# Verify that a release-specific report contains the intended scenarios

1. Obtain the release manifest independently of tags and identify how feature, rule and scenario tags combine.
2. Compare the effective selection against that manifest. Check untagged, inherited, deferred and multiply assigned examples.
3. Return extra, missing and stale IDs plus the corrected filter proposal. A green subset cannot establish readiness for excluded scope.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 16.5.2, 16.5.3. PDF pages 469–471.
