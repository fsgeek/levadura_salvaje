# APR twins: 12 CFR 226 (the Federal Reserve Board's copy) vs 12 CFR 1026 (the CFPB's copy)

Exploratory first step of a pilot. Nothing is scored and no predictions were made.

**Result: no substantive differences in the APR rules.** §226.22 and §1026.22 set the same
tolerances under the same conditions, and Appendix J is the same text with the same equations and
worked examples. The one rule-level change in §1026.22 swaps a cross-reference: the CFPB's copy also
points to the Closing Disclosure's finance-charge tolerance (§1026.38(o)(2)). That tolerance is the
same $100 test as §226.18(d)(1), so no loan gets a different answer. Per the brief, no models
were written (step 3 skipped).

## What was fetched

eCFR point-in-time reader (`src/levadura_salvaje/ecfr.py`, `section_xml`) at **2026-12-08**, which
was title 12's `up_to_date_as_of` (latest amended 2026-12-04). Raw XML is in `texts/`, with plain text
(`ecfr.text`) beside each file. Hashes are in `texts/SHA256SUMS`.

| file | sha256 (first 16) | role |
|---|---|---|
| 226.22.xml / 1026.22.xml | d38a74e0bf2627b4 / ed61b93aa82d23aa | determination of APR, tolerances |
| 226.appJ.xml / 1026.appJ.xml | 9177028ae64eb87b / 01319f3ad7bc34cc | Appendix J (text part only, see below) |
| 226.4.xml / 1026.4.xml | 78fdfc2e8b2806653 / ea5d589cbd635fb3 | finance charge |
| 226.18, 1026.18, 1026.38, 226.23, 1026.23 | see SHA256SUMS | targets of the §22(a)(4)–(5) cross-references |

Appendix J came from `.../full/2026-12-08/title-12.xml?part=P&appendix=Appendix%20J%20to%20Part%20P`.
`section_xml` handles sections only, so the appendix fetch was done by hand.

**A limit of the eCFR XML, found here:** Appendix J's general equation (b)(8), its symbols (b)(7),
and all the worked examples in (c)–(d) are not text. They are ten `<img>` page scans per copy
(`ec27se91.038–047` for 226 and `er22de11.062–071` for 1026). The image URLs on ecfr.gov redirect to
the Federal Register's bot-block page. I got the same images from govinfo's annual edition (CFR
2025-01-01): `texts/govinfo-2025/*.pdf`, which have the same graphic IDs (`<GID>EC27SE91.038`…,
`ER22DE11.062`…). I compared them by OCR (`*.ocr.txt`) and by eye on the (b)(7) page. Both are scans
of the same 1981 typescript, so the CFPB re-filed the Board's page images in 2011. The OCR diff
was noise only, and every example APR read cleanly from both copies matched (9.69, 10.34, 8.97,
14.96, 10.08, 10.50, 12.22, 10.90, 7.30, 11.45, 8.80, 11.36, 10.22, 9.80, 10.25, 32.04%; where one OCR
failed, the other copy's value was checked against the page image). I did not inspect all twenty pages by eye, and that is the
residual gap.

## (a) Editorial differences (do not change any computed APR or accuracy finding)

§226.22 vs §1026.22 (word diff with 226↔1026 normalized):
- Agency: "notifies the **Board** in writing" → "notifies the **Bureau** in writing"; "Annual Percentage
  Rate Tables produced by the **Board**" → "**Bureau**".
- "a violation of this **regulation**" → "this **part**"; "appendix J to this **regulation**" → "to this
  **part**"; "appendix **J,**" → "appendix **J to this part,**".
- Footnotes became body text. The Board keeps footnotes 45d (calculation-tool error safe harbor)
  and 46 (definition of "irregular transaction"). The CFPB moves both into the paragraphs as
  (a)(1)(i)–(ii) and the second sentence of (a)(3). Same words except "(1)/(2) upon" → "(i)/(ii) Upon"
  and "For purposes of paragraph (a)(3) of this section," → "For purposes of this paragraph (a)(3),".
- Source notes: 46 FR 20892 (1981) … 61 FR 49246 (1996) vs 76 FR 79772 (2011), 78 FR 80112 (2013),
  80 FR 80229 (2015).

Appendix J (text part): "open end" → "open-end"; "(b) (3)" → "(b)(3)"; heading capitalization
"Unit-period(s)" → "Unit-Period(s)"; the Board's trailing source note
"[Reg. Z, 46 FR 20892 … 46 FR 29246, June 1, 1981]" is dropped. The images are identical in content (see above).

## (b) Differences that change the rule text but not any outcome

**§22(a)(4)(ii)(A) and (a)(5): the mortgage APR tolerances.**
- Board: "the disclosed finance charge would be considered accurate under § 226.18(d)(1);" and
  "considered accurate under § 226.18(d)(1) or § 226.23(g) or (h)".
- CFPB: "the disclosed finance charge would be considered accurate under § 1026.18(d)(1) **or
  § 1026.38(o)(2), as applicable**;" and the same insertion in (a)(5). (From 78 FR 80112, TRID 2013.)

Why the outcome doesn't change: §1026.18 now applies to "each transaction other than a mortgage
transaction subject to § 1026.19(e) and (f)". TRID loans disclose their finance charge on the Closing
Disclosure instead, so the CFPB had to add the route. §1026.38(o)(2) uses the same test, word for word,
as §226.18(d)(1)/§1026.18(d)(1): accurate if "(i) Is understated by no more than $100; or (ii) Is
greater than the amount required to be disclosed." The rescission tolerances §226.23(g) and
§1026.23(g) (½ of 1% of face or $100; 1% for no-new-money refinancing) also match. The only change is
§1026.23(g)(1)(ii), which adds a total-of-payments test for TRID loans that the §22 cross-reference
does not reach. All of these are identical in both copies: the 1/8-point general tolerance, the
1/4-point irregular-transaction tolerance, the definition of an irregular transaction, (a)(5)'s
"closer to the actual" rule, the 480-monthly/104-weekly scope of the tables, the 60-month add-on
rule, and the 8% median-balance rule.

## Finance charge (§226.4 vs §1026.4): different, but outside closed-end APR

Substantive additions appear only in the CFPB's copy (81 FR 84369, 2016 prepaid rule; 89 FR 106837,
2024 overdraft rule):
- 4(b)(2) carve-out "(except a prepaid account as defined in § 1026.61 or a covered asset account as
  that term is defined in § 1026.62)";
- new 4(b)(11) (fees on covered separate credit features of hybrid prepaid-credit cards, and excess
  fees on the prepaid asset feature) and 4(b)(12) (charges on the separate credit account required
  by §1026.62(c), and excess charges on a covered asset account, with a list of charges that are not
  "comparable");
- 4(c)(3) "does not apply to credit offered in connection with a prepaid account … [or] above
  breakeven overdraft credit"; 4(c)(4) does not apply to a fee to take part in a covered separate
  credit feature.
- Editorial: the Board's "[Reserved]" footnotes 5 and 6 are dropped.

These change what counts as a finance charge for prepaid-card credit and overdraft credit. Both are
open-end products, and open-end APRs come from §1026.14, not from §22 or Appendix J. So under the
current text they do not change a closed-end APR. I did not test whether either credit feature
could be structured as closed-end credit. If it could, these additions would change the APR.

Side observation, not verified: I understand the 2024 overdraft rule (89 FR 106837) was disapproved under the
Congressional Review Act in 2025. The eCFR of 2026-12-08 still prints §1026.62 and the 4(b)(12)
text, with no editorial note. A Federal Register search did not turn up a removal document. If the
disapproval is real, this is the eCFR showing text that has no legal force, which is a "dead by
meaning at a live address" case worth a separate check.

## Re-check

```
uv run python -c "from levadura_salvaje import ecfr; [print(s, ecfr.section_xml('2026-12-08', s)[1]) for s in ['226.22','1026.22','226.4','1026.4']]"
sha256sum -c results/apr-twins/texts/SHA256SUMS   # run from results/apr-twins/texts
```
