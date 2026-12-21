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
| source | Included requirement IDs separated by spaces. Legacy packs use free-text references. Mark a proposal in the source register. |
| slice | first or release. The first slice should deliver a useful outcome by itself. |
| path | success, alternative, failure, recovery or boundary. Every journey needs a success and at least one other path. Include a success in the first slice. Pair each failure with a recovery in that journey. |
| given / action / expected | Starting conditions, reproducible action and observable pass condition. Name what must stay unchanged when it matters. |
| proof | Required demonstration, e.g. after-restart readback and comparison with the original. |
| state | open, blocked, failed or passed. Design examples start open. |
| candidate / reviewer / actual / evidence | Fill after a real check. Specify build or revision, evaluator, observation and retrievable receipt. Include failed attempts. |
| follow_up | For a failure or block, record who owns the next step and what resolves it. |

If an accepted boundary example also completes the primary journey, label its path `success` and record the boundary value and precision in `given`. Use `boundary` for additional edge probes. Path is the role of the case. Its state stays `open` until evidence exists. If no end-to-end success is known, leave the gap visible.

**Weak** — Saving works well.

**Concrete** — With a saved draft open in two windows, edit the title in the first window and save. Save an older draft in the second. The person sees the conflict and the newer title survives reopening. Compare the two saved revisions.

Use thresholds supported by a requirement. If latency, accuracy or accessibility targets are missing, name the open decision. For agent work, score actual effects, missed work and human interventions. For launches, separate link creation, delivery, first use, retention and payment.

## Re-entry after a change

Keep the editable CSVs and brief in the project. Reopen them, compare new source revisions, list impacted IDs and preserve prior evidence before resetting changed checks. Review the first slice for newly missing dependencies. Validate with the checker and review the actual user journeys manually. The checker cannot confirm a citation, authenticate evidence, compare a build or authorize shipment.

## Trace requirements before writing checks

New packs include requirements.csv. Inventory the source first, independently of any existing checks. Use stable IDs starting with an uppercase letter followed by uppercase letters, digits, underscores or hyphens. Record one behavior, its document and revision, a decision (include, later, exclude or undecided) and a reason for anything outside current scope. An undecided item remains a gap. Track owners and revisit dates in the brief.

For example, suppose a weather app must retain a saved city when a new lookup fails.

```csv
id,requirement,source,decision,reason
R1,Display the selected city,Brief v2 section 1,include,
R2,Preserve the previous city after lookup failure,Brief v2 section 2,include,
R3,Allow a retry after failure,Brief v2 section 2,include,
```

Use space-separated included IDs such as `R1 R3` in the check's source field when both obligations are exercised. Put the document references in requirements.csv. For this example, check a successful selection, force a lookup failure and compare the prior city, then retry and read back the new city. If no check cites R3 the checker reports a gap. A misleading citation can still pass structural validation. Compare each expected result to its actual source.

Legacy packs retain free-text sources. To opt in, preserve a copy, add the register from assets, translate sources to IDs without losing the original citations and append the Traceability section from the brief template. Re-render and compare before adopting it. Keep custom product trackers in their existing format.

## AI evaluation evidence

Use one requirement ID per promise. Give a reported rate its evaluation unit, population, eligible count, excluded count, dataset split, sampling method, rubric, grader and candidate versions in the brief. Keep sensitive traces outside the pack. Link to evidence by opaque ID. A blocked or unobserved action cannot earn a pass from a convincing response. Record an explicit expected fallback for missing context or failed tools.

Keep synthetic cases, regression outcomes and traffic estimates separate. For graded outputs, record the human comparison and uncertainty alongside the raw score. Passing one example cannot establish a population target. See the [worked cases](evals-examples.md).

## Agent loop evidence

Start with the intended user outcome and a prohibited effect. Distinguish the host’s limits from an instruction asking the model to stop. Link the request ID, operation key, attempt, candidate and authoritative receipt. Capture minimal observable events without private reasoning, secrets or customer payloads.

A timeout describes an observation. Verify the destination before retrying. Record the original budget and elapsed time across restarts. A safe refusal can satisfy a protection check while the original task remains incomplete. Use the [worked cases](loop-examples.md) for examples.
