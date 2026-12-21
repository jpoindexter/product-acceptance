---
name: bdd-component-object
description: "Extract a repeatable component from a page object. Identify the smallest region with its own actions and observations."
---

# Extract a repeatable component from a page object

1. Identify the smallest region with its own actions and observations.
2. Accept a scoped root and resolve descendants inside it. Expose domain values and keep the expected result in the calling scenario.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

Two identical address cards share labels. Edit the second and assert the first remains unchanged after a refresh.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 11, PDF pages 324–331.
