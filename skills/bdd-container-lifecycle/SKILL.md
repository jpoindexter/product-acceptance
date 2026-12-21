---
name: bdd-container-lifecycle
description: "Rehearse disposable database startup in acceptance tests. Pin the fixture version, obtain the assigned endpoint and wait for an application-level query."
---

# Rehearse disposable database startup in acceptance tests

1. Pin the fixture version, obtain the assigned endpoint and wait for an application-level query.
2. Apply migrations and an isolated seed. Test reset and cleanup with parallel instances using approved local resources.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A port accepts connections before the schema exists. Keep setup pending until a sentinel query succeeds and report a bounded startup failure otherwise.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 8, PDF pages 267–270.
