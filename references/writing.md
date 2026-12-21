# Write one falsifiable outcome at a time

A reviewer who has never seen the implementation should be able to perform the check and identify a wrong result.

**Pattern**

Given an actor and starting state, perform a specific action. Observe the externally visible result or prohibited effect. Name the proof needed to distinguish a real success from a plausible failure.

| Field | Rule |
| --- | --- |
| id | Stable unique ID, e.g. SAVE-01. Keep it when wording changes without altering behavior. |
| area | Exact ID from an included coverage row. Add new rows for product-specific needs. |
| journey | A named user goal. Use the same name across its paths. |
| actor | A person or system role with explicit rights. |
| source | Brief requirement, design state, contract or other traceable reference. Mark a proposal as such. |
| slice | first or release. The first slice should deliver a useful outcome by itself. |
| path | success, alternative, failure, recovery or boundary. |
| given / action / expected | Starting conditions, reproducible action and observable pass condition. Name what must stay unchanged when it matters. |
| proof | Required demonstration, e.g. after-restart readback and comparison with the original. |
| state | open, blocked, failed or passed. Design examples start open. |
| candidate / reviewer / actual / evidence | Fill after a real check. Specify build or revision, evaluator, observation and retrievable receipt. Include failed attempts. |
| follow_up | For a failure or block, record who owns the next step and what resolves it. |

**Weak** — Saving works well.

**Concrete** — With a saved draft open in two windows, edit the title in the first window and save. Save an older draft in the second. The person sees the conflict and the newer title survives reopening. Compare the two saved revisions.

Use thresholds supported by a requirement. If latency, accuracy or accessibility targets are missing, name the open decision. For agent work, score actual effects, missed work and human interventions. For launches, separate link creation, delivery, first use, retention and payment.

## Re-entry after a change

Keep the editable CSVs and brief in the project. Reopen them, compare new source revisions, list impacted IDs and preserve prior evidence before resetting changed checks. Review the first slice for newly missing dependencies. Validate with the checker and review the actual user journeys manually. The checker cannot confirm a citation, authenticate evidence, compare a build or authorize shipment.
