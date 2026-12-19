# Second Audit of Version 7 (Gemini)

Audited `docs/radiant/twins/index.html` and `docs/radiant/twins/twins.json` (verified identical to the embedded `DATA` in `index.html`), plus linked `results/twins-allpairs-2026-12-19/verdicts.json`, against all 104 findings in the four first-audit files and against all 55 notes' source packets in `results/twins-allpairs-2026-12-19/packet/`.

## Part 1: First-Audit Findings Status

### `PAGE-AUDIT-codex-notes.md` (33 findings)

codex-notes#1 | RESOLVED | § 1026.2 note now says CFPB includes hybrid prepaid-credit cards in `'credit card'` and `"identifies the SOFR-based replacement for certain LIBOR indexes"`, without implying CFPB selected the benchmark.
codex-notes#2 | RESOLVED | § 1026.3 note now states the disclosure-choice condition (`"giving either compliant § 1026.18 disclosures or compliant § 1026.19(e) and (f) disclosures"`).
codex-notes#3 | RESOLVED | § 1026.7 note now identifies the missing `(iv)` and `(v)` as `"a gap in the codified text, not a different rule"`.
codex-notes#4 | RESOLVED | § 1026.9 note now notes that the Board's 2010 rule contained the missing workout conditions and identifies the eCFR cutoffs as `"a gap in the codified text, not a different rule"`.
codex-notes#5 | RESOLVED | § 1026.17 note now distinguishes `"the integrated mortgage disclosures (§ 1026.19(e) and (f)) and the information booklet (§ 1026.19(g))"`.
codex-notes#6 | RESOLVED | § 1026.19 note now specifies `"dwelling-secured mortgages covered by RESPA, other than home equity lines, with a separate timeshare paragraph (a)(5)"`.
codex-notes#7 | RESOLVED | § 1026.20 note now measures 210 to 240 days `"before the first adjusted payment, or at consummation if that payment is due within 210 days"`.
codex-notes#8 | RESOLVED | § 1026.20 note now states `"(generally 60 to 120 days before, with shorter periods for some loans)"`, accurately encompassing the early first-adjustment exception without misstating it.
codex-notes#9 | RESOLVED | § 1026.25 note now specifies `"five years after consummation for completed Closing Disclosures and related documents"`.
codex-notes#10 | RESOLVED | § 1026.25 note now says `"only the general rule, two years, which agencies may lengthen"` (omitting the advertising carve-out is a summary omission).
codex-notes#11 | RESOLVED | § 1026.32 note now gives both CFPB points-and-fees tiers (`"5 percent for larger loans and the lesser of 8 percent or a dollar figure for smaller ones"`) and states `"The dollar figures are adjusted yearly"`.
codex-notes#12 | RESOLVED | § 1026.32 note now specifies `"the greater of 8 percent or a dollar figure"` and `"The dollar figures are adjusted yearly"`.
codex-notes#13 | RESOLVED | § 1026.32 note now begins `"Both versions cover loans secured by the consumer's principal dwelling"` before stating CFPB includes purchase loans and open-end credit.
codex-notes#14 | RESOLVED | § 1026.34 note now says the Board version `"requires verified repayment ability, and presumes compliance when a creditor meets stated conditions, including using the largest payment in the first seven years"`.
codex-notes#15 | RESOLVED | § 1026.34 note now limits the open-end/closed-end split to `"its repayment-ability rule here"` and states the counseling and fee rules apply `"For high-cost mortgages generally"`.
codex-notes#16 | RESOLVED | § 1026.35 note now says `"no earlier than five years after consummation and only if conditions on loan balance and payment status are met"`.
codex-notes#17 | RESOLVED | § 1026.36 note now says `"a limit of seven business days, with exceptions, for payoff statements"` and `"The Board version requires payoff balances within a reasonable time and lacks the rest"`.
codex-notes#18 | RESOLVED | § 1026.39 note now limits the partial payment policy statement `"for closed-end loans other than reverse mortgages"`.
codex-notes#19 | RESOLVED | § 1026.42 note now specifies `"secured by a consumer's principal dwelling"` and `"excludes financial institutions as defined in 12 U.S.C. 3350(7), such as banks, and certain subsidiaries"`.
codex-notes#20 | NOT RESOLVED | § 1026.51 note added `"agrees in writing to be liable for the debt"` for the adult cosigner/guarantor/joint applicant in `(b)(2)(i)(B)` but still omits the mandatory ability-to-pay condition (`"consistent with paragraph (b)(1)(ii)"`), making written agreement alone sound sufficient.
codex-notes#21 | RESOLVED | § 1026.52 note now limits the first-year cap expressly to `"Paragraph (a) caps required fees at 25 percent of the credit limit"` before addressing penalty fees in `(b)`.
codex-notes#22 | DECLINED-OK | § 1026.52 note does not mention the 2011 preliminary injunction, but now says `"The Board's text counts fees charged before account opening"`, and the page declares it did not search for every rule out of force.
codex-notes#23 | RESOLVED | § 1026.52 note now describes `"the Board's text has $25 and $35 safe harbors, subject to yearly adjustment"`.
codex-notes#24 | RESOLVED | § 1026.58 note now says `"an expired suspension of four quarterly submissions in 2015 and 2016"`, avoiding the inaccurate `"due April 2015 through January 2016"` wording.
codex-notes#25 | RESOLVED | § 1026.59 note now specifies `"a replacement formula that meets stated conditions and matches the earlier LIBOR-based formula"`.
codex-notes#26 | RESOLVED | § 1005.2 note now says `"Both versions define 'account' to include checking, savings and other consumer asset accounts, and payroll card accounts"` before noting CFPB adds prepaid accounts.
codex-notes#27 | RESOLVED | § 1005.15 note now explains both versions offer histories as alternatives to periodic statements and that the Board alternative includes balance access by telephone and at a terminal plus a 60-day written history on request.
codex-notes#28 | RESOLVED | § 1005.16 note now adds `", after Congress removed the on-machine requirement from the statute"`, and the dealer note states that later statutory amendments control over older regulatory text.
codex-notes#29 | RESOLVED | § 1005.18 note now qualifies pre-acquisition disclosures as `"(usually before the consumer acquires the account, with exceptions for retail and telephone sales)"`.
codex-notes#30 | RESOLVED | § 1005.18 note now identifies both the Board's 60-day histories and the CFPB's `"at least 12 months of electronic history and 24 months of written history on request, with an exception for certain unverified accounts"` as alternatives to periodic statements.
codex-notes#31 | RESOLVED | § 1002.4 note now says `"from making or pursuing an application"`.
codex-notes#32 | RESOLVED | § 1002.14 note now says `"developed in connection with an application for credit to be secured by a first lien on a dwelling"`.
codex-notes#33 | RESOLVED | § 1002.16 note now identifies five years as `"the period now in the statute"` (omitting the one-year post-enforcement exception is a summary omission).

### `PAGE-AUDIT-codex-verdicts.md` (8 findings)

codex-verdicts#1 | RESOLVED | § 1002.9 was moved to `split` (`"our readers or auditors disagreed"`) per editors' policy, with a note explaining the Appendix A difference.
codex-verdicts#2 | DECLINED-OK | § 1026.14 remains `no_substantive_difference` under the editors' declared policy excluding differences only in which agency is named (`Board` vs `Bureau`).
codex-verdicts#3 | DECLINED-OK | § 1026.29 remains `no_substantive_difference` under the editors' declared policies excluding agency-name-only differences (`Board` vs `Bureau`) and appendices (where Part 262 appears).
codex-verdicts#4 | DECLINED-OK | § 1002.11 remains `no_substantive_difference` under the editors' declared policy excluding differences only in which agency is named (`Board` vs `Bureau`).
codex-verdicts#5 | RESOLVED | § 1005.13 was moved to `split` per editors' policy, with a note explaining Appendix B vs § 918 and the different litigation-hold statutory citations.
codex-verdicts#6 | RESOLVED | § 1026.46 was moved to `split` per editors' policy, with a note explaining the missing `'or'` in `(b)(5)(iii)`.
codex-verdicts#7 | RESOLVED | § 1026.48 was moved to `split` per editors' policy, with a note explaining the `§ 228.47(b)` miscitation in `(c)(3)` and `(c)(4)`.
codex-verdicts#8 | DECLINED-OK | § 1005.20 remains `no_substantive_difference` with no note displayed on the page, which is accurate because `(h)(2)` expired Jan. 31, 2013 (the inaccurate `verdicts.json` note is tracked under `gemini#6`).

### `PAGE-AUDIT-codex-prose.md` (23 findings)

codex-prose#1 | RESOLVED | Bank view on § 1026.35 now says `"generally governs"` and adds a dedicated `"Appraisals for higher-priced mortgages"` callout routing State member banks and other Board-supervised creditors to § 226.43.
codex-prose#2 | RESOLVED | Dealer view no longer asserts unconditional Board governance; it says `"The Board's version. It governs a motor vehicle dealer only for the business §1029 excludes from the CFPB's rules"` and warns in `Note for dealers` that §1029(b) leaves mortgages under CFPB rules.
codex-prose#3 | RESOLVED | Dealer note now explicitly names `"financing or leasing offered directly to consumers when the contracts are not routinely assigned to an unaffiliated third party"`, drops the unqualified credit-card example, and specifies `"financial products unrelated to vehicles"`.
codex-prose#4 | RESOLVED | For unpaired tiles in dealer view, § 1026.62 now says `"Not in force for anyone."`, § 1026.43 says `"The CFPB's section. Whether it reaches a dealer depends on the activity (§1029(b))."`, and § 1026.60 now routes to § 226.5a.
codex-prose#5 | RESOLVED | Fixed `other=dealer&&s.board?s.cfpb:s.board`, removing the dealer-view self-comparison, bogus verdict, and duplicate eCFR link on §§ 1026.43, 1026.60 and 1026.62.
codex-prose#6 | RESOLVED | § 1026.60 now sets `"board":"226.5a"`, links § 226.5a, and states `"The same subject has different numbers in the two versions: § 226.5a (Board) and § 1026.60 (CFPB). Their texts were not compared."`
codex-prose#7 | RESOLVED | § 1026.62 now sets `"whole_section":true`, says `"Not in force for anyone."` and `"the whole section..."`, and the Dec. 11 and Dec. 19 corrections distinguish § 1026.62 from the four partially amended sections.
codex-prose#8 | RESOLVED | The 3rd figure card now reads `"7 CFPB sections displaying amendments not in force, from two rules: one disapproved by Congress, one vacated by a court"` (minor `"amendments"` vs `"text"` wording on § 1026.62 noted in Part 3).
codex-prose#9 | NOT RESOLVED | The `h1` now says `"at least 46 of 85 paired sections"` and a figure card reports 9 disagreed pairs, but the three per-regulation subheadings still print unqualified `"28 of 50 pairs differ"`, `"8 of 19 pairs differ"`, and `"10 of 16 pairs differ"` without `"at least"` or the disagreed counts (`5`, `2`, `2`).
codex-prose#10 | RESOLVED | The 4th figure card now reads `"0 of the Board's three scope sections (§§226.1, 205.3, 202.1) mention §1029, the dealer exclusion"`, covering all three parts accurately.
codex-prose#11 | RESOLVED | The nondealer button and bank panel now say `"Bank, credit union or other covered entity"` / `"banks, credit unions and other covered entities"`.
codex-prose#12 | NOT RESOLVED | `<meta name="claude:search">` still says `"Each section is a tile"`, and `"What this does not cover"` still lists `"sections only one agency has"` without noting that unpaired §§ 1026.43 and 1026.62 (and renumbered § 1026.60) appear as tiles on the page.
codex-prose#13 | RESOLVED | Empty panel text now refers to `"Yellow tiles"` and drops `"Choose who is asking above; the governing version changes with it"`; the legend explains all six tile states.
codex-prose#14 | RESOLVED | `"How this was made"` dropped `"outside our earlier study"` and ties `"They agreed on 58"` directly to `"judged whether they differ in substance"` for the 61 pairs.
codex-prose#15 | RESOLVED | `"How this was made"` now distinguishes up front the 61 pairs judged by Claude and Codex from the 24 earlier pairs judged by two blind Claude models in October 2026 whose summaries Claude and Codex re-verified.
codex-prose#16 | RESOLVED | Panel label is `"Text similarity"` and `"How this was made"` explains `"The similarity figure compares word sequences in the section text, with part numbers and agency names masked."`
codex-prose#17 | RESOLVED | Panel heading is now `"What they disagreed about"` and all 9 split notes describe both sides' rationales (though § 1026.22 misstates `"One reader"` instead of `"Both readers"`, tracked in Parts 2–3).
codex-prose#18 | RESOLVED | Dec. 11 correction is now in past tense, labelled `"versions 3 to 5"`, and drops `"86 pairs, not 87"` and `"now corrected beside them"`.
codex-prose#19 | RESOLVED | Dec. 11 correction now says `"the summaries for §§1026.3, 1026.51 and 1026.52 contained errors"`.
codex-prose#20 | RESOLVED | Removed the unsupported `"A title-by-title check of every other pair found no other case."` sentence.
codex-prose#21 | RESOLVED | `<title>` updated to `Which Regulation Z, E or B governs`.
codex-prose#22 | RESOLVED | Panel eCFR links now point to dated URLs (`/on/2026-12-17/title-12/section-...`).
codex-prose#23 | RESOLVED | Publication footer replaced the `"byte-for-byte"` claim with a reference-file statement pointing to `docs/radiant/twins/index.html`.

### `PAGE-AUDIT-gemini.md` (40 findings)

gemini#1 | RESOLVED | JS panel fixed `other`, `whole_section`, `numbering_note`, and `Note for dealers` across §§ 1026.43, 1026.60 and 1026.62.
gemini#2 | RESOLVED | § 1026.60 now sets `"board":"226.5a"` and explains the `§ 226.5a`/`§ 1026.60` renumbering instead of saying the Board has no section for this rule.
gemini#3 | RESOLVED | § 1026.62 is now flagged `"whole_section":true` (`"Not in force for anyone."`) and both correction notices distinguish § 1026.62 as wholly void.
gemini#4 | RESOLVED | § 1005.13 moved to `split` per editors' policy with a note covering both Appendix B vs § 918 and the litigation-hold citations.
gemini#5 | RESOLVED | § 1002.9 moved to `split` per editors' policy with a note explaining the Appendix A difference.
gemini#6 | NOT RESOLVED | `results/twins-allpairs-2026-12-19/verdicts.json` (linked from the page) still falsely says for § 1005.20 that the CFPB `"updates a statutory section number from 915 to 916"` instead of noting the CFPB miscites civil liability (§ 916) in expired `(h)(2)(iii)` (not shown on `index.html`).
gemini#7 | RESOLVED | § 1005.2 note now states both versions include checking, savings, other consumer asset accounts, and payroll card accounts, while CFPB adds prepaid accounts.
gemini#8 | RESOLVED | § 1005.15 note now frames histories in both versions as periodic-statement alternatives and includes the Board's telephone/terminal balance requirement.
gemini#9 | RESOLVED | The 4th figure card now says `"0 of the Board's three scope sections (§§226.1, 205.3, 202.1) mention §1029, the dealer exclusion"`.
gemini#10 | RESOLVED | Lede now replaces `"a few jointly issued provisions"` with `"The Board's appraisal rule for higher-priced mortgages, §226.43, also applies to certain creditors the Board supervises."`
gemini#11 | NOT RESOLVED | `"What this does not cover"` still says `"sections only one agency has"` without noting §§ 1026.43 and 1026.62 (and § 1026.60) appear as tiles on the page, and omits `§ 226.43` / `§ 1026.35(c)` from the differently numbered list.
gemini#12 | RESOLVED | Removed the inaccurate `"85 section pairs compared, each read by two AI systems from different makers"` card and updated `"How this was made"` to distinguish the 61 Claude+Codex pairs from the 24 October Claude pairs.
gemini#13 | RESOLVED | Dec. 19 correction now says `"the page showed every other pair as matching, then (from 2026-12-11) as 'not flagged'"`.
gemini#14 | NOT RESOLVED | § 1026.22 moved to `split` and replaced `"extends"` with `"adds a cross-reference to"`, but the rewritten note falsely says `"One reader counted that as a difference"` when both Claude and Codex counted it as substantive.
gemini#15 | RESOLVED | Page now declares a consistent policy excluding differences only in which agency is named (`§§ 1026.14, 1026.29, 1002.11` stay `no_substantive_difference`; `§ 1026.57` stays `split` due to its expired 2010 deadline).
gemini#16 | RESOLVED | § 1026.32 note now states both CFPB points-and-fees tiers, the Board's `"greater of 8 percent or a dollar figure"`, and annual adjustment of the dollar figures.
gemini#17 | RESOLVED | § 1026.34 note now restricts the open-end/closed-end split to `"its repayment-ability rule here"` and says the Board version `"presumes compliance"`.
gemini#18 | RESOLVED | § 1026.35 note now cites `"The Board's matching appraisal rules are in § 226.43"` and qualifies 5-year escrow cancellation with `"no earlier than five years after consummation and only if conditions on loan balance and payment status are met"` (omitting the 2025 PACE exemption is a summary omission).
gemini#19 | RESOLVED | § 1026.52 note now scopes the first-year 25% cap to paragraph `(a)` separately from `(b)` penalty fees (omitting the pre-vacatur `$30/$41` CPI adjustments is a summary omission; see Part 2 for a separate `$32/$43` inaccuracy).
gemini#20 | RESOLVED | § 1005.3 note now says `"leaves out persons excluded from its coverage by section 1029"` and `"a supplemental check-conversion notice"`.
gemini#21 | RESOLVED | § 1002.8 note now states CFPB `"requires more in the written plan of every for-profit program, and further justification and evidence for each participant when another prohibited basis is used"`.
gemini#22 | DECLINED-OK | § 1002.16 note omits HUD-notification, FTC concurrent enforcement, and Civil Aeronautics Board details, which are mere summary omissions; the printed summary is accurate.
gemini#23 | RESOLVED | `<title>` renamed to `Which Regulation Z, E or B governs`.
gemini#24 | RESOLVED | `h1` updated to `"at least 46 of 85 paired sections"`.
gemini#25 | RESOLVED | Controls and bank panel updated to `"other covered entity"` / `"other covered entities"`.
gemini#26 | RESOLVED | Dec. 11 correction updated to past tense, fixed `"three readers' summaries"` to `"the summaries for §§1026.3, 1026.51 and 1026.52"`, removed `"86 pairs, not 87"`, and credited Codex, Gemini and Grok together.
gemini#27 | DECLINED-OK | `"Sources for coverage and status"` added `§226.43(g)` and kept `"Each part's scope and definitions"` without Title 15/§1061 citations; accurate and not misleading.
gemini#28 | RESOLVED | Dealer note now explicitly includes `"financing or leasing offered directly to consumers when the contracts are not routinely assigned to an unaffiliated third party"`.
gemini#29 | RESOLVED | § 1026.7 note now says `"the due-date and late-payment disclosures in (b)(11)"`.
gemini#30 | RESOLVED | § 1026.9 note now describes the eCFR cutoffs accurately and states `"when a margin changes because a LIBOR index is replaced on or after October 1, 2022, even if the margin falls"`.
gemini#31 | RESOLVED | § 1026.18 note now says `"excludes timeshare loans from the interest-rate and payment summary in (s) and the refinance statement in (t)"`.
gemini#32 | DECLINED-OK | § 1026.57 note omits `"in the form and manner prescribed by the Board/Bureau"`, which is a minor summary omission and not misleading.
gemini#33 | RESOLVED | § 1026.58 note dropped `"appears to come"` and now states `"comes from the vacated 2024 late-fee rule"`.
gemini#34 | RESOLVED | § 1005.1 moved to `split` (`"An auditor called it borderline, because a purpose clause imposes no duty of its own"`) and now says `"The Board version mentions neither"`.
gemini#35 | RESOLVED | § 1005.10 note now says `"the exception for overdraft credit plans and minimum-balance credit"`.
gemini#36 | RESOLVED | § 1002.2 note now says `"because the definitions themselves are otherwise the same"`, removing the inaccurate `"apart from style and agency names"` phrasing.
gemini#37 | RESOLVED | § 1002.4 note now says `"It counts visual images, such as symbols, photographs or videos, as statements."`
gemini#38 | RESOLVED | § 1002.6 note now faithfully quotes the Board footnote (`"the Act's legislative history indicates that Congress intended an 'effects test' concept..."`) and CFPB's `(a)` text (`"the Act does not provide that the 'effects test' applies for determining whether there is discrimination"`).
gemini#39 | DECLINED-OK | `verdicts.json` note for § 1005.7 was left unchanged (not displayed on the HTML page); omitting that `§ 205.16(a)(1)` is nonexistent does not make the page inaccurate.
gemini#40 | DECLINED-OK | `verdicts.json` note for § 1026.11 was left unchanged (not displayed on the HTML page); `"heading punctuation"` is slightly loose (the em-dash/colon change is in body text, plus a part number), but does not affect the HTML page.

---

## Part 2: Claim-by-Claim Re-Audit of All 55 Notes in `twins.json`

Checked all 55 written notes (46 `differ: true`, 9 `split: true`) in `docs/radiant/twins/twins.json` claim by claim against `results/twins-allpairs-2026-12-19/packet/<section>.txt` (and against `verdicts.json` / `reader-*-A*.jsonl` for meta-claims about readers). The remaining false or misleading items are:

1. **WRONG | `1026.22` | `"One reader counted that as a difference. An auditor did not, because that tolerance is the same as the one in the Board's § 226.18(d)(1)."`**
   - Why false: **Both** readers (`claude` and `codex`) counted the `§ 1026.38(o)(2)` cross-reference as a substantive difference (`verdicts.json`: `"claude": "substantive", "codex": "substantive", "before_audit": "differs"`; `reader-claude-A1.jsonl`: `"verdict": "substantive"`, `reader-codex-A1.jsonl`: `"verdict": "substantive"`). Compare `1005.1`, which correctly says `"Both readers counted this as a difference"`.
   - Packet evidence (confirming the cross-reference itself is accurately stated): `packet/1026.22.txt` CFPB `(a)(4)(ii)(A)`: `"The disclosed finance charge would be considered accurate under § 1026.18(d)(1) or § 1026.38(o)(2), as applicable"`.

2. **MISLEADING | `1026.51` | `"an under-21 consumer who qualified alone can get a higher limit only with an independent ability to pay, or if a cosigner, guarantor or joint applicant aged 21 or older agrees in writing to be liable for the debt."`**
   - Why misleading: Framing the second branch as `"or if a cosigner, guarantor or joint applicant aged 21 or older agrees in writing to be liable for the debt"` omits the mandatory financial-ability condition incorporated by `"consistent with paragraph (b)(1)(ii)"`—a written agreement alone does not permit the increase unless the issuer also has financial information showing the adult cosigner/guarantor/joint applicant has the ability to make the required minimum periodic payments.
   - Exact packet quote (`packet/1026.51.txt`, CFPB `(b)(2)(i)(B)` and `(b)(1)(ii)(B)`): `"(B) A cosigner, guarantor, or joint applicant who is at least 21 years old agrees in writing to assume liability for any debt incurred on the account, consistent with paragraph (b)(1)(ii) of this section."` and `"(B) Financial information indicating such cosigner, guarantor, or joint applicant has the ability to make the required minimum periodic payments on such debts, consistent with paragraph (a) of this section."`

3. **MISLEADING | `1026.52` | `"The CFPB's displays the amounts in the vacated 2024 late-fee rule ($8 for late fees at larger issuers, $32 and $43 for other violations)."`**
   - Why misleading: In the displayed vacated 2024 text, `$32` and `$43` are **not** solely for `"other violations"`—paragraph `(b)(1)(ii)(E)` also makes `$32` and `$43` the late-fee safe harbors for **smaller card issuers**. Because the note explicitly qualifies `$8` as `"at larger issuers"`, stating `"$32 and $43 for other violations"` implies smaller issuers' late fees are governed differently or omitted.
   - Exact packet quote (`packet/1026.52.txt`, CFPB `(b)(1)(ii)(E)`): `"(E) A smaller card issuer, as defined in paragraph (b)(3) of this section, may impose a fee for a late payment on an account if the dollar amount of the fee does not exceed the amount in paragraph (b)(1)(ii)(A) or (B) of this section, as applicable, notwithstanding the limitation on the amount of a late payment fee in this paragraph (b)(1)(ii)."`

4. **MINOR / SLIGHTLY AMBIGUOUS (non-blocking) | `1005.15` | `"The Board version's alternative is a balance available by telephone and at a terminal, plus a written history of at least 60 days on request. The CFPB version requires at least 12 months of electronic history and 24 months of written history on request, and adds..."`**
   - Why slightly ambiguous: Sentence 1 says `"Both versions let a government agency offer account histories instead of periodic statements"`, which helps, but shifting from `"The Board version's alternative is..."` to `"The CFPB version requires..."` can make the CFPB histories read as mandatory even when periodic statements are provided (and omits that CFPB's alternative also retains telephone and terminal balance access).
   - Exact packet quote (`packet/1005.15.txt`, CFPB `(d)(1)`): `"A government agency need not furnish periodic statements required by § 1005.9(b) if the agency makes available to the consumer: (i) The consumer's account balance, through a readily available telephone line and at a terminal ...; (ii) An electronic history ... that covers at least 12 months ...; and (iii) A written history ... that covers at least 24 months"`.

5. **MINOR / SLIGHTLY LOOSE (non-blocking) | `1002.9` | `"The notice rules read the same, but each version sends the creditor to its own part's appendix A for the agency to name in an adverse action notice"`**
   - Why slightly loose: CFPB `(b)(1)` says `"agency or agencies"` (reflecting that certain nonbank affiliates must name two agencies, CFPB and FTC), whereas Board `(b)(1)` says `"agency"`.
   - Exact packet quote (`packet/1002.9.txt`, CFPB vs Board `(b)(1)`): Board `"[name and address as specified by the appropriate agency listed in appendix A of this regulation]"` vs CFPB `"[name and address as specified by the appropriate agency or agencies listed in appendix A of this part]"`.

All other 50 notes in `twins.json` match their `packet/<section>.txt` texts accurately with no false or misleading claims.

---

## Part 3: New Prose and Panel Script Audit (Both Views, Including §§ 1026.35, 1026.43, 1026.60 and 1026.62)

### Panel script (`renderRegs()` and `renderPanel()`)

1. **WRONG (direct self-contradiction on §§ 1026.43, 1026.60 and 1026.62, both views):**
   - `renderPanel()` unconditionally prints `<dt>Text compared, as of 2026-12-17</dt>` at the bottom of every panel, even when `s.sim == null`.
   - On **`1026.60`** (both bank and dealer views), the panel prints `<dt>Numbering</dt><dd>The same subject has different numbers in the two versions: § 226.5a (Board) and § 1026.60 (CFPB). Their texts were not compared.</dd>` and then immediately contradicts itself on the next row with `<dt>Text compared, as of 2026-12-17</dt><dd>eCFR 1026.60 · eCFR 226.5a</dd>`.
   - On **`1026.43`** and **`1026.62`** (both bank and dealer views), there is no Board pair and only one link (`eCFR 1026.43` / `eCFR 1026.62`), yet the heading still says `Text compared, as of 2026-12-17`.
   - Fix: Change the label to `${s.sim!=null?'Text compared, as of':'Text as of'} ${esc(DATA.as_of)}`.

2. **MISLEADING (per-regulation headings in `renderRegs()`):**
   - `renderRegs()` renders `28 of 50 pairs differ`, `8 of 19 pairs differ`, `10 of 16 pairs differ` without `"at least"` or the per-regulation disagreed counts (`5`, `2`, `2`), contradicting the `h1` headline's careful `"at least 46 of 85 paired sections"`.
   - Fix: Show `at least ${nd} of ${np} pairs differ` (or include `${ns} disagreed`).

3. **Verified behavior on the four spotlight sections (both views):**
   - **`1026.35` (bank):** Shows `12 CFR 1026.35`, `"The CFPB's version, which generally governs for banks, credit unions and other covered entities."`, `Other version: 12 CFR 226.35: differs in substance`, the dedicated `Appraisals for higher-priced mortgages` callout routing State member banks and other Board-supervised creditors to `§ 226.43` (verified accurate against `cache/part-226.xml` `§ 226.43(g)`), `Main difference`, `16.9%`, and dated links to `1026.35` and `226.35`. Clean and accurate.
   - **`1026.35` (dealer):** Shows `12 CFR 226.35`, `"The Board's version. It governs a motor vehicle dealer only for the business §1029 excludes from the CFPB's rules."`, `Other version: 12 CFR 1026.35: differs in substance`, suppresses the bank appraisal callout, shows `Main difference`, `16.9%`, `Note for dealers` (explicitly noting §1029(b) leaves mortgages, direct unassigned financing/leasing, and non-vehicle products under CFPB rules), and dated links. Clean and accurate.
   - **`1026.43` (bank & dealer):** Bank view shows `12 CFR 1026.43`, `Numbering` explaining `§ 226.43` vs `§ 1026.43` vs `§ 1026.35(c)`, and single link `eCFR 1026.43` (minor wording: bank line says `"The CFPB's version"` even though there is no Board version of ability-to-repay; dealer view accurately says `"The CFPB's section. Whether it reaches a dealer depends on the activity (§1029(b))."`). No self-comparison or duplicate link. Only bug is `"Text compared"` label above.
   - **`1026.60` (bank & dealer):** Bank view shows `12 CFR 1026.60`, voided-text banner, `Other version: 12 CFR 226.5a`, `Numbering` (`"Their texts were not compared."`), and dated links `1026.60 · 226.5a`. Dealer view shows `12 CFR 226.5a`, conditional Board governance line, voided-text banner properly attributing the inoperative text to `"The CFPB's version, 12 CFR 1026.60"`, `Other version: 12 CFR 1026.60`, `Numbering`, `Note for dealers`, and dated links `226.5a · 1026.60`. Only bug is the `"Text compared"` label contradicting `"Their texts were not compared."`.
   - **`1026.62` (bank & dealer):** Both views show `12 CFR 1026.62`, `"Not in force for anyone."`, voided-text banner stating `"the whole section, which the 2024 overdraft rule (89 FR 106768) added and Congress disapproved"`, `Other version: The Board's part has no section for this rule.`, and single dated link `eCFR 1026.62`. Dealer view also appends `Note for dealers` (harmless, though unnecessary when `whole` is true). Only bug is `"Text compared"` label above.
   - **Other voided paired tiles in dealer view (`1026.2`, `1026.4`, `1026.52`, `1026.58`, `1005.10`):** Verified that the banner now reads `"The CFPB's version, 12 CFR <cfpb>, displays text not in force:"`, avoiding any confusion with the Board section shown in the panel header. Good fix.
   - **Minor non-blocking HTML/a11y quirks:** When `s.void` is present, `<dd class="flag v">` is emitted inside `<dl>` before the first `<dt>`; and on `1026.43`, the tile `aria-label` is just `"§ 43"` without stating `"different rule under the same number"`.

### New page prose

1. **MISLEADING (`<meta name="claude:search">` and `"What this does not cover"`):**
   - `<meta name="claude:search">` still reads `"Each section is a tile"`, though many sections in Parts 1026, 1005 and 1002 have no tile.
   - `"What this does not cover"` reads `"the commentaries (Supplement I) and appendices; sections only one agency has; sections whose numbers differ between the versions (§226.5a and §1026.60, §226.5b and §1026.40); other regulations; and changes not yet in effect."` This conflicts with the page itself showing tiles for `§ 1026.43`, `§ 1026.60` and `§ 1026.62`, and omits the differently numbered pair `§ 226.43` / `§ 1026.35(c)`.
   - Fix: Clarify `"most sections only one agency has (unpaired tiles §§1026.43 and 1026.62 are shown for reference, not compared); comparison of sections whose numbers differ between the versions (§226.5a and §1026.60, §226.5b and §1026.40, §226.43 and §1026.35(c))"` and replace `"Each section is a tile"` in the search meta tag with `"Each paired section is a tile"`.

2. **MINOR TENSION (non-blocking — `"amendments not in force"` vs whole-section `§ 1026.62`):**
   - The lede, 3rd figure card, legend, and tile `aria-label` all say `"amendments not in force"`, while the Dec. 19 correction says `"§1026.62 is void as a whole, not in part"` and the panel says `"Displays text not in force"`. Switching the lede/figure/legend wording from `"amendments"` to `"text"` or `"provisions"` would remove the tension.

3. **Verified accurate:** All headline/figure counts (`46`, `85`, `9`, `7`, `0`), both correction notices, `"How this was made"` (61 pairs judged by Claude & Codex with 58 two-way agreements; 24 earlier pairs judged by two Claude models and re-verified by Claude & Codex; declared policy on contested verdicts and agency-name-only differences; word-sequence similarity explanation), `"Sources for coverage and status"`, and the publication footer are accurate and internally consistent.

---

BLOCKING:
1. **`1026.22` note (`docs/radiant/twins/twins.json`, `docs/radiant/twins/index.html`, `results/twins-allpairs-2026-12-19/verdicts.json`, `audit_changes.py`):** Change `"One reader counted that as a difference"` to `"Both readers counted that as a difference"` (both Claude and Codex returned `substantive`).
2. **Panel `<dt>` label on uncompared sections (`docs/radiant/twins/index.html`, `renderPanel()`):** Do not print `"Text compared, as of 2026-12-17"` when `s.sim == null` (`§§ 1026.43, 1026.60, 1026.62`); on `§ 1026.60` this directly contradicts `"Their texts were not compared."` Use `"Text as of ..."` when `s.sim == null`.
3. **`1026.51` note (`twins.json`, `index.html`, `verdicts.json`, `audit_changes.py`):** Add the adult cosigner/guarantor/joint applicant's ability-to-pay condition (`consistent with paragraph (b)(1)(ii)`) so the note does not state that a written agreement to assume liability alone suffices for an under-21 credit-limit increase.
4. **`1026.52` note (`twins.json`, `index.html`, `verdicts.json`, `audit_changes.py`):** Correct `"($8 for late fees at larger issuers, $32 and $43 for other violations)"` to note that `$32` and `$43` also apply to late fees at smaller card issuers under displayed `§ 1026.52(b)(1)(ii)(E)`.
5. **Per-regulation headings (`docs/radiant/twins/index.html`, `renderRegs()`):** Qualify `28 of 50 pairs differ`, `8 of 19 pairs differ`, and `10 of 16 pairs differ` with `"at least"` (and/or the per-regulation disagreed counts `5`, `2`, `2`) to match the `h1` headline.
6. **Scope wording (`docs/radiant/twins/index.html`):** Fix `"Each section is a tile"` in `<meta name="claude:search">`, qualify `"sections only one agency has"` in `"What this does not cover"` to account for tiles `§§ 1026.43, 1026.60, 1026.62`, and include `§ 226.43` / `§ 1026.35(c)` in the differently numbered pairs list.
7. **`1005.20` note in linked `results/twins-allpairs-2026-12-19/verdicts.json`:** Replace the false phrase `"updates a statutory section number from 915 to 916"` with an accurate note that in expired `(h)(2)(iii)` the CFPB miscites civil liability (`§ 916`) where the Board cites gift-card fees (`§ 915`).
