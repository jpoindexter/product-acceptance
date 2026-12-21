---
name: bdd-automation-triage
description: "Decide which acceptance scenarios merit automation. Classify each example by rule stability, business visibility, repetition, cost of setup and risk of missing a regression."
---

# Decide which acceptance scenarios merit automation

1. Classify each example by rule stability, business visibility, repetition, cost of setup and risk of missing a regression.
2. Prototype uncertain behavior first. Use a focused lower-level check for a technical rule, a repeatable executable journey for stable user outcomes or an owned manual check for costly rare observations. Record the trigger to reconsider each choice.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A new export format still lacks an agreed layout. Prototype its visual result, automate the settled row-count rule and keep visual approval assigned to a reviewer until the format is stable.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 8, PDF pages 235–237.
