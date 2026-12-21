---
name: bdd-share-test-code
description: "Share version-compatible component test helpers across projects."
---

# Share version-compatible component test helpers across projects

1. Locate duplicated test logic and agree who owns the component contract.
2. Expose helpers from a separate test entry point aligned to the component version. Keep runtime bundles free of test dependencies.
3. Return the compatibility matrix, consumer smoke example and migration owner. Publishing requires separate authority.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 15.2.8. PDF pages 452–455.
