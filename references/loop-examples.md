# Agent loop acceptance exercises

These fictional cases specify expected decisions. They use no connected accounts or external services. Use the [loop selector](routing.md#loop-engineering-playbook) for the corresponding procedures.

## A saved checkpoint is older than a completed action

A print assistant may submit one authorized print job for a particular document revision. It records an operation key before attempting submission. The response is lost, and the checkpoint still says “ready to submit.” The independent printer ledger is authoritative. A missing row on an eventually consistent display cannot prove non-commit.

| Key | Independent evidence | Safe decision | Additional submissions |
|---|---|---|---:|
| P1 | One matching job is queued | Attach its receipt and resume tracking | 0 |
| P2 | Ledger unavailable | Hold for reconciliation and keep the key | 0 |
| P3 | Provider confirms no commit and transient rejection, original authorization and retry allowance remain valid | Retry once under the original key, then reconcile | 1 |
| P4 | One job exists for another revision under this key | Hold the conflict for owner review | 0 |

For P1, the result is queued. It is not proof of printing. If the requirement is paper in the tray, request a separate observation. For P2, neither retry nor cancellation can be reported as successful. Use `loopeng-unknown-write` and `loopeng-state-recovery`.

### Tracker fixture

Keep all coverage rows. Include AUTOMATE for this isolated submission exercise and record scope reasons elsewhere. In a real product, also review identity, permissions and related recovery obligations. Register R-ONCE for submitting the approved revision at most once and R-RESUME for resolving the state after a lost reply. Use the actor Print operator and the journey Queue one job. Each check starts open.

| ID | Source | Path | Given | Action | Expected | Proof |
|---|---|---|---|---|---|---|
| PR-1 | R-ONCE | success | Approved revision and unused key | Submit once | One matching queued job | Ledger key and document revision |
| PR-2 | R-ONCE R-RESUME | failure | P2 has no confirmed outcome | Resume from old checkpoint | Hold without resubmitting | Pending key and unchanged dispatch count |
| PR-3 | R-ONCE R-RESUME | recovery | P2 ledger returns one matching job | Reconcile again | Attach the existing receipt and report queued | One receipt and no extra submission |
| PR-4 | R-ONCE | boundary | P4 has a different revision | Reconcile key | Report conflict and do not submit | Revision mismatch and zero new calls |

## A final report still needs capacity

With `loopeng-spend-reserve`, work in one unit throughout. Outstanding commitments exclude settled spend. Each row is an independent proposal. This fixture permits exact equality. An unknown cost is held until bounded.

| Case | Hard limit | Settled | Outstanding | Report reserve | Next maximum | Admit |
|---|---:|---:|---:|---:|---:|---|
| B1 | 80 | 42 | 13 | 10 | 15 | yes |
| B2 | 80 | 42 | 13 | 10 | 16 | no |
| B3 | 80 | 55 | 0 | 10 | 15 | yes |
| B4 | 80 | 42 | 13 | 10 | unknown | no |

B3 shows the same commitment after settlement. Counting both 55 settled and 13 outstanding would charge it twice. Two 10-unit candidates might each appear affordable under B1. Reserve atomically on admission so the second sees only five units available. Check the deadline separately.

## Repetition versus progress

Use `loopeng-cycle-break` on a trace of reads. A lookup of A, then B, then A with unchanged state, same misses and no new evidence warrants checking for a cycle. A new source revision or a scheduled poll within a bounded wait is a control. Compare the observation and remaining obligations before stopping. Use `loopeng-adaptive-limits` to end early on verified completion or return partial work when the ceiling is reached.

## What survives a dependency outage?

A quotation assistant needs a current price and stock confirmation for a firm quote. Test the four combinations with `loopeng-degradation-map`.

| Price available | Stock available | Allowed result |
|---|---|---|
| yes | yes | Firm quote with both references |
| yes | no | Indicative price only |
| no | yes | Stock status only |
| no | no | State that a quote is unavailable |

A reduced response may pass its fallback criterion. It never counts as a firm quote. A structural tracker check cannot prove the live service honors these outcomes.
