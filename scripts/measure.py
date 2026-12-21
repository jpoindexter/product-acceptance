"""Offline acceptance calculations. Read one JSON object from a file or stdin."""
import argparse
from collections import Counter
import json
import math
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ids(values, unique=False):
    require(isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values),
            "expected a list of nonempty string IDs")
    require(not unique or len(set(values)) == len(values), "duplicate ID")
    return values


def agreement(data):
    method = data["method"]
    rows = data["ratings"]
    require(isinstance(rows, list) and rows, "supply at least one rating row")
    require(all(isinstance(row, list) and all(v is None or isinstance(v, str) and v.strip()
                                              for v in row) for row in rows), "use string labels or null")
    panel = [[v for v in row if v is not None] for row in rows]
    if method in ("cohen", "quadratic"):
        require(all(len(row) == 2 for row in rows), "expected two fixed reviewer columns")
        panel = [row for row in panel if len(row) == 2]
        require(panel, "no complete pairs")
        scale = ids(data["scale"], True) if method == "quadratic" else []
        if method == "quadratic":
            require(len(scale) >= 2 and all(v in scale for row in panel for v in row),
                    "declare the full ordered scale")

        def loss(a, b):
            return (scale.index(a) - scale.index(b)) ** 2 if scale else int(a != b)

        left, right = map(Counter, zip(*panel))
        observed = sum(loss(a, b) for a, b in panel) / len(panel)
        expected = sum(n * m * loss(a, b) for a, n in left.items()
                       for b, m in right.items()) / len(panel) ** 2
    else:
        require(method in ("fleiss", "alpha"), "unknown agreement method")
        if method == "fleiss":
            require(len({len(r) for r in panel}) == 1 and len(panel[0]) >= 2,
                    "Fleiss requires an equal number of ratings per item, at least two")
        panel = [row for row in panel if len(row) >= 2]
        require(panel, "no pairable items")
        pooled = Counter(v for row in panel for v in row)
        n = sum(pooled.values())
        observed = sum(sum(c * (len(row) - c) for c in Counter(row).values()) /
                       (len(row) - 1) for row in panel) / n
        expected = sum(c * (n - c) for c in pooled.values()) / (n * (n - (method == "alpha")))
    return dict(method=method, used=len(panel), excluded=len(rows) - len(panel),
                observed_loss=observed, expected_loss=expected,
                score=1 - observed / expected if expected else None)


def ranking(data):
    k, queries = data["k"], data["queries"]
    require(type(k) is int and k > 0 and isinstance(queries, list) and queries,
            "supply positive integer k and at least one query")
    results = []
    for query in queries:
        gold = query["grades"]
        require(isinstance(gold, dict) and all(key.strip() and type(v) in (float, int)
                and math.isfinite(v) and v >= 0 for key, v in gold.items()), "invalid grade")
        ranked = ids(query["ranked"])[:k]
        require(set(ranked) <= gold.keys(), "unjudged ID in top k")
        gains = [0 if x in ranked[:i] else gold[x] for i, x in enumerate(ranked)]
        hits = [i for i, g in enumerate(gains, 1) if g > 0]
        relevant = sum(v > 0 for v in gold.values())

        def dcg(values):
            return sum(g / math.log2(i + 2) for i, g in enumerate(values))

        ideal = dcg(sorted(gold.values(), reverse=True)[:k])
        results.append(dict(precision=len(hits) / k, recall=len(hits) / relevant if relevant else None,
                            rr=1 / hits[0] if hits else 0, ndcg=dcg(gains) / ideal if ideal else None,
                            short_by=k - len(ranked), duplicates=len(ranked) - len(set(ranked))))
    summary = {}
    for key in ("precision", "recall", "rr", "ndcg"):
        scores = [row[key] for row in results if row[key] is not None]
        summary["mrr" if key == "rr" else key] = dict(
            mean=sum(scores) / len(scores) if scores else None, used=len(scores))
    return dict(k=k, per_query=results, summary=summary)


def transitions(data):
    edges, paths = data["edges"], data["paths"]
    require(isinstance(edges, dict) and edges and isinstance(paths, list), "supply edges and paths")
    ids(list(edges))
    loops, exits = {}, {}
    for key, pair in edges.items():
        require(len(ids(pair)) == 2, "each edge needs two states")
        a, b = pair
        if a == b:
            loops.setdefault(a, set()).add(key)
        else:
            exits[key] = a
    seen, witnessed = set(), set()
    for path in paths:
        state, run = None, set()
        for edge in ids(path):
            a, b = edges[edge]
            require(state is None or a == state, "disconnected path")
            seen.add(edge)
            if a == b:
                run.add(edge)
            else:
                if loops.get(a, set()) <= run:
                    witnessed.add(edge)
                run.clear()
            state = b
    return dict(missing_edges=sorted(edges.keys() - seen),
                missing_exit_witnesses=sorted(exits.keys() - witnessed))


def readiness(data):
    features, results = data["features"], data["results"]
    require(isinstance(features, dict) and features and isinstance(results, dict),
            "supply feature and result objects")
    ids(list(features))
    required = set()
    for rules in features.values():
        require(ids(rules, True), "empty feature")
        required.update(rules)
    require(results.keys() <= required and all(v in ("pass", "fail", "pending", "blocked")
            for v in results.values()), "unknown rule or status")
    ready = sorted(f for f, rules in features.items() if all(results.get(r) == "pass" for r in rules))
    return dict(ready=ready, features=len(features), specified=len(results), required=len(required),
                missing=sorted(required - results.keys()),
                unresolved={k: v for k, v in results.items() if v != "pass"})


def steps(data):
    limit, events = data["cap"], ids(data["events"])
    require(type(limit) is int and limit >= 0, "use a nonnegative integer cap")
    attempts, stopped, violations = 0, False, {}
    for i, event in enumerate(events, 1):
        require(event in ("dispatch", "restart", "verified", "cancel"), "unknown event")
        if event == "dispatch":
            attempts += 1
            reasons = []
            if stopped:
                reasons.append("after_terminal")
            if attempts > limit:
                reasons.append("over_cap")
            if reasons:
                violations[i] = reasons
        elif event in ("verified", "cancel"):
            stopped = True
    return dict(attempts=attempts, violation_positions=list(violations), violations=violations)


MODES = dict(agreement=agreement, ranking=ranking, transitions=transitions,
             readiness=readiness, steps=steps)


def unique_pairs(items):
    result = dict(items)
    require(len(items) == len(result), "duplicate JSON key")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=MODES)
    parser.add_argument("file", nargs="?", type=argparse.FileType("r"), default=sys.stdin)
    args = parser.parse_args()
    try:
        payload = json.load(args.file, object_pairs_hook=unique_pairs)
        print(json.dumps(MODES[args.mode](payload), allow_nan=False, indent=2))
    except (ValueError, KeyError, TypeError, OverflowError) as error:
        parser.error(str(error))
