---
name: bdd-portable-web
description: "Decouple web tests from a specific browser driver with Serenity/JS."
---

# Decouple web tests from a specific browser driver with Serenity/JS

1. Inventory framework-specific selectors, waits and driver setup leaking into tasks.
2. Describe elements through portable queries, keep lean component definitions separate and inject the browser ability at configuration time.
3. Return a portability checklist and a representative scenario across configured drivers. Mark unexercised adapters explicitly.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 15.2.1, 15.2.2, 15.2.3, 15.2.4, 15.2.5, 15.2.7. PDF pages 441–447, 451–452.
