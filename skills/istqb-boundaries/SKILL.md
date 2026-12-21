---
name: istqb-boundaries
description: "Generate two-value or three-value boundary cases for ordered domains."
---

# Generate two-value or three-value boundary cases for ordered domains

1. Identify contiguous partitions, inclusive limits and the smallest meaningful increment in the product's units.
2. For each boundary value pair it with the closest value across the partition. For three-value coverage add the other neighbor too. Deduplicate inputs while retaining every obligation.
3. Return a value-to-outcome table and covered obligations over all applicable obligations. For integer 1 through 5 probe 0 and 1, then 5 and 6 for two-value coverage.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 4.2.2. PDF pages 40–41.
