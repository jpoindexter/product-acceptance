---
name: bdd-page-factory
description: "Bind page components using Selenium PageFactory or Serenity-managed fields."
---

# Bind page components using Selenium PageFactory or Serenity-managed fields

1. Inspect which runner owns the page instance, driver and locator resolution.
2. Map fields explicitly with FindBy where conventions are ambiguous. Initialize through the supported factory or injected Serenity lifecycle and avoid stale cached elements.
3. Return field mappings and a recreation check after navigation. Distinguish missing injection from missing DOM elements.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 11.3.8, 11.3.10. PDF pages 332–334, 336–337.
