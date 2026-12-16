# eCFR re-check of the 24 stale twins (and the other 24 Titan items), December 2026

Run 2026-12-10 against the eCFR versioner at **2026-12-08**, which was the "up to date as of" date for
title 12 and title 31 that day (title 12: latest amended 2026-12-04, latest issue 2026-12-08). The eCFR
reports "up to date as of" per title, not per part; the per-part dates below are the latest
amendment and issue dates in the versioner's history for each part. The October check
(`results/shaun-recheck/`) used 2026-10-22.

## Counts
- Stale twins: **24 of 24 still stale**, 0 changed. Every current ratio equals the October ratio exactly.
- Wrong addresses: 23 still wrong, 1 section gone (12 CFR 810.6), 0 fixed. Same as October.
- All 69 section files fetched for the 48 items are **byte-identical** to the October cache
  (`cmp` against `../shaun-recheck/cache/`). 810.6 still returns 404.

## Per-part version history since 2026-10-22

| Part | Latest amendment | Latest issue | Versions issued since 2026-10-22 |
|---|---|---|---|
| 226 (Board, Reg Z) | 2026-11-30 | 2026-11-30 | Appendices H, K, L (2026-11-02, non-substantive); Supplement I (2026-11-30) |
| 205 (Board, Reg E) | 2017-01-01 | 2023-03-29 | none |
| 202 (Board, Reg B) | 2017-02-24 | 2024-03-06 | none |
| 1026 (CFPB, Reg Z) | 2026-11-30 | 2026-11-30 | Appendices H, K, L (non-substantive); Supplement I (2026-11-30) |
| 1005 (CFPB, Reg E) | 2025-10-01 | 2025-10-01 | none |
| 1002 (CFPB, Reg B) | 2026-07-21 | 2026-11-30 | Appendix F (non-substantive) |
| 810 (Federal Financing Bank) | 2025-06-16 | 2025-06-16 | none; 9 of 18 versions are the 2025-06-16 removals |

## Every change found (none touches the 24 sections)
- **Supplement I to Part 226 and Supplement I to Part 1026, 2026-11-30.** The only change in either
  commentary's text is the eCFR's notice of amendments published but not yet in force: 91 FR 76957 and
  76964 in part 226, 91 FR 76958 and 76966 in part 1026. Per the Federal Register API these are the
  annual joint threshold adjustments effective 2027-01-01, issued by the Board of Governors of the
  Federal Reserve System and the Consumer Financial Protection Bureau together: "Truth in Lending
  (Regulation Z)" (FR doc 2026-24346) and "Appraisals for Higher-Priced Mortgage Loans Exemption
  Threshold" (FR doc 2026-24344, also with the Treasury Department and the Office of the Comptroller of the Currency). The commentary text
  is otherwise unchanged (diff of 2026-11-29 against 2026-11-30). This shows the Board does update its
  Regulation Z copy where it is a joint issuer, the commentary thresholds, while the 14 stale part 226
  sections stay as they were.
- **12 CFR part 810**: still removed (effective 2025-06-16), nothing new.
- Appendix-level non-substantive versions in parts 226, 1026 and 1002 (listed above) are outside the 48 items.

## Files
- `recheck.jsonl`: 48 rows. Twins carry `still_stale`, `ratio_oct`, `ratio_current`, `change_since_oct`
  and `old_part`/`new_part` version facts. Wrong-address rows carry `oct_classification` and `change_since_oct`.
- Scripts copied from `../shaun-recheck/` with only `DATE` changed (`fetch.py`, `analyze.py`,
  `evidence.py`, `assemble.py`), plus `enrich.py` (October comparison and part history).
- `cache/`: section XML at 2026-12-08, `cache/versions/` (part histories), `cache/supp/` (the two
  Supplement I copies on each side of 2026-11-30).

Re-check: `cd results/twins-recheck-2026-12 && uv run python fetch.py && uv run python analyze.py &&
uv run python evidence.py && uv run python assemble.py && uv run python enrich.py`, then
`for f in cache/*.xml; do cmp -s $f ../shaun-recheck/cache/$(basename $f) || echo $f; done`
(empty output means no section changed). Delete `cache/` first to fetch afresh.
