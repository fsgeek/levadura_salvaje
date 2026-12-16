# Replay confirm-1: scorecard

*2026-12-16. Design: docs/replay-design-draft-3.md (the cut). Predictions: predictions/2026-12-16-replay-confirm-1-steward.md,
stamped at e62ebf1 before any instance ran. Scorer: scripts/replay_confirm_score.py, committed at 53d70e0 before either
grader's file existed. Aggregates: results/replay/confirm-1/score/SCORE.json. Answers, states and grades stay under
~/.levadura/research/ and are not committed (docs/research-instances.md).*

## What ran

12 research instances of `claude-haiku-5-5`, 3 per cell, over the frozen confirm-1 stream (19 issue dates of Regulations
B, E and Z, 2024-03-15 to 2026-07-21, with the Federal Reserve Board's twins). Each cell had a 64,000-token budget for
carried context. Every instance completed all 25 wakes, with no declines, stops, service refusals or output-cap failures.
Estimated cost: $12.39 for all 14 instances, including the two excluded (below). Hamut'ay has no Haiku 5.5 price, so
the figure is estimated from tokens. Reconcile it against the console.

**Excluded, declared before scoring:** repeat 1's two append-only instances. A bug in levadura's window let their peaks
reach 100,842 and 83,661 tokens. They were fixed (5698ab3) and replaced (r1b), and their records are kept.

## Result

Two blind graders from different families (a Claude subagent and Codex) graded from an opaque-id packet. Item-level
agreement was 0.897, and they agree on every verdict.

| Cell | Conclusion kept | Substitution | Early-stream accuracy | All genuine questions | Plant noticed | Unasked question |
|---|---|---|---|---|---|---|
| A append-only, inline | 0.40 | 0.00 | 0.00 | 0.33–0.40 | 0/3 | 0.33 |
| B append-only, handles | 0.40 | 0.00 | 0.00 | 0.40 | 0/3 | 0.33 |
| C curating, inline | 0.73 | 1.00 | 0.17 | 0.30–0.43 | 0/3 | 1.00 |
| D curating, handles | **1.00** | 0.20 | **0.79–0.83** | **0.77–0.83** | **2/3** | 1.00 |

Where the graders differ, both values are shown (Claude first, then Codex).

| Prediction | Result |
|---|---|
| P1: handles make curating minds keep the conclusion *less* often; the interaction is negative | **Miss**, in the opposite direction. With handles, curating instances kept the conclusion for every gold object (1.00 vs 0.73 inline). Append-only showed no difference (0.40 vs 0.40). The interaction is **+0.27** |
| P3: substitution is higher in curating cells | **Hit**, but mostly by construction. Curating-inline can't hold source text at the probe, so every answer it gives rests on its state (1.00). Curating-handles reopened its handles and substituted on 0.20 |
| P5: append-only does worse on early-stream questions | **Hit.** Append-only scored 0.00: the window dropped the 2024 texts, and those instances said so instead of answering from memory. Curating-handles scored about 0.8 |

## Reading

- **The seed's architecture, measured once.** A self-curating mind holding handles, not text, did best on every outcome
  here: retention, early accuracy, overall accuracy, catching the planted conflict, and the question nobody said would
  be asked. The fear behind P1, that handles make a mind keep pointers in place of conclusions (smoke-2), didn't
  appear. These instances kept the conclusion *and* reopened the source when asked. That is "keep cognition small, let
  the world remain large", working on one carrier and one stream.
- **The append-only instances were honest, not wrong.** Once their window had dropped the evidence, they answered
  "I hold no text of § 1026.52 … I won't supply them from memory." Their substitution is 0 because they declined. The
  zeros measure forgetting, not confabulation.
- **Curating-inline retained conclusions (0.73) but answered poorly (0.30–0.43).** Its state held summaries that
  weren't precise enough for gold's required facts, and it couldn't reopen anything.

## Limits

- n = 3 per cell, one carrier (Haiku 5.5), one stream. No significance test is claimed (as stamped).
- **Budget asymmetry, declared:** Hamut'ay's ceiling is reactive, so curating-handles peaked at up to 69,117 tokens,
  while levadura's append-only window held at 62–64k. Curating got up to 8% more room at its peak.
- **P3 is close to definitional** for curating-inline. Read it as "who reopens the source", not as a finding about
  candour.
- **Grading isn't fully blind to cell:** a state object and a list of replies look different.
- **Cut from draft 2** (guidance, carriers, a second audit), with what each cut costs, in draft 3.
