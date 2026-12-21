# {{PROJECT}} · Product brief

## Product decision

- Primary user, buyer and situation —
- Problem, current alternative and supporting observations —
- Desired outcome, metric, threshold, time window and data source —
- Guardrail and stop condition —
- First useful end-to-end journey —
- Later release and explicit exclusions —

## Source register

Give each source or decision a short reference. Include the revision or date, screen or section, and whether the behavior is observed, requested or assumed. Map each in-scope requirement to its check IDs. Record a named owner and revisit trigger for unresolved questions.

## Roles, authority and test setup

- Actor, permitted actions, forbidden effects and consent boundaries —
- Platforms, environments, data, test accounts and dependency states —
- Candidate identity, reviewer and release decision owner —
- Reproduction, rollback and evidence storage —

## Decisions and changes

Record date, change, affected IDs, reason, owner and follow-up. Preserve superseded checks and prior results in version history before revising them. Record deviations, severity, owner, next review and impact on release.

## Outcome review

Track usage and verified customer outcomes separately from tests. Record actual observation, uncertainty and the next decision. Owner sign-off is pending until explicitly recorded.

## Traceability

<!-- product-acceptance:requirements-v1 -->
Inventory each obligation in requirements.csv independently of the test cases. Reconcile this register against the original sources before sign-off. Reference requirement IDs in the source field of checks.csv.
