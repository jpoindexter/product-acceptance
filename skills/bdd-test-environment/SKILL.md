---
name: bdd-test-environment
description: "Select isolated in-memory or disposable container dependencies for BDD."
---

# Select isolated in-memory or disposable container dependencies for BDD

1. Identify which database or service semantics influence the rule and where a fake differs.
2. Use an in-memory option for compatible semantics or a pinned disposable service for parity. Wait for readiness and inject the actual endpoint into the fixture.
3. Return a repeatable setup, seed, reset and teardown plan with a parity check. Use only approved local dependencies.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 8.6.1, 8.7.1. PDF pages 267–271.
