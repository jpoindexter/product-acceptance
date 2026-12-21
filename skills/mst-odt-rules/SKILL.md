---
name: mst-odt-rules
description: "Generate optimized domain tests from a decision table or policy."
---

# Generate optimized domain tests from a decision table or policy

1. Describe each distinct outcome as a rule including precedence and exclusions. Convert alternate conditions into equivalent explicit regions and check for holes and conflicts.
2. For each rule choose feasible truth-changing examples with other relevant conditions enabled. Keep unchanged inputs unconstrained only where the rule permits.
3. Return symbolic and concrete cases linked to source rules. Re-evaluate the original policy on every concrete row and expose disagreements before merging.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 177–187.
