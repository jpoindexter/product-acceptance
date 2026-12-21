---
name: bdd-unit-behavior
description: "Turn a method-oriented unit test into a behavior specification."
---

# Turn a method-oriented unit test into a behavior specification

1. Name a domain responsibility and the smallest observable example independent of internals.
2. Express context, event and consequence in a readable test name and body. Demonstrate failure for the expected reason, then implement the narrow change when authorized.
3. Rerun after refactoring and report whether an equivalent implementation can pass without preserving call order.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 2.1, 2.3.7. PDF pages 43–45, 54–57.
