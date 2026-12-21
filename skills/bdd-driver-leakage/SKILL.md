---
name: bdd-driver-leakage
description: "Audit step code for browser dependencies before refactoring."
---

# Audit step code for browser dependencies before refactoring

1. Find hardcoded addresses, duplicated locators, technical waits and direct driver calls inside steps.
2. Classify each dependency by change frequency. Move configuration to the environment, locators to components and waits to interactions. Preserve visible outcomes in the specification.
3. Return a migration sequence and compare the same example under two local configurations where available.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 10.4, 11.1. PDF pages 317–320.
