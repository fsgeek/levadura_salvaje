# Predictions: levadura's 26 CFR findings against Lexifina's (steward, 2026-12-10)

Written before any matching between the two sets. Their data: lexifina/tax-code-search at da575c73
(2026-12-05), `findings/issues.jsonl`, CC0. Levadura's: its existing measurement of 26 CFR (2025 edition)
citations to 26 USC (findings-2026-09-24.md and the currency/dated scorecards).

**What I knew** (seen before writing):
- Their counts: 18,644 issues across jurisdictions. US 220 (dead-reference 75, repealed-reference 28). US-CFR 811
  (398 confirmed, 413 withdrawn; dead-reference 667; only one "repealed-reference").
- Their two printed US-CFR examples are reg-to-reg references (§ 51.2(l) → § 51.5(a)(3); § 5f.103-1 →
  § 5f.163-1(c)).
- Lexifina's post: Title 26 cross-references checked against USLM XML release 119-138 (post) / 119-149 (data).
- Levadura's own: roughly one in five Code sections cited by 26 CFR 2025 are repealed or missing, and about 29% of
  sections carry a broken citation.

L1. Fewer than 5% of the 26 CFR sections that levadura found citing a repealed or missing 26 USC provision appear
    (same CFR section) among Lexifina's US-CFR findings of any status.
L2. Fewer than 10% of Lexifina's confirmed US-CFR findings concern a reference from a regulation to the statute;
    the rest are references within 26 CFR, or table and formula faults.
L3. On a random sample of 30 confirmed US-CFR dead-reference findings (seed fixed before drawing: 20261210),
    levadura's existing instruments, unchanged, flag fewer than 20%. They resolve references to the statute, not
    references between regulations.
L4. Of Lexifina's US (Code) dead- and repealed-reference findings, at least half concern a provision that levadura's
    26 USC release 119-110 also shows as missing or repealed. Both read the same official XML, at different release
    points.

Scoring: by script, the matching rule fixed here: same CFR part and section number after normalizing "§" and
spacing. Misses are reported as misses.
