---
name: bdd-webdriver-session
description: "Manage Selenium WebDriver across Cucumber step classes."
---

# Manage Selenium WebDriver across Cucumber step classes

1. Identify who owns startup, session configuration and disposal for UI scenarios.
2. Inject one scenario-scoped driver into related steps and keep actors isolated. Initialize only when needed and close on failure.
3. Verify state persists within a scenario and disappears across scenarios. Return session ownership and leak checks.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 10.2.6, 10.2.7, 10.2.8, 10.2.9, 10.2.10. PDF pages 291–298.
