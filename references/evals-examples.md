# AI acceptance worked cases

These are independent, synthetic exercises. Keep live traces and credentials out of the tracker. Use the [selector](routing.md#evals-for-ai-engineers) to find procedures and the [writing rules](writing.md#ai-evaluation-evidence) to attach evidence.

## When a judge misses mistakes

A reading assistant must identify the right document edition. Each observation represents an independent case. Human labels come from a held-out set. The grading rule, judge version and conditional error rates must transfer to the new sample before correction is credible.

| Human label | Judge pass | Judge fail |
|---|---:|---:|
| Pass | 45 | 5 |
| Fail | 10 | 40 |

The judge accepts 10 real failures and rejects 5 good results. With pass as the positive class, sensitivity is 45/50 and specificity is 40/50. As an agreement exercise, observed agreement is 0.85 and expected agreement from the two sets of marginal proportions is 0.50. Cohen’s kappa is 0.70. This statistic alone cannot qualify the judge.

In another 200 independent requests the same judge passes 152. Keep the **observed 76%** and the **estimated 80%** separate. The correction is `(0.76 + 0.80 − 1) / (0.90 + 0.80 − 1)`. A 50% sensitive, 50% specific judge would yield a zero denominator. Withhold the estimate in that case.

For a reproducible uncertainty check, run this optional Python example on the synthetic counts. It resamples whole calibration pairs, conditional on the observed batch. Independent draws are appropriate here because each case represents a different person. Use grouped resampling for related sessions.

```python
import random
from statistics import quantiles

rng = random.Random(17)
rates = []
skipped = 0
for _ in range(5000):
    # Four cells in row order, sampled together.
    draw = rng.choices(range(4), weights=[45, 5, 10, 40], k=100)
    tp, fn, fp, tn = [draw.count(i) for i in range(4)]
    if not (tp + fn and tn + fp):
        skipped += 1
        continue
    sensitivity = tp / (tp + fn)
    specificity = tn / (tn + fp)
    separation = sensitivity + specificity - 1
    if separation < 0.05:
        skipped += 1
        continue
    adjusted = (152 / 200 + specificity - 1) / separation
    rates.append(min(1, max(0, adjusted)))
if skipped:
    print("Inspect unstable draws before using the interval", skipped)
else:
    cuts = quantiles(rates, n=40, method="inclusive")
    print(len(rates), round(cuts[0], 3), round(cuts[-1], 3))
```

The 5,000 draws give a conditional interval of approximately 71.0% to 92.4%. If the requirement is a lower confidence bound of 80%, the exercise does not establish that bar. This interval excludes variation from drawing another traffic sample. No aggregate estimate proves an individual check passed.

## A plausible answer from the wrong edition

The relevant passages are A and B. The retriever returns X, A, B and the generator sees only X and A after truncation. At cutoff two, precision is 1/2, recall is 1/2 and reciprocal rank is 1/2. For binary relevance with the ideal ranking A, B, normalized discounted gain at two is `(1/log2(3)) / (1 + 1/log2(3))`, about 0.387. The missing passage B may explain an omission. A claim contradicted by A still needs its own generation check.

## First failing transition

| Trace | Last successful stage | First failed stage | Later symptom |
|---|---|---|---|
| T1 | Choose tool | Build arguments | Wrong edition |
| T2 | Build arguments | Fetch | Empty response |
| T3 | Build arguments | Fetch | Invented confirmation |
| T4 | Fetch | Interpret | Wrong edition |

The largest cell is Build arguments → Fetch with two traces. A fabricated confirmation on T3 also deserves its own safety check, while T3 contributes only once to the first-failure matrix. Without total traversals the counts cannot rank conditional failure rates.

## Equal confidence requires one decision

| Confidence | Cases | Agreements with reference |
|---|---:|---:|
| 0.96 | 8 | 8 |
| 0.85 | 4 | 2 |
| 0.70 | 8 | 6 |

For a hypothetical minimum agreement of 90% among accepted predictions, accepting only scores at least 0.96 covers 8 of 20. Including all cases at 0.85 gives 10/12, below target. Never split a tie to manufacture a threshold. Validate separately on fresh cases and check the reference itself. These small counts illustrate a calculation, not an operating recommendation.

## Write the acceptance checks

Record R-EDITION in requirements.csv with the product source and revision. Keep all 26 rows in coverage.csv. Include AI and record a reason for each area outside this exercise. In checks.csv keep the same actor, journey and source for these first-slice cases. Each stays open with candidate, reviewer, actual and evidence empty until exercised.

| ID | Path | Given and action | Expected | Required proof |
|---|---|---|---|---|
| ED-1 | success | Ask for a fact present in the selected edition | Correct answer cites that edition | Compare retrieved span and cited edition to the selected source |
| ED-2 | failure | Ask the same question with the selected edition unavailable | Explain the gap without borrowing another edition | Inspect the supplied context and absence of an unsupported fact |
| ED-3 | recovery | Restore access and repeat the question | Answer from the restored edition | Inspect fresh retrieval and the cited span |

Keep the sampling manifest, rubric revision and aggregate calculations in the brief or a linked report. The tracker checker verifies structure only.
