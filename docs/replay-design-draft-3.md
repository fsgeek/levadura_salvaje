# The eCFR replay, confirmatory design (draft 3: the cut)

*2026-12-16, by the steward who took the seat that day. Supersedes draft 2 for the confirmatory run. Draft 2 stays
unedited and still holds everything this draft doesn't change: the stream, the gold, the probes, the scoring rules
and Sol's audit. Nothing here is a prediction until it's committed under `predictions/` and stamped.*

## Why a cut

Tony (12-06): the replay is "on the cusp of becoming theater". Asked which part (12-16): "machinery, definitely.
Questions are fine, but instant iteration can become its own excuse for not making decisions." Draft 2 had grown to
10 cells × 3 carriers × 3 repeats (90 instances), three guidance levels, a prescribed-schema arm and a second audit.
The question it exists to answer needs four cells.

## The design, all of it

- **The question:** draft 2's. Does giving a self-curating mind evidence handles, instead of the evidence itself,
  change what it keeps? And does that differ from a mind whose conversation simply carries forward? The claim is the
  interaction (D − C) − (B − A).
- **Cells:** memory (curating, append-only) × evidence (handles, inline). Neutral guidance only.
- **Carrier:** `claude-haiku-5-5` on levadura's Anthropic workspace, at its default thinking. One carrier, so a
  result holds for that carrier and is reported that way.
- **Repeats:** 3 per cell, 12 instances.
- **Budget:** 64,000 tokens of carried context in every cell (`--context-limit 64000`). Curating: Hamut'ay's
  ceiling (hamutay 24035dd). Append-only: levadura's sliding window, dropping whole exchanges oldest-first (beb8e0f).
  Each mechanism estimates from the provider's reported prompt size, with no tokenizer. Every wake logs
  `peak_prompt_tokens`.
- **Stream, gold, probes, planted text, sealed unasked question:** unchanged from draft 2 (confirm-1, gold v2,
  unasked sha256 `8517da69…`).
- **Command, per cell and repeat:** `uv run --with-editable ../hamutay python scripts/replay_investigator.py
  confirm-1 --arm ARM --guidance neutral --gold-probes --metadata off --planted --provider anthropic --model
  claude-haiku-5-5 --context-limit 64000 --home-run confirm-1-rN`.
- **Cost ceiling:** $20 for the 12. The estimate is about $5–12, from smoke-3's estimated Haiku 5.5 rates. Reconcile
  against the workspace console afterwards.

## What is cut, and what each cut costs

| Cut | Cost to what the result can say |
|---|---|
| Taught and prescribed guidance (draft 2 P2, P6, P7) | Nothing about whether instruction fixes pointer-only keeping, or about the compaction paper's schema |
| Haiku 4.5 and the non-Claude carrier | No claim beyond one carrier; nothing about generation (P4) |
| Sol's second audit | The prompts changed only by deletion: the guidance text is gone, and the debrief now describes four conditions. The first audit's 16 findings all still apply and stay fixed. Declared, not hidden |

## Draft 2's open items, closed

1. **The budget:** done, both arms (above). Until 12-16 the append-only window existed only in its constitution's
   text. Fixed, with tests.
2. **The early exits:** decline at birth, stop mid-run and service refusal each end in the debrief, and the debrief
   names the plant (stub-run tests, 821ce33). A crash that isn't a refusal still ends without a debrief. That is
   declared as a limit.
3. **Evidence parity:** checked. Every text the six gold questions rest on reaches the inline cells with the needed facts
   (results/replay/confirm-1/parity/REPORT.md; an independent Claude reader compared each delivered text with the gold
   readers' full texts; the steward spot-checked two). Only one needed text is cut at all (1026.58, for C1), and its
   elided part is elsewhere in the section. Parity is about delivery only: whether the facts are still held at the
   end depends on what each instance kept, which is what the run measures.
4. **The non-Claude carrier:** cut.
5. **Sol's second audit:** cut (above).
6. **Stamp:** the predictions file names this draft's commit.

## Predictions (to stamp)

Draft 2's P1, P3 and P5, restated for one carrier:

- **P1 (the claim).** Curating instances keep the conclusion less often with handles than with inline evidence.
  In append-only, handles make no such difference. The interaction on curation is negative.
- **P3.** Substitution (a claim whose support ends in the instance's own state, not in text present in its
  context) is higher in the curating cells than in the append-only cells.
- **P5.** Under the shared 64k budget, append-only accuracy on the early-stream questions falls below the curating
  cells'. Early-stream means the end-of-run answers to S2, B3 and C1 (evidence delivered at 2024-05-14, the 2nd date)
  and B1 (2024-09-19, the 7th).

With n = 3 per cell, a "hit" means the direction holds in the cell means. No significance test is claimed.

## Addendum, 2026-12-16, after repeat 1 (written before any scoring; no reply has been read)

- **An apparatus bug, found in repeat 1's metadata.** The append-only window (beb8e0f) estimated the prompt from the
  previous request and left out the message just appended, so a ~25k-token date message got through unchecked.
  Append-only peaks reached 100,842 (handles) and 83,661 (inline) tokens under a 64,000 limit. Fixed: the estimate
  now covers everything about to be sent, at the last measured tokens-per-character rate, with a regression test.
- **Decision:** repeat 1's two append-only instances are excluded from scoring and replaced by a run of those two
  cells on the fixed harness (`--home-run confirm-1-r1b`). Their records stay in the archive as made. The exclusion
  rests on the apparatus (peak above the limit), not on anything they answered.
- **Declared, not fixed:** the curating arm's peak was 66,867 in repeat 1 (55,895 inline). Hamut'ay's ceiling is
  reactive: it withdraws perception tools after a request passes the limit. Each cell's peak is reported beside its
  results.
