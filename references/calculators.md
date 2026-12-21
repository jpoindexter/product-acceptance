# Local acceptance calculators

From the Product Acceptance checkout, run `python3 scripts/measure.py MODE input.json` or supply JSON on standard input. The calculator uses Python’s standard library. It reads no other project files and makes no service calls. Keep fixtures local, remove personal content and preserve the candidate ID alongside each result. A result describes only the supplied fixture.

## Agreement

Use string ratings, one row per item. Preserve reviewer column order for Cohen and quadratic kappa. Use JSON null for missing ratings. Complete pairs are required for those two statistics and incomplete rows count as exclusions. For quadratic weighting, supply the whole ordered scale, even unused levels. The losses are squared differences in level positions. The ratio cancels any common scale factor.

```sh
python3 scripts/measure.py agreement <<'JSON'
{"method":"quadratic","scale":["low","mid","high"],"ratings":[["low","low"],["mid","high"],["high","high"],["low",null]]}
JSON
```

Three usable pairs and one exclusion give observed loss 1/3 and expected loss 5/3, hence 0.8. The score is null when chance loss is zero. For additional methods replace the input with one of these objects.

| Method | Input | Expected |
|---|---|---|
| Cohen | `{"method":"cohen","ratings":[["A","A"],["A","A"],["A","B"],["B","B"]]}` | 0.5 |
| Fleiss | `{"method":"fleiss","ratings":[["A","A","A"],["A","B","B"]]}` | 0.25 |
| Nominal alpha | `{"method":"alpha","ratings":[["A","A"],["A","B"],["B",null]]}` | 0 with one exclusion |

Fleiss requires equal panel sizes. Nominal alpha uses only rows with at least two ratings and computes expected disagreement without replacement. Review excluded items and sampling bias before using a score. No score proves that the reviewers are correct.

## Ranking

Include the full judged pool for each query. Nonnegative grades use linear gain. A positive grade is relevant. Unjudged top results are rejected. Duplicates consume a slot and add no further gain. Short lists use the requested denominator. Reciprocal rank is truncated at k. An empty relevant pool leaves recall and normalized gain undefined. Summaries give the number of usable queries for each mean.

```sh
python3 scripts/measure.py ranking <<'JSON'
{"k":3,"queries":[{"ranked":["x","a","a"],"grades":{"x":0,"a":1,"b":3}},{"ranked":[],"grades":{"y":1}}]}
JSON
```

The first query earns precision 1/3, recall 1/2 and reciprocal rank 1/2. Its ideal list places b before a. The second misses, giving a mean reciprocal rank of 1/4.

## Readiness

Use one candidate and one agreed scope. Include every feature with its required rule IDs. Supply one consolidated result per specified rule, including pending and blocked cases. Omit a rule from results only when it has no example. Consolidate a rule as pass only when every required example passed on that candidate.

```sh
python3 scripts/measure.py readiness <<'JSON'
{"features":{"export":["type","owner"],"preview":["type"]},"results":{"type":"pass","owner":"pending"}}
JSON
```

Both rules are specified. Only preview is ready. Remove the owner result to see a missing specification. This calculation cannot detect requirements left out of the input inventory.

## Transitions

Give each edge a unique ID and two state IDs. Supply one array of edge IDs per independent observed path. The checker verifies continuity, edge coverage and whether each exit was preceded in the same visit by all of its source’s self-loops in any order. Model guards, order-dependent behavior, valid starts and arrival assertions need separate evidence.

```sh
python3 scripts/measure.py transitions <<'JSON'
{"edges":{"edit":["open","open"],"save":["open","closed"]},"paths":[["edit"],["save"]]}
JSON
```

Both edges occurred but save lacks a combined witness. A single path containing edit followed by save supplies it. Do not join independent sessions to manufacture that evidence.

## Steps

Use a single run in recorded event order. Count each dispatch, including retries. Restart keeps the counter and terminal state. Verified and cancel are terminal. Only supply verified after checking the outcome independently.

```sh
python3 scripts/measure.py steps <<'JSON'
{"cap":2,"events":["dispatch","restart","dispatch","verified","dispatch"]}
JSON
```

Event five violates both rules. The result lists `after_terminal` and `over_cap` for that event. Positions start at one. Empty violations mean the recorded sequence respected these two controls. Check missing events, late effects and actual completion separately.
