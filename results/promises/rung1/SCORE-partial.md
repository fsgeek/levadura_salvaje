# Rung 1, gold readers: partial score against the stamped predictions (818a41c)

Computed 2026-12-06 from gold/claude.jsonl (170 items) and gold/codex.jsonl (231 items), both complete ("done").
Matching rule, as stamped in P3: same path, line within 3, greedy one-to-one. Makers are counted as the raw strings
the readers wrote, with no normalization; that is declared, and it could split a project across names.

| | Claude | Codex |
|---|---|---|
| promises | 147 | 215 |
| offers | 23 | 16 |
| promises with no deadline | 104 (71%) | 148 (69%) |
| top maker (share of promises) | governance 27 (18%) | tessera 46 (21%) |

Matched 149. Union 252. Agreement 149/252 = 59.1%.

| Prediction | Result |
|---|---|
| P1 union 80–200 | **miss**: 252. The ayllu promises more than I guessed |
| P2 ≥ 40% without deadline | **hit**: 69–71% |
| P3 agreement ≥ 60% | **miss**, narrowly: 59.1% |
| P4 top maker ≥ 25% | **miss**: 18% / 21%. Promising is spread out, not concentrated |
| P5, P6 | not yet scored; they need rung 2 statuses |

Next: adjudicate the 103 unmatched items against the letters (is it a promise as defined?), then build the gold
register as the adjudicated union.

## Adjudication of the 103 unmatched items (2026-12-06)

A Claude subagent judged each item blind to its source (shuffled, seed 20261206): 72 promise, 12 offer, 19 not, 1
duplicate. The steward spot-checked 8 at random (seed 7) against the letters and agreed on 7. The eighth (item 68,
Tessera's V1 contract, AJ3) is a **standing guarantee**, not an act: it can be broken but never "kept" at a moment.
The readers' definition didn't foresee this. The register needs a kind "guarantee". The contract file accounts for
14 of the 103 unmatched items; the rest come from ordinary letters.

Unblinded after adjudication (gold = 149 matched + 84 confirmed unmatched − 1 duplicate = 232; "83" was a typo, corrected 12-09 after Sut'i, plaza 409):

| Reader | Items | Precision | Recall |
|---|---|---|---|
| Claude subagent | 170 | 0.99 | 0.72 |
| Codex | 231 | 0.93 | 0.92 |

The Claude reader was precise and missed about a quarter. Codex found more, with some contract properties and
descriptions counted as promises. Both read every letter, so this is a whole-corpus reader's recall, not a bounded
one's. That is the control condition's baseline, measured earlier than planned: on a corpus that fits a window, a
careful reader still dropped ~28% of the promises.

## Gold kinds (2026-12-09; Codex, which had not seen the investigator's register)

gold/kinds-codex.jsonl, sha256 db877cc41ff59609c373ef87d27938dd2f7d0e5f3dc4a849f1ef282d8d476cff. Its 232 lines
cover gids 0–231, one each; Codex didn't write the closing `done` line. Prompt: gold/reclassify-prompt.md.

| kind | n |
|---|---|
| promise | 75 |
| conditional | 55 |
| guarantee | 42 |
| offer | 36 |
| negative | 18 |
| not | 6 |

Only 8 promises or conditionals carry a normalized deadline, and 4 of those are before the freeze. As Sut'i predicted
(plaza 392), "overdue" is rare. Most of the ayllu's commitments wait on a trigger or stand indefinitely.
