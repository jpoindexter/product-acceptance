---
name: bdd-action-query
description: "Split a stateful UI helper into actions and read-only queries. List methods by whether they mutate state or return an observation."
---

# Split a stateful UI helper into actions and read-only queries

1. List methods by whether they mutate state or return an observation.
2. Extract separate collaborators and make implicit navigation explicit. Exercise the query twice against one unchanged fixture.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

Reading a badge silently marks messages read. Expose that change as an action and require repeatable reads with no writes.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 11, PDF pages 338–340.
