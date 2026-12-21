---
name: bdd-cucumber-setup
description: "Wire a minimal Cucumber runner in an existing Java or TypeScript project."
---

# Wire a minimal Cucumber runner in an existing Java or TypeScript project

1. Inspect the current build, versions, test engine and discovery paths. Reuse its dependency manager.
2. Place a single feature and matching glue in the correct resource and package paths. Configure classpath discovery in Java or TypeScript loading and globs for JS.
3. Run a selected example and the suite where permitted. Prove discovery by count and an intentional failing expectation, then restore and report.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 3.5.1, 8.2.1, 8.2.2, 8.2.3, 8.3.1, 8.3.2. PDF pages 75–79, 241–247.
