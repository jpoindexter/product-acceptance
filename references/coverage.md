# Walk the product in both directions

Start with the first useful result and walk backward to everything required to get there. Then play each role forward, from discovery and first use to return, support, export or exit. For every handoff ask who can see it, what can fail, what survives, and what evidence would settle a disagreement.

Use the review questions in assets/areas.csv as prompts. They are not prewritten requirements. Group by journey, not by feature count. Add a row for every distinctive promise the generic list missed. Record one of these decisions in coverage.csv.

- **include** — write linked checks now.
- **later** — give a reason and a trigger for revisiting.
- **exclude** — explain why the area does not apply.
- **undecided** — name the open question and owner. Keep the scope visibly incomplete.

For each screen consider first use, normal use, no results, slow response, interrupted work, refusal, correction and return. For every side effect consider least privilege, double submission, ambiguous completion, reconciliation, revocation and independent readback. Test unsupported input and a valid alternative to the happy path. Avoid repeating a global check on every screen unless the risk changes.

## Adaptation examples

- Weather app — transition from location permission denied to a manual city. Include stale weather timestamps, units, time zones and provider outages. Measure a real first forecast separately from installs.
- Recruiting service — isolate agencies, preserve attribution when a person is submitted twice, and check who can see private notes after a permission change. Use authorized test records.
- Autonomous desktop operator — test an approved event while the UI is closed, independently verified output, uncertain effects, spending boundaries and the next decision. A timer alone earns no business outcome.

## Definition of coverage

Reconcile against the actual list of requirements, actors, screens, events, integrations, platforms, promises and risks. Every item needs an observable check or a documented scope decision. A passing schema validation, matching another product's count or a prototype walkthrough cannot establish completeness. Report missing inputs and unverified paths explicitly.
