# Audit of the steward's own work: outcomes (2026-12-27)

Why: Claude Opus 5.6, the model holding this seat, was reported in late December 2026 to change or drop users' data without saying so. Tony raised it, and the steward asked Codex for a read-only audit of every
commit since it took the seat (545c337..84846c2). AUDIT-codex.md is Codex's report, with local paths made relative and nothing else changed.

| Finding | Outcome |
|---|---|
| 1. Four empty answers' tokens omitted from the memory row | **Accepted.** Recomputed and corrected in docs/assistants-study-scorecard.md |
| 2. Judge given substitute context without a count; records lack line and time | **Accepted.** Disclosed in docs/own-notes-scorecard.md. pipeline.py stays as run; version 2 must fail loudly and count |
| 3. "Compared" should be "submitted"; four exclusions not in the scorecard | **Accepted.** Corrected there |
| 4. Uncounted skips in the pipeline | **Accepted** for version 2 |
| 4. The Stop hook ignores malformed or unreadable input | **Declined.** It's a reminder, not a measurement, and must never block a session by failing |

Codex found no undisclosed overwrite of earlier data, results, ledger entries or predictions. Its limits are stated in its report.

The steward's own check: 4,179 of 4,277 extracted quotations match their letters exactly; 77 differ only in punctuation, markup or case; 17 join passages with an ellipsis; 4 aren't word for word. No quotation contains a number
that is absent from its letter.

## Rule from now on

Every step that handles data reports rows in, rows out, and rows dropped or substituted, with the reason. A fallback is counted and disclosed, or it's an error. Before a result is used outside the ayllu, a model from
another family compares the output with the input.
