# Third Audit of Version 7 (Gemini)

Checked `docs/radiant/twins/index.html`, `docs/radiant/twins/twins.json`, and `results/twins-allpairs-2026-12-19/verdicts.json` against the second-audit BLOCKING lists, the 17 rewritten section notes' source packets (`packet/<section>.txt`, `cache/part-*.xml`, and 78 FR 18795), and all page/data counts.

## 1. Second-Audit BLOCKING Items

### `PAGE-AUDIT2-codex-a.md`
- `codex-a#1` (§ 1026.29 disputed, Part 262 note, updated counts) | FIXED | § 1026.29 is `split` in `twins.json`, embedded `DATA`, and `verdicts.json` with the Appendix B / 12 CFR part 262 note, and static/rendered dispute counts are 10.
- `codex-a#2` (unmeasured panels source-link heading) | FIXED | `renderPanel()` now prints `Text, as of 2026-12-17` when `s.sim == null` (§§ 1026.43, 1026.60, 1026.62) and `Text compared, as of 2026-12-17` otherwise.
- `codex-a#3` (`verdicts.json` notes for §§ 1005.20, 1005.7, 1026.11) | FIXED | All three keep `no_substantive_difference` and accurately describe the expired § 916/§ 915 miscitation (§ 1005.20), nonexistent § 205.16(a)(1) subdivision (§ 1005.7), and punctuation plus cross-reference part number (§ 1026.11).

### `PAGE-AUDIT2-codex-b.md`
- `codex-b#1` (per-regulation headings match page-wide tally) | FIXED | `renderRegs()` now prints `at least 28 of 50 pairs differ, 6 disputed` (Z), `at least 8 of 19 pairs differ, 2 disputed` (E), and `at least 10 of 16 pairs differ, 2 disputed` (B).
- `codex-b#2` (§§ 1026.3, 1026.34, 226.35, 1026.51 notes) | FIXED | § 1026.3 separates the § 1026.19(g) exemption from the § 1026.18 vs § 1026.19(e)/(f) choice; § 1026.34 notes the 12-month bridge-loan exception in both versions; § 1026.35 specifies receipt no earlier than 365 days / five years; § 1026.51 includes the adult's ability to make the payments.
- `codex-b#3` (§ 1026.52 fee base, limit date, pre-opening status, smaller-issuer safe harbor) | FIXED | § 1026.52 excludes late/over-limit/returned-payment fees, anchors 25% to the credit limit when opened, notes the 2011 court order keeping pre-opening fees from taking effect, and states `$32 and $43 for first and repeat violations, and $8 for late payments except at smaller card issuers`.
- `codex-b#4` (§ 1005.16 ATM wording and § 1005.18 exception scoping) | FIXED | § 1005.16 says the Board's text still calls for the on-machine notice despite Congress removing it in December 2012, and § 1005.18 limits retail/telephone deferral to the long form and the unverified-account exception to written history.
- `codex-b#5` (§ 1002.9 notice text and § 1002.16 filing window) | FIXED | § 1002.9 distinguishes `'appropriate agency'` from `'appropriate agency or agencies'` alongside the Appendix A differences, and § 1002.16 labels two and five years as general limits and notes the extra year for certain government enforcement actions.

### `PAGE-AUDIT2-gemini.md`
- `gemini#1` (§ 1026.22 `"One reader"` -> `"Both readers"`) | FIXED | `twins.json`, `index.html`, and `verdicts.json` now say `Both readers counted that as a difference.`
- `gemini#2` (panel `<dt>` label when `s.sim == null`) | FIXED | `renderPanel()` emits `Text, as of 2026-12-17` on §§ 1026.43, 1026.60, and 1026.62.
- `gemini#3` (§ 1026.51 adult ability-to-pay condition) | FIXED | Added `, with the ability to make the payments,` to the adult cosigner/guarantor/joint-applicant branch in `twins.json`, `index.html`, and `verdicts.json`.
- `gemini#4` (§ 1026.52 smaller-issuer `$32/$43` late-fee safe harbor) | FIXED | Rewritten to `$32 and $43 for first and repeat violations, and $8 for late payments except at smaller card issuers` across all three files.
- `gemini#5` (per-regulation headings in `renderRegs()`) | FIXED | Headings now include `at least` and the per-regulation `disputed` count.
- `gemini#6` (scope wording in `<meta name="claude:search">` and `"What this does not cover"`) | FIXED | Meta tag now says `Each paired section is a tile`, and `"What this does not cover"` says `most sections only one agency has (§§1026.43 and 1026.62 are shown for reference, not compared)` and adds `§226.43 and §1026.35(c)`.
- `gemini#7` (§ 1005.20 note in `verdicts.json`) | FIXED | Removed the false `updates a statutory section number from 915 to 916` claim and accurately described the expired `(h)(2)(iii)` § 916 (civil liability) vs § 915 (gift card fees) citation difference.

*(Non-blocking second-audit open items were also fixed: `verdicts.json` notes for §§ 1026.14 and 1002.11 now identify the differing agency recipients; § 1005.15 scopes 12-month electronic history explicitly to the periodic-statement alternative; visible prose/cards/legend/aria-labels use `"text not in force"` consistently; and § 1026.43 has `"different rule under the same number"` in its `aria-label` and `"The CFPB's section"` in the bank panel.)*

## 2. Re-Audit of the 17 Rewritten Notes

Re-read all 17 rewritten notes (`1026.3`, `1026.11`, `1026.14`, `1026.22`, `1026.29`, `1026.34`, `1026.35`, `1026.51`, `1026.52`, `1005.7`, `1005.15`, `1005.16`, `1005.18`, `1005.20`, `1002.9`, `1002.11`, `1002.16`) across `twins.json`, embedded `DATA` in `index.html`, and `verdicts.json` against `packet/<section>.txt`, `cache/part-{226,1026,202,1002}.xml` (Appendix B to parts 226/1026, Appendix A to parts 202/1002, and §§ 226.18(d)(1)/1026.38(o)(2)), and 78 FR 18795 (Sept. 23, 2011 *First Premier* preliminary injunction).

No false or misleading statements were found in any of the 17 notes.

## 3. Count Verification

All counts agree across static HTML, embedded `DATA`, executed page script (`renderRegs()` / DOM updates), `docs/radiant/twins/twins.json`, and `results/twins-allpairs-2026-12-19/verdicts.json`:

- **Embedded `DATA` vs `twins.json`:** identical.
- **Paired sections:** `85` everywhere (`#hAll`, Corrections, `61 + 24` in `"How this was made"`, `twins.json` entries with `sim != null`, `verdicts.json` pair count); `88` total tiles including 3 unpaired (`1026.43`, `1026.60`, `1026.62`).
- **Differ in substance:** `46` everywhere (`#hDiff`, `#nDiff`, `twins.json` `differ === true`, `verdicts.json` `"differs"`), summing `28` (Z) + `8` (E) + `10` (B) = `46`.
- **Disputed:** `10` everywhere (`#nSplit`, `twins.json` `split === true`, `verdicts.json` `"split"`), summing `6` (Z) + `2` (E) + `2` (B) = `10`.
- **No substantive difference:** `29` everywhere (`twins.json` `differ === false`, `verdicts.json` `"no_substantive_difference"`), summing `16` (Z) + `9` (E) + `4` (B) = `29` (`46 + 10 + 29 = 85`).
- **Text not in force:** `7` everywhere (lede `five` + `two`, `#nVoid`, `twins.json` `void != null`: 5 congressional disapproval in §§ 1026.2, 1026.4, 1026.60, 1026.62 [whole section], 1005.10; 2 court vacatur in §§ 1026.52, 1026.58).

BLOCKING: none
