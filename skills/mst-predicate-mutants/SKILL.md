---
name: mst-predicate-mutants
description: "Audit predicate cases with an operator and threshold mutation matrix."
---

# Audit predicate cases with an operator and threshold mutation matrix

1. List plausible single changes to comparisons, constants and logical joins. Fix precision and distinguish changes that are equivalent over the actual domain.
2. Evaluate the source rule and each variant on every proposed input. Mark where the changed decision reaches a checked effect. Include a negative control where both versions agree.
3. Return surviving mutations, equivalent forms with justification and new distinguishing inputs. Preserve unknown equivalence and avoid claims about arbitrary program faults.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 149–154, 157–165.
