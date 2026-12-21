---
name: bdd-api-scope
description: "Split API contract testing from using APIs to exercise business behavior."
---

# Split API contract testing from using APIs to exercise business behavior

1. Identify the consumer promise and which evidence actually requires protocol details.
2. Specify contract examples using requests, responses and errors. Keep business examples in domain vocabulary and delegate setup or action to an adapter.
3. Return a consumer-to-contract map with an invalid request and the separate UI behavior still requiring proof.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 13.1, 13.2.1, 13.2.2, 13.3, 13.6. PDF pages 371–379, 392–393.
