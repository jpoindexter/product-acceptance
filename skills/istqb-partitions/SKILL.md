---
name: istqb-partitions
description: "Reduce large input domains with equivalence partitioning."
---

# Reduce large input domains with equivalence partitioning

1. Group inputs with the same specified response into disjoint sets. Include invalid, absent and malformed classes.
2. Choose one representative per class, holding other fields valid when isolating rejection. Split a class if two members produce different expected effects.
3. Return the representatives, expected outcomes and exercised classes over total classes per dimension. Flag untested combinations.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 4.2.1. PDF pages 39–40.
