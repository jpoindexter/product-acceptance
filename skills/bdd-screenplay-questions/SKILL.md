---
name: bdd-screenplay-questions
description: "Design Screenplay Questions and assertions about observable state."
---

# Design Screenplay Questions and assertions about observable state

1. Choose the fact an actor can independently observe and its domain type.
2. Read current state through the actor's ability at evaluation time. Convert the result without embedding the expected answer.
3. Return the question and separate comparison. Show a wrong value produces a useful discrepancy.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 12.8.1, 12.8.2, 12.8.3. PDF pages 359–362.
