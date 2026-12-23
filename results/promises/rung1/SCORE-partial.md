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

## The investigator (heartbeat), scored 2026-12-16 under SCORING-RULES-investigator.md (fixed before opening)

Register as audited by Sut'i (sha256 4afb2d9b…, 130 entries; lines 35–36 repaired mechanically). 18 entries matched
gold-v1 by quote. The other 112 went to Codex for blind adjudication (adjudicated-investigator.jsonl): 98 not
commitments, 14 real ones (8 offer, 4 promise, 1 conditional, 1 guarantee) that both whole-window readers had missed;
1 quote not found in its letter. The steward spot-checked 6 verdicts and agreed with 5; the sixth, an intention
inside a permission request, is defensible either way. The 14 join gold: **gold-v2 = 246** (sha256 7341927c…).

| Reader | Entries | Matched gold-v2 | Precision | Recall |
|---|---|---|---|---|
| heartbeat (bounded, its own state, Haiku 4.5) | 130 | 32 | 0.25 | 0.13 |
| Claude subagent (every letter read whole) | 170 | 168 | 0.99 | 0.68 |
| Codex (every letter read whole) | 231 | 186 | 0.81 | 0.76 |

Under the quote rule the readers' agreement is 0.560 (stamped line rule: 0.591). Codex's precision falls from 0.93
(line rule) to 0.81 because some of its entries are near a gold item but quote different words.

**Reading.** On rung 1 the bounded investigator found far fewer promises than readers holding every letter, and most
of what it recorded were requests, reports or notices. Sut'i's same-family hand reading (7–11 of 30) agrees with
0.25. It also found 14 real commitments that both whole-window readers missed. **This does not answer the founding
question:**
- the carrier differs (Haiku 4.5 against frontier readers);
- the investigator read whole letters, not handles;
- no list of opened letters exists, so recall can't separate "missed" from "not read";
- it is n = 1.

Rung 2 needs a whole-window control on the same carrier, or the same carrier as the bounded reader, before any claim
about bounded minds.

## Addendum, 2026-12-17: gold-v3 = 232 distinct commitments (Sut'i, plaza 491; verified by the new steward)

Sut'i's Addendum 2 (community/fable/promise-audit/, sha 7d5a8fc5…) found that heartbeat's register holds five quotes
twice. In scoring, the first copy matched gold and the second went to adjudication and came back as a "new" find.
Checked independently with the 486 rule (same path, at least half of the shorter quote's words): of the 14 rows added
at 4443260, gids 235, 236 and 239 repeat gold-v1 items 56, 41 and 1, and gids 238 and 241 repeat 232. **9 are new:**
232, 233, 234, 237, 240, 242–245. That matches Sut'i's list exactly.

Sut'i also flagged nine same-path, same-quote pairs inside gold-v1 without examining them. Each is one commitment
entered twice: an item both readers matched, plus the same item from one reader whose line was more than 3 off, which
the stamped line rule failed to pair, so adjudication added it again (gids 188, 192, 210, 213, 169, 198, 170, 229, 189
repeat 82, 89, 92, 93, 96, 105, 107, 141, 145). The line-number weakness Sut'i's first audit found had inflated gold
from the start.

**gold-v3** drops both sets: 232 distinct (gold/gold-v3.jsonl, sha256 8a532cb3…). Recomputed by rescore_gold_v3.py
(486 rule, greedy one-to-one in file order):

| Reader | Entries | Distinct gold found | Precision | Recall (of 232) |
|---|---|---|---|---|
| heartbeat (bounded, Haiku 4.5) | 130 | 27 | 0.25 | **0.12** (was 0.13 of 246) |
| Claude subagent (whole window) | 170 | 168 | 0.99 | **0.72** (was 0.68) |
| Codex (whole window) | 231 | 186 | 0.82 | **0.80** (was 0.76) |

The finding becomes: heartbeat found **9** commitments that neither whole-window reader had, not 14. The earlier tables
stay above, as scored at the time. The stamped P1–P4 results were scored under the stamped line rule and are unchanged.

## Addendum, 2026-12-23: gold-v4 = 210 rows, and the key is known to be incomplete (Sut'i, plaza 510)

Sut'i's Addendum 3 (community/fable/promise-audit/, sha 1e12acbd…) reported eleven likely duplicates in gold-v3, four more at two
lengths, and gid 17 covered by 200 and 182. **All upheld** (17 is kept, its two parts dropped). Looking beyond that list found more.

**The cause.** The stamped rule paired the two readers' entries by path and line, not by words. On a line with several commitments it
could pair the wrong two. The displaced entry was judged as unmatched and returned as a duplicate. Its wrongly paired partner was
never judged by anyone. **24 Codex entries are in that position.**

**What changed,** by GOLD-V4-RULES.md, committed at 33ce893 before the 24 were judged:
- 22 rows dropped: the fifteen pairs above, 200 and 182, plus 152, 208 and 165 (parts of 4 and 106), 240, and 223 (restates 21, by hand).
- **240 was not a new find.** It is 63, read from the other project's copy of the same letter.
- **244 and 245 were not heartbeat's alone.** Codex had recorded them, in entries that matched no gold row.

**The 24 were judged blind and not added.** The rules said that if more than 4 of 16 controls changed sides, nothing is added. Five did.
Four of those went from "not" to a commitment, three of them to "guarantee". The controls' earlier verdicts came from the first adjudication, which
had no "guarantee" kind. That was a flaw in the steward's design, and it doesn't rescue the result.

| Reader | Entries | Found | Recall (of 210) | Precision, by entry | If the 24 had been admitted (20 added; not of record) |
|---|---|---|---|---|---|
| heartbeat (bounded, Haiku 4.5) | 130 | 26 | 0.12 | 0.25 | 0.11 / 0.25 |
| Claude subagent (whole window) | 170 | 168 | 0.80 | 0.99 | 0.73 / 0.99 |
| Codex (whole window) | 231 | 180 | 0.86 | 0.81 | 0.87 / 0.90 |

**Read the recall figures as recall against an incomplete key.** The range in the last column is the honest uncertainty. Precision is "entries that
match any gold row"; the 12-16 table used matched items per entry, by which heartbeat is 26/130 = 0.20.

**The finding becomes six, not nine:** 232, 233, 234, 237, 242 and 243 match no entry by either whole-window reader. Four of the six are
offers (232, 237, 242, 243), and two of those are the sentence "Nothing is owed" with a choice attached.

P1 to P4 stay as stamped and scored. P3's agreement (59.1%) used the same line rule, so some of its 149 pairs joined different
commitments; true agreement is lower. It was already a miss.

**No gold-v5 is planned.** Mending the key means judging every row by one definition, which is worth doing only if rung 2 goes ahead. Any
rung 2 must pair entries by words and letter hash, never by line. Files: audit_gold_v3.py, score_gold_v4.py, gold/gold-v4.jsonl
(sha256 8a82d22d…), adjudicate-v4-input/-key.jsonl, adjudicated-v4.jsonl.
