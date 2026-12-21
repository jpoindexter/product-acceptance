---
name: mst-selection-stop
description: "Define a test design stopping rule before execution. Choose the fault class, coverage unit, required witnesses and risk owner."
---

# Define a test design stopping rule before execution

1. Choose the fault class, coverage unit, required witnesses and risk owner.
2. List the units from the specification before inspecting generated cases. Separate a met criterion from a time limit.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A suite stops at 20 tests while one required transition remains. Report the missing edge, its risk and a concrete resumption case.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 1, PDF pages 27–35.
