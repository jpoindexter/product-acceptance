---
name: mst-model-change
description: "Maintain state models and decide which generated tests need revalidation."
---

# Maintain state models and decide which generated tests need revalidation

1. Compare model versions by stable requirement, state and edge identifiers. Include changed guards, data and responses.
2. Trace inserted or removed transitions through reachable prefixes and dependent suffixes. Regenerate affected paths and retain unaffected case identities.
3. Return added, changed, retired and reusable cases with reasons. Check for unreachable states, missing arrivals and evidence tied to old versions.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 94–102.
