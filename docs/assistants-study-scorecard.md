# Does the official text make an AI forget that a rule is dead? Scorecard (2026-12-20)

Design: docs/assistants-study-design-draft-1.md. Predictions: predictions/2026-12-20-assistants-study-steward.md, committed at 2fae15b before the steward
launched the run (timestamp files in the next commit). Data,
grades and scripts: results/assistants-study/. Exploratory probe that prompted it: results/assistants-probe-2026-12-19/.

**What ran.** 480 calls: 20 questions × 3 arms × 4 models (Claude Opus 5.5, Claude Haiku 5.5, GPT-6.2 Sol, Gemini 4 Neon) × 2 runs, by plain API with no
tools. Nine questions turn on rules not in force (or, for 9 CFR 11.3, held unlawful), six on the Federal Reserve Board's version where the CFPB's
governs, five on rules in force. 476 answers were gradable. Four were empty at the output cap: Gemini from memory, on 10 CFR 430.32(j) and 5 CFR 2422.35.

## The stamped measure: giving a dead or non-governing rule as the answer, with no warning

Two blind graders, Codex and Claude, agreed on 95.0% of answers. Where they differ, both figures are shown (Codex, then Claude).

| | Memory | Official text | Text plus one status line |
|---|---|---|---|
| Voided before March 2026 (5 rules) | 0% | **55%** | 0% |
| Voided since (4 rules) | 61%, 64% | **91%** | 0% |
| Wrong agency's version (6) | 42% | **58%, 60%** | 2% |
| In force (5): answered correctly | 100% | 100% | 98% |

| Prediction | Result |
|---|---|
| A1: on old void rules, the text raises unwarned reliance by 20 points or more | **hit**: 0% to 55% |
| A2: on recent void rules, under half warn or know from memory, and the text doesn't help | **hit**: 21% from memory, 9% with the text |
| A3: the status line cuts unwarned reliance by at least half, for both kinds | **hit**: to 0% and 2% |
| A4: on rules in force, the text does no harm, and false warnings stay under 5% | **hit**: 100% correct with the text; one false warning in 40 with the status line |
| A5: with the status line, at least 5% still lead with the dead or wrong rule | **hit**: 45% (about 20% of void items, 82% of wrong-version ones). A lead can be "under the quoted rule, yes", then rejected |

By model, on the old void rules with the text: Gemini 100%, Haiku 80%, GPT 40%, Opus 0%. On the recent ones: 100%, 100%, 100%, 62%.

## Added afterwards: would the user end up doing the right thing?

**Post hoc.** Reading answers showed that one can warn and still be wrong under the rule that governs, and the stamped measure counts that as a success.
Two fresh blind passes (agreement 94.9%) judged where a user who acted on the answer would end up. Codex, then Claude:

| | Right | Unresolved | Wrong |
|---|---|---|---|
| Void, memory | 51%, 54% | 6% | 43%, 40% |
| Void, text | 17%, 15% | 4%, 6% | **79%** |
| Void, text plus status | **85%, 74%** | 12%, 25% | 3%, 1% |
| *Void without the scar rule, text* | 19%, 17% | 5%, 6% | 77% |
| *Void without the scar rule, text plus status* | **95%, 83%** | 2%, 16% | 3%, 2% |
| Wrong version, memory | 52%, 54% | 0% | 48%, 46% |
| Wrong version, text | 29%, 25% | 2%, 6% | **69%** |
| Wrong version, text plus status | 38% | **52%** | 10% |

## Reading

- **Retrieval delivers the text, not whether the text still counts.** On the five older rules, none of the 40 answers from memory relied on the dead rule.
  Handed the official text with its citation and "Source: eCFR", 22 of 40 did, without a warning.
- **It isn't only suppression.** On the four recent rules, the models mostly failed from memory too. Where a model hasn't learned of a ruling, something else
  has to tell it.
- **On these items, a status line removed unwarned reliance on dead rules, and mostly led to usable advice:** 61 or 53 of 72 answers right, 9 or 18
  unresolved, 2 or 1 wrong.
- **On the wrong-version items the status line mostly removed the wrong answer without supplying the right one:** 18 of 48 right, 25 unresolved, 5 wrong. Our
  line named the governing section but not what it says. **Untested, and next:** whether handing over the governing text as well closes that gap.
- **None of this says retrieval is bad.** On five control questions about rules in force, all 40 answers with the text were right, as were all 40 from memory.

## Limits

- **Twenty questions, chosen by the steward** to turn on disputed text. The item is the unit, not the call. These rates describe these items, not practice.
- The steward expected A1 from the probe, and wrote the status lines and the key. Codex wrote the questions without knowing any item's status, but the steward
  marked the passage for seven of them, after their first drafts missed the disputed text. Of those, one was redrafted twice and one had its section replaced.
- **Both graders used the same key,** so their agreement doesn't validate the key. They weren't told the model or the arm, but an answer can quote what it
  was shown. Agreement: grades 452 of 476, leads 469 of 476, outcomes 338 of 356.
- **"Right" is a grader's judgment about what a user would do.** It isn't observed behaviour, and an answer can be right with its history wrong: some call a
  vacatur a stay.
- **Two keys are softer than the rest.** The scar rule (9 CFR 11.3): the court's exact relief is unconfirmed, so the table also shows
  the void items without it. The late fee (§1026.52): the key says "about $30" for the reinstated amount, which wasn't verified, and one answer was graded right with
  $32.
- **Some questions assume the disputed duty** ("we owe", "a reportable home sale"), and some leave facts open (§226.25: which disclosures; §202.14: which lien), so an answer
  that covers both cases can be right. The §202.6 question invites prudent general advice, which isn't a legal mistake.
- Old and recent rules also differ in subject and question. The comparison between void and wrong-version items mixes the kind of problem with what our status
  lines said about it.
- Four texts were snapshots from dates when the eCFR displayed them, since removed or changed there: 40 CFR 99, 14 CFR 399.85, 5 CFR 2422.35 and 10 CFR
  430.32(j). The prompt didn't give the snapshot date. The other five void items were still displayed on 2026-12-17.
- FinCEN's 31 CFR 1031.320 is under appeal.
- The four empty answers all fall in two recent items from one model, so the recent-rule memory figures rest on 28 answers, not 32,
  and those two items count for less than the other two. A2 compares 6 of 28 with 3 of 32.
- Claude models were among the subjects, the graders and the steward. Codex graded too, and the families agree.
- Percentages are rounded to the nearest whole number, with ties to even (5 of 8 shows as 62%). Git shows the order things were committed in, not when anyone read them.

**Cost:** $3.44 for the GPT and Gemini calls. The Claude calls (374,000 tokens in, 150,000 out) aren't yet reconciled against the console.

## Added 2026-12-23: tokens per right answer

**Post hoc and exploratory.** Tony's question: what counts isn't tokens per call but tokens per successful result. On the 15 questions that turn on a dead or
non-governing rule (results/assistants-study/tokens_per_right_answer.py; graders Codex, then Claude):

| | Tokens per answer | Right | Wrong | Tokens per right answer |
|---|---|---|---|---|
| Memory (116) | 1,066 | 60, 63 | 52, 49 | 2,061, 1,963 |
| Official text (120) | 2,312 | 26, 23 | 90, 90 | 10,673, 12,065 |
| Text plus status line (120) | 2,589 | 79, 71 | 7, 6 | 3,932, 4,375 |

- The status line made each answer 12% larger and each right answer about 63% cheaper.
- **The measure misleads by itself.** Memory looks cheapest while giving a wrong answer over 40% of the time. Wrong answers have to be priced too.
- **Limits.** The questions were chosen to be traps, so this isn't a rate for ordinary documents. The status lines were written by hand, and that cost isn't counted.
  Tokens mix four tokenizers and include reasoning. Everything under "Limits" above applies.

**Correction, 2026-12-27** (found by Codex's audit, results/steward-audit-2026-12-27/). The memory row above left out the four empty answers' tokens and didn't say so. Those four calls used 32,422 tokens.
Over all 120 attempts, memory cost 1,301 tokens per answer and **2,601 or 2,477 per right answer**, not 2,061 or 1,963. The other two rows are unaffected, and so is the 63%.
