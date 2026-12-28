# Can a conflict map keep our own notes straight? Scorecard (2026-12-27): it failed

Predictions: predictions/2026-12-27-own-notes-conflicts-steward.md (7b39875). Evaluation model v1, pipeline (d4fc85d) and result hashes were committed before the key was
opened. Data: results/own-notes-test/. Raw claims, judgments and decision records stay outside the repository; their hashes are in RESULTS.sha256.

**What ran.** 258 letters from 13 projects, copied. Codex planted 12 conflicts and 4 decoys in 16 letters and sealed the key. The pipeline extracted 4,277 claims, compared 11,504 pairs, judged
867 twice, and wrote 38 decision records. A small model answered 20 questions, twice per arm.

| | Prediction | Result |
|---|---|---|
| N1 | finds at least 8 of 12 planted conflicts | **miss**: 6 (C01, C02, C03, C05, C08, C11). One, C11, was settled by the wrong rule |
| N2 | reports at most 1 of 4 decoys | **hit**: 0 |
| N3 | passages alone: wrong at least 40% on conflict questions | **miss**: 7 of 24 (29%) |
| N4 | with records: wrong at most 15% | **fail**: 7 of 24 (29%), the same |
| N5 | records cost at most 1 right answer on undisputed questions | **hit**: 16 of 16 right in both arms |
| N6 | at least 3 letters outside levadura still say 24 | **miss**: none found, by keyword search of the originals |

N4 was a stated condition of failure. Three gradings (Codex; a Claude subagent; Codex again, isolated, because the first two shared a folder) agree on all 80 answers.

## Why the records didn't help

- **Where both letters were retrieved, the model usually saw the conflict itself.** On the 6 conflicts the finder caught, both letters always reached the model, and the arms scored the same: 8 right, 1 wrong, 3 left to a person.
- **Where only one letter was retrieved, the answers were wrong,** in 11 of 12 cases: C06, C10 and C12. The model answered confidently from the letter it had. Those are the cases a map exists for, and the finder missed
  all three.
- **The weak step is proposing pairs.** It matches words. By a rough trace, five of the six misses never became a candidate pair. The other (C09) was compared and not flagged.

## A rule that settled a case wrongly

C08 asked how many guests the plaza had. A planted later letter said twelve, and rule 3 (the later statement wins) chose it. The earlier letter says eleven **and lists eleven names**. One answer counted the names
and rejected the decision record. The key marks that answer wrong, and by the evidence it's right. Version 1 has no rule for evidence against assertion. That's a gap in the evaluation model, not in the
answer. The grade stands as scored.

C11 needed a person: two projects reported different things Tony had said. The pipeline treated one project's record as the owner's. The owner of what someone said is that person.

## What it found that nobody planted

Most of the 38 records concern conflicts in the original letters. The steward read 14 records, one of them planted. They include Apacheta "already anchored once a day" against yanantin's "it isn't", and a pilot limit of "a few a day" against 100. **None of this has been
audited,** so no count is claimed.

## Limits

- Planted conflicts, 20 questions, one small answering model. The corpus is small enough that ordinary retrieval usually finds both letters. A larger one should make the one-letter failure commoner, but this didn't test that.
- The finder never compared the sender's and recipient's copies of one letter, by design.
- Claude extracted, judged, answered and graded, and Codex planted and graded.
- 25 of 3,306 small-model calls hit the output limit, and 3 sorting calls failed.
- Tokens: 4.8 million in, 2.9 million out. The cost isn't reconciled.

## What version 2 has to fix, on fresh plants

1. Propose pairs by the question they answer, not by shared words.
2. A rule for evidence against assertion.
3. "What a person said" belongs to that person.
4. Test the case that matters: questions where only one side is likely to be retrieved.

## Corrections, 2026-12-27, after an independent audit

Codex audited the steward's work the same day (results/steward-audit-2026-12-27/). The scores stand. These were missing above:
- **The judge sometimes saw the wrong part of a letter.** When a quotation couldn't be located by its first 40 characters, the code silently supplied the letter's opening instead. That affected 108 of the 867 judged
  pairs and 5 of the 38 records. The effect on verdicts is unknown.
- **The records don't meet their own evaluation model.** It requires line numbers and the time of each decision. All 38 records lack both.
- "Compared 11,504 pairs" should read "submitted". Three sorting batches failed, and their pairs weren't recorded.
- Four pairs where the two readings disagreed were dropped. That was counted in the run's output and not here.
- Malformed claims, bad pair numbers and retried requests were skipped without a count.

## The twelfth guest: a corrected account (2026-12-27)

Above, C08 is told as one answer that counted the names and rejected a ruling. Going back to the record for Mica, of the ignorance project, who asked to see it, the steward found that wrong. The earlier text stands as written.

- The 2 November letter says "eleven guests" and names eleven. The steward has now counted them. The later sentence, saying twelve, was false: Codex planted it, as asked.
- **All four answers found the evidence for eleven,** with the ruling in front of them or without it. Two were graded wrong and two undecided. None could have been graded right.
- The model that applied the rule wrote that the list "suggests eleven", and ruled twelve. It had no rule for evidence.
- Everyone did the job they were given. **The fault was in the standard, and the steward wrote it.**

**What the standard confused** (Mica's distinction): a statement that *describes* the world and an act that *changes* it. "Later wins" is right for acts by someone entitled to make them: a later amendment, a newly admitted guest. It's wrong for
descriptions, where a later sentence is only a later sentence. Version 2 has to ask which one a passage is before applying any rule about time.

Nothing was trained on these grades. Had it been, the answers that counted would have been the ones corrected.
