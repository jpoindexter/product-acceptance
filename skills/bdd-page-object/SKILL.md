---
name: bdd-page-object
description: "Extract component-level Page Objects from brittle browser scripts."
---

# Extract component-level Page Objects from brittle browser scripts

1. Group locators, waits and interactions by cohesive page region. Identify behavior shared by several journeys.
2. Expose user tasks and domain-valued observations. Keep pass criteria in the scenario and hide driver details behind the component.
3. Return the public interface and verify two different rules can query the same component independently.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 11.1, 11.2, 11.3.1, 11.3.2, 11.3.3, 11.3.4, 11.3.5, 11.3.6, 11.3.7. PDF pages 319–332.
