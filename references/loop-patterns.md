# Agent pattern index

Use the pattern number from appendix B of the 2026 playbook to find the corresponding acceptance procedure. Pages refer to detailed entries, counting the cover as page one. The shorter overview on pages 278–283 repeats the same numbers. Each pattern has its own destination. Use the linked procedure for the specific failure and retain the same acceptance ID across related checks.

## Exiting and limiting loops

| Pattern | PDF page | Command | Acceptance question |
|---:|---:|---|---|
| 1 | 284 | [`$loopeng-step-cap`](../skills/loopeng-step-cap/SKILL.md) | What prevents another step after the limit? |
| 2 | 284 | [`$loopeng-goal-exit`](../skills/loopeng-goal-exit/SKILL.md) | Does verified completion cancel unnecessary work? |
| 3 | 284 | [`$loopeng-spend-reserve`](../skills/loopeng-spend-reserve/SKILL.md) | Can an extra call consume the reporting reserve? |
| 4 | 284 | [`$loopeng-divergence`](../skills/loopeng-divergence/SKILL.md) | Did the last revision improve a checked outcome? |
| 5 | 284 | [`$loopeng-cycle-break`](../skills/loopeng-cycle-break/SKILL.md) | Can a repeated state be distinguished from fresh progress? |
| 6 | 284 | [`$loopeng-retry-delay`](../skills/loopeng-retry-delay/SKILL.md) | Does retry delay fit the remaining deadline? |
| 7 | 284 | [`$loopeng-priority-cutoff`](../skills/loopeng-priority-cutoff/SKILL.md) | Will urgent obligations survive budget exhaustion? |
| 8 | 285 | [`$loopeng-state-recovery`](../skills/loopeng-state-recovery/SKILL.md) | Which effects are reconciled on resume? |
| 9 | 285 | [`$loopeng-wall-timeout`](../skills/loopeng-wall-timeout/SKILL.md) | What happens if a call never returns? |
| 10 | 285 | [`$loopeng-nested-budget`](../skills/loopeng-nested-budget/SKILL.md) | Can a child exhaust its parent’s allowance? |
| 11 | 285 | [`$loopeng-parallel-join`](../skills/loopeng-parallel-join/SKILL.md) | Are independent branches safe to overlap? |
| 12 | 285 | [`$loopeng-conditional-strategy`](../skills/loopeng-conditional-strategy/SKILL.md) | Does the loop switch strategies when the task changes? |
| 13 | 285 | [`$loopeng-calibration-probe`](../skills/loopeng-calibration-probe/SKILL.md) | Is the initial complexity estimate worth its cost? |
| 14 | 285 | [`$loopeng-final-check`](../skills/loopeng-final-check/SKILL.md) | Can a final check catch a plausible false success? |
| 15 | 286 | [`$loopeng-adaptive-limits`](../skills/loopeng-adaptive-limits/SKILL.md) | Can a revised allowance exceed the authorized cap? |

## Calling tools

| Pattern | PDF page | Command | Acceptance question |
|---:|---:|---|---|
| 16 | 287 | [`$loopeng-tool-surface`](../skills/loopeng-tool-surface/SKILL.md) | Can the router omit the only eligible operation? |
| 17 | 287 | [`$loopeng-recovery-matrix`](../skills/loopeng-recovery-matrix/SKILL.md) | Can the backup honor the same contract? |
| 18 | 287 | [`$loopeng-tool-pipeline`](../skills/loopeng-tool-pipeline/SKILL.md) | Does the chain stop at an invalid intermediate result? |
| 19 | 287 | [`$loopeng-tool-fixtures`](../skills/loopeng-tool-fixtures/SKILL.md) | Are invalid arguments rejected before dispatch? |
| 20 | 287 | [`$loopeng-cache-safety`](../skills/loopeng-cache-safety/SKILL.md) | Can a stored response cross a tenant boundary? |
| 21 | 287 | [`$loopeng-tool-throttle`](../skills/loopeng-tool-throttle/SKILL.md) | How are throttled calls counted and retried? |
| 22 | 287 | [`$loopeng-safe-effects`](../skills/loopeng-safe-effects/SKILL.md) | Can an operation escape its permitted scope? |
| 23 | 288 | [`$loopeng-tool-registry`](../skills/loopeng-tool-registry/SKILL.md) | What if a tool disappears after selection? |
| 24 | 288 | [`$loopeng-tool-docs`](../skills/loopeng-tool-docs/SKILL.md) | Are the right instructions available before invocation? |
| 25 | 288 | [`$loopeng-effect-preview`](../skills/loopeng-effect-preview/SKILL.md) | Is the target revision still current? |
| 26 | 288 | [`$loopeng-unknown-write`](../skills/loopeng-unknown-write/SKILL.md) | Can a repeated request commit twice? |
| 27 | 288 | [`$loopeng-schema-upgrade`](../skills/loopeng-schema-upgrade/SKILL.md) | Does a schema change invalidate a cached call? |
| 28 | 288 | [`$loopeng-tool-health`](../skills/loopeng-tool-health/SKILL.md) | What if a required service starts offline? |
| 29 | 288 | [`$loopeng-result-budget`](../skills/loopeng-result-budget/SKILL.md) | Can a summary hide decisive evidence? |
| 30 | 288 | [`$loopeng-confirmation-binding`](../skills/loopeng-confirmation-binding/SKILL.md) | Is confirmation bound to this exact operation? |

## Context and state

| Pattern | PDF page | Command | Acceptance question |
|---:|---:|---|---|
| 31 | 290 | [`$loopeng-sliding-window`](../skills/loopeng-sliding-window/SKILL.md) | Which facts survive a moving context window? |
| 32 | 290 | [`$loopeng-landmarks`](../skills/loopeng-landmarks/SKILL.md) | Will an early decision survive compaction? |
| 33 | 290 | [`$loopeng-memory-ranking`](../skills/loopeng-memory-ranking/SKILL.md) | Does a search return relevant, eligible facts? |
| 34 | 290 | [`$loopeng-compression-replay`](../skills/loopeng-compression-replay/SKILL.md) | Does a shorter history change the decision? |
| 35 | 290 | [`$loopeng-memory-tiers`](../skills/loopeng-memory-tiers/SKILL.md) | Is a previous episode still applicable? |
| 36 | 290 | [`$loopeng-scratch-isolation`](../skills/loopeng-scratch-isolation/SKILL.md) | Are intermediate values isolated by task? |
| 37 | 290 | [`$loopeng-preference-update`](../skills/loopeng-preference-update/SKILL.md) | Can users correct their saved choices? |
| 38 | 291 | [`$loopeng-fact-expiry`](../skills/loopeng-fact-expiry/SKILL.md) | Does an expired fact trigger verification? |
| 39 | 291 | [`$loopeng-context-allocation`](../skills/loopeng-context-allocation/SKILL.md) | Can one context source crowd out another? |
| 40 | 291 | [`$loopeng-memory-eviction`](../skills/loopeng-memory-eviction/SKILL.md) | What may be evicted without losing an obligation? |
| 41 | 291 | [`$loopeng-shared-board`](../skills/loopeng-shared-board/SKILL.md) | Can simultaneous updates lose an accepted result? |
| 42 | 291 | [`$loopeng-revision-replay`](../skills/loopeng-revision-replay/SKILL.md) | Can a past revision be reconstructed? |
| 43 | 291 | [`$loopeng-transitions`](../skills/loopeng-transitions/SKILL.md) | Is every state field typed and required where appropriate? |
| 44 | 291 | [`$loopeng-state-invariants`](../skills/loopeng-state-invariants/SKILL.md) | Are inconsistent changes rejected before commit? |
| 45 | 291 | [`$loopeng-state-rollback`](../skills/loopeng-state-rollback/SKILL.md) | What remains changed after restoring local state? |

## Coordinating workers

| Pattern | PDF page | Command | Acceptance question |
|---:|---:|---|---|
| 46 | 292 | [`$loopeng-team-design`](../skills/loopeng-team-design/SKILL.md) | Who verifies the combined result? |
| 47 | 292 | [`$loopeng-stage-contract`](../skills/loopeng-stage-contract/SKILL.md) | Can each stage consume the prior output? |
| 48 | 292 | [`$loopeng-disagreement`](../skills/loopeng-disagreement/SKILL.md) | Are objections settled with independent evidence? |
| 49 | 292 | [`$loopeng-ensemble-vote`](../skills/loopeng-ensemble-vote/SKILL.md) | Does aggregation hide correlated mistakes? |
| 50 | 292 | [`$loopeng-specialist-route`](../skills/loopeng-specialist-route/SKILL.md) | Can an unsuitable specialist receive the task? |
| 51 | 292 | [`$loopeng-creative-loop`](../skills/loopeng-creative-loop/SKILL.md) | Did review improve the draft without breaking facts? |
| 52 | 292 | [`$loopeng-delegation-depth`](../skills/loopeng-delegation-depth/SKILL.md) | Can delegation grow without a shared limit? |
| 53 | 292 | [`$loopeng-board-claim`](../skills/loopeng-board-claim/SKILL.md) | Who owns an item after simultaneous claims? |
| 54 | 292 | [`$loopeng-specialist-bids`](../skills/loopeng-specialist-bids/SKILL.md) | Does a low bid conceal poor quality? |
| 55 | 293 | [`$loopeng-consensus-gate`](../skills/loopeng-consensus-gate/SKILL.md) | What happens when required agreement is absent? |
| 56 | 293 | [`$loopeng-scale-team`](../skills/loopeng-scale-team/SKILL.md) | Can demand spikes create more workers than permitted? |
| 57 | 293 | [`$loopeng-worker-drain`](../skills/loopeng-worker-drain/SKILL.md) | Is unfinished work accounted for when workers exit? |
| 58 | 293 | [`$loopeng-message-order`](../skills/loopeng-message-order/SKILL.md) | Can a late message reopen a finished task? |
| 59 | 293 | [`$loopeng-role-swap`](../skills/loopeng-role-swap/SKILL.md) | Does quality survive a change of roles? |
| 60 | 293 | [`$loopeng-escalation-chain`](../skills/loopeng-escalation-chain/SKILL.md) | Where does an unresolved decision go next? |

## Quality and control

| Pattern | PDF page | Command | Acceptance question |
|---:|---:|---|---|
| 61 | 294 | [`$loopeng-self-critique`](../skills/loopeng-self-critique/SKILL.md) | Can self-review identify a missing obligation? |
| 62 | 294 | [`$loopeng-scorer-trial`](../skills/loopeng-scorer-trial/SKILL.md) | Does an average score conceal a failed requirement? |
| 63 | 294 | [`$loopeng-counterexample-review`](../skills/loopeng-counterexample-review/SKILL.md) | Can a critical reviewer substantiate the objection? |
| 64 | 294 | [`$loopeng-citation-check`](../skills/loopeng-citation-check/SKILL.md) | Does each cited passage support the claim? |
| 65 | 294 | [`$loopeng-output-contract`](../skills/loopeng-output-contract/SKILL.md) | Does malformed output fail validation? |
| 66 | 294 | [`$loopeng-stream-guard`](../skills/loopeng-stream-guard/SKILL.md) | Can a prohibited response reach the user before the check? |
| 67 | 294 | [`$loopeng-consistency-ledger`](../skills/loopeng-consistency-ledger/SKILL.md) | Does a later answer contradict a standing fact? |
| 68 | 294 | [`$loopeng-confidence-routing`](../skills/loopeng-confidence-routing/SKILL.md) | Does confidence predict correctness on new cases? |
| 69 | 295 | [`$loopeng-bias-pairs`](../skills/loopeng-bias-pairs/SKILL.md) | Are comparable cases treated consistently? |
| 70 | 295 | [`$loopeng-trace-redaction`](../skills/loopeng-trace-redaction/SKILL.md) | Are private fields absent from every logging sink? |
| 71 | 295 | [`$loopeng-tracing`](../skills/loopeng-tracing/SKILL.md) | Can a reviewer reconstruct each effect and its actor? |
| 72 | 295 | [`$loopeng-change-velocity`](../skills/loopeng-change-velocity/SKILL.md) | Can rapid changes cross a cumulative threshold? |
| 73 | 295 | [`$loopeng-dry-run-parity`](../skills/loopeng-dry-run-parity/SKILL.md) | Does a preview leave all external state untouched? |
| 74 | 295 | [`$loopeng-canary`](../skills/loopeng-canary/SKILL.md) | What observation would stop a staged rollout? |
| 75 | 295 | [`$loopeng-stop-switch`](../skills/loopeng-stop-switch/SKILL.md) | Which jobs can still dispatch after cancellation? |

## Resource use

| Pattern | PDF page | Command | Acceptance question |
|---:|---:|---|---|
| 76 | 296 | [`$loopeng-model-tier`](../skills/loopeng-model-tier/SKILL.md) | Can a cheaper model handle the task safely? |
| 77 | 296 | [`$loopeng-prompt-pruning`](../skills/loopeng-prompt-pruning/SKILL.md) | Does reducing the prompt change required behavior? |
| 78 | 296 | [`$loopeng-semantic-cache`](../skills/loopeng-semantic-cache/SKILL.md) | Can similar requests need different answers? |
| 79 | 296 | [`$loopeng-batch-reconcile`](../skills/loopeng-batch-reconcile/SKILL.md) | Are partial batch results reconciled by ID? |
| 80 | 296 | [`$loopeng-compute-timing`](../skills/loopeng-compute-timing/SKILL.md) | Are unneeded branches skipped? |
| 81 | 296 | [`$loopeng-stream-interrupt`](../skills/loopeng-stream-interrupt/SKILL.md) | Does an interrupted stream leave a misleading final answer? |
| 82 | 296 | [`$loopeng-phase-budget`](../skills/loopeng-phase-budget/SKILL.md) | Can one phase starve the final response? |
| 83 | 296 | [`$loopeng-alerts`](../skills/loopeng-alerts/SKILL.md) | Does a warning arrive before exhaustion? |
| 84 | 297 | [`$loopeng-shared-prompts`](../skills/loopeng-shared-prompts/SKILL.md) | Which roles change when a shared instruction changes? |
| 85 | 297 | [`$loopeng-output-cutoff`](../skills/loopeng-output-cutoff/SKILL.md) | Can a response limit remove required details? |
| 86 | 297 | [`$loopeng-tool-join`](../skills/loopeng-tool-join/SKILL.md) | Can tool replies arrive out of order safely? |
| 87 | 297 | [`$loopeng-prefetch-value`](../skills/loopeng-prefetch-value/SKILL.md) | What data is fetched but never used? |
| 88 | 297 | [`$loopeng-deferred-result`](../skills/loopeng-deferred-result/SKILL.md) | Can a user find the eventual result of queued work? |
| 89 | 297 | [`$loopeng-pool-warmup`](../skills/loopeng-pool-warmup/SKILL.md) | Can pooled resources leak prior state? |
| 90 | 297 | [`$loopeng-cold-start`](../skills/loopeng-cold-start/SKILL.md) | Does lower first-request latency justify idle cost? |

## User control and recovery

| Pattern | PDF page | Command | Acceptance question |
|---:|---:|---|---|
| 91 | 298 | [`$loopeng-detail-disclosure`](../skills/loopeng-detail-disclosure/SKILL.md) | Can the user inspect the evidence behind a summary? |
| 92 | 298 | [`$loopeng-progress-view`](../skills/loopeng-progress-view/SKILL.md) | Does displayed progress correspond to recorded events? |
| 93 | 298 | [`$loopeng-undo`](../skills/loopeng-undo/SKILL.md) | Which changes can be reversed safely? |
| 94 | 298 | [`$loopeng-decision-explanation`](../skills/loopeng-decision-explanation/SKILL.md) | Can the explanation be verified from external observations? |
| 95 | 298 | [`$loopeng-preference-learning`](../skills/loopeng-preference-learning/SKILL.md) | Does a one-off exception change future defaults? |
| 96 | 298 | [`$loopeng-cross-format`](../skills/loopeng-cross-format/SKILL.md) | Is the presentation faithful to the underlying data? |
| 97 | 298 | [`$loopeng-session-restore`](../skills/loopeng-session-restore/SKILL.md) | Does a resumed session load the right project context? |
| 98 | 298 | [`$loopeng-user-recovery`](../skills/loopeng-user-recovery/SKILL.md) | Can a user recover without reading a stack trace? |
| 99 | 299 | [`$loopeng-feedback-routing`](../skills/loopeng-feedback-routing/SKILL.md) | Does a complaint result in a reproducible test? |
| 100 | 299 | [`$loopeng-support-agent`](../skills/loopeng-support-agent/SKILL.md) | Can a human continue without repeating the request? |
