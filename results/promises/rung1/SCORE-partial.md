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
