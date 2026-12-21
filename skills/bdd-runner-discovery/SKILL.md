---
name: bdd-runner-discovery
description: "Diagnose why a Java or TypeScript runner finds zero scenarios. Trace one fixture from feature root to glue loading and runner selection."
---

# Diagnose why a Java or TypeScript runner finds zero scenarios

1. Trace one fixture from feature root to glue loading and runner selection.
2. Compare working directory, built resources or module loader and tag filters. Inspect discovered IDs before evaluating pass status.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A Java resource exists only in source or a TypeScript step never loads. Show the missing path and prove a deliberately unbound step becomes visible after repair.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 8, PDF pages 241–247.
