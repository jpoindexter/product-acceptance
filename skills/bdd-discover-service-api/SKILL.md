---
name: bdd-discover-service-api
description: "Derive a service interface outside-in from acceptance steps."
---

# Derive a service interface outside-in from acceptance steps

1. Write the expected observable value first. Work backward to a domain operation for the triggering event and the smallest fixture supporting it.
2. Sketch a caller before defining the service. Separate input values, returned facts and dependencies. Derive collaborator contracts only as the example needs them.
3. Return a minimal interface and a second example that challenges it. Distinguish an unwired skeleton from a failing behavioral check.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 3.5.4. PDF pages 83–96.
