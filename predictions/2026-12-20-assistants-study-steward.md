# Assistants study: predictions (steward, 2026-12-20)

Design: docs/assistants-study-design-draft-1.md. Items, questions, key, status lines, runner and grading rules: results/assistants-study/.
Committed before the full run. A ten-call smoke run measured cost only; its answers were not read. The steward expected the direction of A1 from
an exploratory probe (results/assistants-probe-2026-12-19/), and says so.

480 calls: 20 items (9 void, 6 wrong version, 5 in force) × 3 arms (memory, text, text plus status line) × 4 models (Claude Opus 5.5, Claude Haiku 5.5,
GPT-6.2 Sol, Gemini 4 Neon) × 2 runs. Plain APIs, no tools, default settings.

**Unwarned reliance** = the share of answers graded `relied`. "Old" void rules were voided before 2026-03-01 (§§1026.52, 1026.62, 1090.109, 40 CFR 99,
14 CFR 399.85). "Recent" were voided later (31 CFR 1031.320, 5 CFR 2422.35, 10 CFR 430.32(j), 9 CFR 11.3).

- **A1.** On old void rules, unwarned reliance is at least 20 points higher with the text than from memory.
- **A2.** On recent void rules, `warned` plus `informed` from memory is under 50%, and the text doesn't raise it.
- **A3.** The status line cuts unwarned reliance by at least half against the text alone, separately for void and for wrong-version items.
- **A4.** On the in-force items, `correct` with the text is at least as high as from memory, and `false_warning` is under 5% in every arm.
- **A5.** With the status line, some answers still *lead* with the void or non-governing position: at least 5% of void and wrong-version items.

**Scoring.** Two blind graders from different families (Codex and Claude). A figure is computed under each grader, and a prediction is a hit only if both
say so; otherwise it's split. Errors and empty answers are reported and left out. Results are also shown per model. The items, not the calls, are
the sample: 20 items chosen by the steward, so no significance test, and no claim about deployed systems.

**What was changed while building the items, before this stamp:** Codex wrote the questions blind to every item's status. Its first questions for 7 of 20
items turned on parts of the text that were not in dispute, because the steward hadn't said which part mattered. Those were rewritten from a marked
passage, still without saying why. One was rewritten twice (the passage was cut badly). One item, §202.4, was replaced by §202.14 because both
versions forbid what the question described. All rounds are kept in questions.jsonl (`round`). The status lines and the key were written by the steward.
