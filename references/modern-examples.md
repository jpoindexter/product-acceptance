# Modern test design examples

These examples describe **planned** checks for a fictional document editor. Use the actual product's source register, data precision and stable check IDs. Keep each independently failing result in its own tracker row. A model or test matrix alone does not establish a pass.

## Distinguish a strict limit from an inclusive limit

Assume R1 says a document over 12 whole pages enters a long-document queue. Check that the input really is a count of pages. Choose two adjacent points and a second witness on each side with [four-point testing](../skills/mst-four-point/SKILL.md).

| Check | Pages | Role for > 12 | Expected queue | One mistake this could expose |
|---|---:|---|---|---|
| Q1 | 12 | OFF | Standard | Including 12 |
| Q2 | 13 | ON | Long | Starting at 14 |
| Q3 | 18 | IN | Long | Accepting only 13 |
| Q4 | 7 | OUT | Standard | Treating everything except 12 as long |

Q1 and Q2 alone would miss both mistakes in the final two rows. If the requirement instead says “at least 12”, ON becomes 12 and OFF becomes 11. For amounts in cents, calculate in cents. If the unit, rounding stage or treatment of equality is unknown, record the question before deciding expected outcomes.

## Isolate two conditions

Suppose R2 enables a warning when pages > 12 **and** available slots ≤ 3. Use [two-clause testing](../skills/mst-two-clause/SKILL.md).

| Pages | Slots | Expected warning | What this isolates |
|---:|---:|---|---|
| 13 | 3 | Yes | Both accepted boundaries |
| 18 | 1 | Yes | Both interiors |
| 12 | 3 | No | Page count just fails |
| 7 | 3 | No | Page count clearly fails |
| 13 | 4 | No | Capacity just fails |
| 13 | 8 | No | Capacity clearly fails |

A case with 12 pages and 4 slots cannot distinguish a mistaken inclusive page limit because the capacity condition already prevents the warning. Keep one condition true when challenging the other. If capacity depends on page count, verify reachability before using this matrix.

## Check history before an exit

Assume R3 permits renaming and reordering in Draft, and either submitting or discarding. Both edits stay in Draft. R4 requires submission to preserve both edits and discard to restore the baseline. Use a disposable document with distinct page identifiers and no live publishing.

1. Save a baseline. Rename and reorder, checking the Draft state after each action. Submit in the fixture. Reopen and compare the title and order independently.
2. Reset to the same baseline. Reorder and rename, checking each arrival. Discard and reopen. Check both the original title and original order.
3. Record the two self-loops, each exit and the [all-transition+](../skills/mst-all-transition-plus/SKILL.md) obligations. An ordinary edge set could include both edits only on the submission path and never test discard after editing. Vary order on the same exit as a separate experiment if order matters.

If a hidden pending write could restore an edit after discard, use an [arrival probe](../skills/mst-arrival-probe/SKILL.md) after the write finishes and check the reopened revision. Record the build and actual observations before updating any status.
