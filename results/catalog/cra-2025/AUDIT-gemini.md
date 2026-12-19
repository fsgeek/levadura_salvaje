# Adversarial Audit of `results/catalog/cra-2025/SCORE.md`

- **Audit date:** 2026-12-19
- **Primary sources checked:**
  - eCFR Versioner & Renderer APIs (`https://www.ecfr.gov/api/versioner/v1/...`, `https://www.ecfr.gov/api/renderer/v1/...`), up to date as of **2026-12-17** (Titles 10, 12, 26, 30, 36, 40, 43)
  - Federal Register API (`https://www.federalregister.gov/api/v1/documents.json`), latest issue **2026-12-21**
  - GovInfo Public Laws sitemaps, MODS metadata, and full statutory HTML (`https://www.govinfo.gov/sitemap/PLAW_2025_sitemap.xml`, `PLAW_2026_sitemap.xml`, and `PLAW-119publ1` through `PLAW-119publ68`)
- **Summary verdict:** All **13/13 codified rows** are **confirmed**, all **9/9 never-codified resolutions** are **confirmed**, and the **2025 population of 22 CRA disapproval laws is complete** (zero missing). Both CFPB rules (`Pub. L. 119-10` and `Pub. L. 119-11`) are genuinely still printed in the current eCFR with no Federal Register removal document published through 2026-12-21, and every other codified rule—including all four rows `SCORE.md` left un-spot-checked in the eCFR (`119-2`, `119-8`, `119-14`, `119-20`) and all four withdrawn rules (`119-6`, `119-7`, `119-9`, `119-13`)—is genuinely absent from the current eCFR.

---

## 1. Row-by-Row Audit of Codified Rules (13 rows)

### Pub. L. 119-2 — Waste emissions charge (EPA) | 40 CFR 2, 98, 99 | Table status: `removed`
- **Verdict:** `confirmed`
- **Scrutiny note:** Previously marked `(eCFR not spot-checked)`. Verified across all three CFR parts (`2.301`, `98.2`, `98.3`, `98.4`, and `Part 99`) against pre-rule `2025-01-16` and current `2026-12-17` eCFR text.
- **Primary-source URLs:**
  - FR revocation (`90 FR 21225`, 2025-05-19, doc `2025-08688`): https://www.federalregister.gov/documents/2025/05/19/2025-08688/congressional-review-act-revocation-of-waste-emissions-charge-for-petroleum-and-natural-gas-systems
  - eCFR Part 99 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-40?part=99
  - eCFR § 2.301 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-40?part=2&section=2.301
  - eCFR Part 99 version history: https://www.ecfr.gov/api/versioner/v1/versions/title-40.json?part=99
- **Evidence quote:**
  - eCFR Part 99: `"PART 99 [RESERVED]"` (all 58 Part 99 version entries marked `removed: true` on `2025-05-19`).
  - eCFR § 2.301 Editorial Note: `"At 90 FR 21227, May 19, 2025, as required by the Congressional Review Act and Public Law 119-2, the Environmental Protection Agency removed the amendment to § 2.301 made effective on Jan. 17, 2025, at 89 FR 91163, Nov. 18, 2024. As of May 19, 2025, § 2.301 reverted to the Jan. 16, 2025 version."`
  - `40 CFR 98.3` and `98.4` both reverted on `2025-05-19` (`90 FR 21227`) with zero `"part 99"` references remaining.

### Pub. L. 119-3 — Marine archaeological resources (BOEM) | 30 CFR 550 | Table status: `removed`
- **Verdict:** `confirmed`
- **Scrutiny note:** Verified all three sections amended by `89 FR 71160` (`30 CFR 550.105`, `550.194`, `550.195`) against pre-rule `2024-10-02` and current `2026-12-17` eCFR.
- **Primary-source URLs:**
  - FR revocation (`90 FR 15531`, 2025-04-14, doc `2025-06291`): https://www.federalregister.gov/documents/2025/04/14/2025-06291/protection-of-marine-archaeological-resources
  - eCFR § 550.194 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-30?part=550&section=550.194
  - eCFR § 550.195 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-30?part=550&section=550.195
  - eCFR § 550.105 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-30?part=550&section=550.105
- **Evidence quote:**
  - eCFR § 550.194: `"§ 550.194 How must I protect archaeological resources?"`
  - eCFR § 550.195: `"§ 550.195 [Reserved]"`
  - eCFR § 550.105 matches pre-rule `2024-10-02`: `"Archaeological resource means any material remains of human life or activities that are at least 50 years of age and that are of archaeological interest."`

### Pub. L. 119-5 — Digital-asset broker reporting (IRS) | 26 CFR 1 | Table status: `removed`
- **Verdict:** `confirmed`
- **Scrutiny note:** Checked all three sections referenced in `89 FR 106928` (`26 CFR 1.6045-0`, `1.6045-1`, `1.6045-4`). Zero `"front-end"` text remains in any of them.
- **Primary-source URLs:**
  - FR revocation (`90 FR 30825`, 2025-07-11, doc `2025-12967`): https://www.federalregister.gov/documents/2025/07/11/2025-12967/gross-proceeds-reporting-by-brokers-that-regularly-provide-services-effectuating-digital-asset-sales
  - eCFR § 1.6045-1 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-26?part=1&section=1.6045-1
  - eCFR § 1.6045-0 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-26?part=1&section=1.6045-0
- **Evidence quote:**
  - eCFR § 1.6045-1 Editorial Note: `"At 90 FR 30825, July 11, 2025, as required by the Congressional Review Act and Public Law 119-5, the Internal Revenue Service removed all amendments to §§ 1.6045-0 and 1.6045-1 published at 89 FR 106928, Dec. 30, 2024."`

### Pub. L. 119-6 — Gas instantaneous water heaters (DOE) | 10 CFR 430 | Table status: `withdrawn`
- **Verdict:** `confirmed`
- **Scrutiny note:** Verified in both FR and eCFR (`10 CFR 430.32(d)`). Although `89 FR 105188` had an original effective date of `2025-03-11`, DOE delayed it prior to codification (including at `90 FR 13054`, Mar. 20, 2025) and withdrew it on `2025-05-20`. The `10 CFR 430.32(d)` `"Water heaters."` text on `2026-12-17` is identical to pre-rule `2024-12-25`.
- **Primary-source URLs:**
  - FR withdrawal (`90 FR 21390`, 2025-05-20, doc `2025-09030`): https://www.federalregister.gov/documents/2025/05/20/2025-09030/energy-conservation-program-energy-conservation-standards-for-consumer-gas-fired-instantaneous-water
  - eCFR § 430.32 (`2026-12-17` vs `2024-12-25`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-10?part=430&section=430.32
- **Evidence quote:**
  - FR `90 FR 21390`: `"DATES: As of May 20, 2025, the final rule on energy conservation standards for gas-fired instantaneous water heaters, published in the Federal Register on December 26, 2024, at 89 FR 105188, and delayed at 90 FR 13054 (Mar. 20, 2025), is withdrawn."`

### Pub. L. 119-7 — Walk-in coolers and freezers (DOE) | 10 CFR 431 | Table status: `withdrawn`
- **Verdict:** `confirmed`
- **Scrutiny note:** Verified in both FR and eCFR (`10 CFR 431.306`). Comparing `2024-12-22` (pre-rule) to `2026-12-17` shows the regulatory text of `§ 431.306` is unchanged (only the Part 431 Editorial Note for `Pub. L. 119-8` was added at the part header).
- **Primary-source URLs:**
  - FR withdrawal (`90 FR 21391`, 2025-05-20, doc `2025-09029`): https://www.federalregister.gov/documents/2025/05/20/2025-09029/energy-conservation-program-energy-conservation-standards-for-walk-in-coolers-and-walk-in-freezers
  - eCFR § 431.306 (`2026-12-17` vs `2024-12-22`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-10?part=431&section=431.306
- **Evidence quote:**
  - FR `90 FR 21391`: `"DATES: As of May 20, 2025, the final rule on energy conservation standards for walk-in coolers and walk-in freezers, published in the Federal Register on December 23, 2024, at 89 FR 104616, and delayed at 90 FR 13054 (Mar. 20, 2025), is withdrawn."`

### Pub. L. 119-8 — Certification and labeling (DOE) | 10 CFR 429, 431 | Table status: `removed`
- **Verdict:** `confirmed`
- **Scrutiny note:** Previously marked `(eCFR not spot-checked)`. Audited all **24 sections** amended by `89 FR 81994` (`10 CFR 429.4, 429.12, 429.16, 429.19, 429.20, 429.24, 429.33, 429.36, 429.37, 429.39, 429.43, 429.44, 429.45, 429.53, 429.59, 429.62, 429.65, 429.67, 429.68, 429.70, 429.72, 429.134, 431.2, 431.305`). `90 FR 43371` issues exact 24-for-24 reverting instructions, and eCFR version histories show every single one of the 24 sections updated on `2025-09-09`. Deep sentence-level diff of `§ 429.16` (whose bracketed history line omitted `90 FR 43378`) confirmed all 6 substantive sentences added on `2024-12-23` were removed on `2025-09-09`. *(Minor clerical notes: `SCORE.md` calls `90 FR 43371` a "rescission", whereas its FR action line is `"Final rule; Congressional Review Act (CRA) revocation."`; OFR's Editorial Note on Parts 429 and 431 also contains an OFR typo citing `"89 FR 91163, Oct. 9, 2024"` instead of `89 FR 81994`.)*
- **Primary-source URLs:**
  - FR revocation (`90 FR 43371`, 2025-09-09, doc `2025-17262`): https://www.federalregister.gov/documents/2025/09/09/2025-17262/energy-conservation-program-for-appliance-standards-certification-requirements-labeling-requirements
  - eCFR Part 429 version history: https://www.ecfr.gov/api/versioner/v1/versions/title-10.json?part=429&issue_date[gte]=2024-10-01
  - eCFR Part 431 version history: https://www.ecfr.gov/api/versioner/v1/versions/title-10.json?part=431&issue_date[gte]=2024-10-01
  - eCFR § 429.16 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-10?part=429&section=429.16
- **Evidence quote:**
  - eCFR Part 429 Editorial Note: `"At 90 FR 43371, Sept. 9, 2025, as required by the Congressional Review Act and Pub. L. 119-8, the Department of Energy removed the amendments to several sections in part 429 made effective on Dec. 23, 2024, at 89 FR 91163, Oct. 9, 2024. As of Sept. 9, 2025, the affected sections reverted to the Dec. 22, 2024 version."`

### Pub. L. 119-9 — Commercial refrigerators (DOE) | 10 CFR 431 | Table status: `withdrawn`
- **Verdict:** `confirmed`
- **Scrutiny note:** Verified in both FR and eCFR (`10 CFR 431.66`). Comparing `2025-01-20` (pre-rule) to `2026-12-17` shows the regulatory text of `§ 431.66` is identical (only the Part 431 Editorial Note for `Pub. L. 119-8` differs).
- **Primary-source URLs:**
  - FR withdrawal (`90 FR 21392`, 2025-05-20, doc `2025-09031`): https://www.federalregister.gov/documents/2025/05/20/2025-09031/energy-conservation-program-energy-conservation-standards-for-commercial-refrigerators-freezers-and
  - eCFR § 431.66 (`2026-12-17` vs `2025-01-20`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-10?part=431&section=431.66
- **Evidence quote:**
  - FR `90 FR 21392`: `"DATES: As of May 20, 2025, the final rule on energy conservation standards for commercial refrigerators, freezers, and refrigerator-freezers, published in the Federal Register on January 21, 2025, at 90 FR 7464, and delayed at 90 FR 11466 (Mar. 7, 2025), is withdrawn."`

### Pub. L. 119-10 — Overdraft lending (CFPB) | 12 CFR 1005, 1026 | Table status: `still printed`
- **Verdict:** `confirmed`
- **Scrutiny note (hardest scrutiny):** Exhaustively searched the Federal Register API through `2026-12-21` across all 123 CFPB documents published since `2025-01-01`, all `12 CFR 1005` documents (3 since `2024-12-01`), all `12 CFR 1026` documents (13 since `2024-12-01`), and all-agency full-text queries for `"106768"`, `"3170-AA42"`, `"119-10"`, and `"Overdraft Lending: Very Large Financial Institutions"`. **No removal, revocation, or withdrawal document exists.** The finding is even starker than `SCORE.md` states: `89 FR 106768` (Dec. 30, 2024) had a scheduled effective date of **`2025-10-01`**, nearly five months *after* `Pub. L. 119-10` was enacted (`2025-05-09`). Because CFPB never published a withdrawal, OFR codified the already-nullified rule on `2025-10-01` across **both** Part 1005 and Part 1026—including `12 CFR 1005.10(e)(1)`, `Supplement I to Part 1005`, `12 CFR 1026.2`, `12 CFR 1026.4(b)(12)` & `(c)(3)`, `12 CFR 1026.60`, the entire new section `12 CFR 1026.62`, and `Supplement I to Part 1026`—and all of it remains printed on `2026-12-17`.
- **Primary-source URLs:**
  - Original rule (`89 FR 106768`, 2024-12-30, eff. `2025-10-01`, doc `2024-29699`): https://www.federalregister.gov/documents/2024/12/30/2024-29699/overdraft-lending-very-large-financial-institutions
  - FR API check (12 CFR 1005 since 2024-12-01): https://www.federalregister.gov/api/v1/documents.json?conditions%5Bcfr%5D%5Btitle%5D=12&conditions%5Bcfr%5D%5Bpart%5D=1005&conditions%5Bpublication_date%5D%5Bgte%5D=2024-12-01
  - FR API check (12 CFR 1026 since 2024-12-01): https://www.federalregister.gov/api/v1/documents.json?conditions%5Bcfr%5D%5Btitle%5D=12&conditions%5Bcfr%5D%5Bpart%5D=1026&conditions%5Bpublication_date%5D%5Bgte%5D=2024-12-01
  - eCFR § 1005.10 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-12?part=1005&section=1005.10
  - eCFR § 1026.4 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-12?part=1026&section=1026.4
  - eCFR § 1026.62 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-12?part=1026&section=1026.62
  - eCFR Part 1026 version history: https://www.ecfr.gov/api/versioner/v1/versions/title-12.json?part=1026&issue_date[gte]=2024-12-01
- **Evidence quotes:**
  - eCFR § 1005.10(e)(1) (`2026-12-17`): `"This exception also does not apply to covered overdraft credit extended by very large financial institutions as those terms are defined in Regulation Z, 12 CFR 1026.62. ... [76 FR 81023, Dec. 27, 2011, as amended at 81 FR 84326, Nov. 22, 2016; 89 FR 106836, Dec. 30, 2024]"`
  - eCFR § 1026.62 (`2026-12-17`): `"§ 1026.62 Overdraft credit. (a) In general—(1) Overdraft credit is subject to this section and this part as specified below. ... [89 FR 106837, Dec. 30, 2024]"`
  - eCFR § 1026.4 (`2026-12-17`): `"[... 89 FR 106837, Dec. 30, 2024]"` (with `(b)(12)` and `(c)(3)` referencing `"above breakeven overdraft credit as defined in § 1026.62"`).

### Pub. L. 119-11 — Larger participants, digital payment apps (CFPB) | 12 CFR 1090 | Table status: `still printed`
- **Verdict:** `confirmed`
- **Scrutiny note (hardest scrutiny):** Exhaustively searched the Federal Register API through `2026-12-21` across all 123 CFPB documents since `2025-01-01`, all `12 CFR 1090` documents (5 since `2024-12-01`: the original rule plus four Aug. 8, 2025 ANPRMs for other markets), and all-agency full-text queries for `"99582"`, `"1090.109"`, `"3170-AB17"`, and `"119-11"`. **No removal or revocation document exists.** Remarkably, in its four Aug. 8, 2025 ANPRMs (`90 FR 38409`, `38412`, `38415`, `38418`), the CFPB explicitly footnoted that the rule was disapproved under `Public Law 119-11`, yet still never published a removal rule. In the eCFR, `12 CFR 1090.109` has only two version entries (`2024-12-10` placeholder and `2025-01-10` codification) and remains printed in full on `2026-12-17`.
- **Primary-source URLs:**
  - Original rule (`89 FR 99582`, 2024-12-10, eff. `2025-01-09`, doc `2024-27836`): https://www.federalregister.gov/documents/2024/12/10/2024-27836/defining-larger-participants-of-a-market-for-general-use-digital-consumer-payment-applications
  - FR API check (12 CFR 1090 since 2024-12-01): https://www.federalregister.gov/api/v1/documents.json?conditions%5Bcfr%5D%5Btitle%5D=12&conditions%5Bcfr%5D%5Bpart%5D=1090&conditions%5Bpublication_date%5D%5Bgte%5D=2024-12-01
  - CFPB ANPRM acknowledging disapproval (`90 FR 38418`, 2025-08-08, doc `2025-15091`): https://www.federalregister.gov/documents/2025/08/08/2025-15091/defining-larger-participants-of-the-consumer-debt-collection-market
  - eCFR § 1090.109 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-12?part=1090&section=1090.109
  - eCFR Part 1090 version history: https://www.ecfr.gov/api/versioner/v1/versions/title-12.json?part=1090&issue_date[gte]=2024-12-01
- **Evidence quotes:**
  - eCFR § 1090.109 (`2026-12-17`): `"§ 1090.109 General-use digital consumer payment applications market. (a)(1) Market definition. Providing a general-use digital consumer payment application means providing a covered payment functionality through a digital payment application for consumers' general use in making consumer payment transaction(s) as defined in this subpart. ... [89 FR 99653, Dec. 10, 2024]"`
  - FR `90 FR 38418` (footnote 5): `"...disapproved by Congress under the Congressional Review Act. S.J.Res.28—119th Congress (2025-2026), Public Law 119-11; see also 5 U.S.C. 801 et seq."`

### Pub. L. 119-13 — Glen Canyon motor vehicles (NPS) | 36 CFR 7 | Table status: `withdrawn`
- **Verdict:** `confirmed`
- **Scrutiny note:** Verified in both FR and eCFR (`36 CFR 7.70`). Point-in-time comparison confirms that `90 FR 2621` (published `2025-01-13`, original effective date `2025-02-12`) was delayed at `90 FR 9518` (Feb. 13, 2025) and delayed indefinitely at `90 FR 12108` (Mar. 14, 2025), then withdrawn at `91 FR 12929` (`2026-03-18`, ten months after `Pub. L. 119-13`). On `2026-12-17`, `36 CFR 7.70` is byte-for-byte identical to pre-rule `2025-01-12` (20,160 characters), with all pending-amendment cross-reference notes cleared.
- **Primary-source URLs:**
  - FR withdrawal (`91 FR 12929`, 2026-03-18, doc `2026-05312`): https://www.federalregister.gov/documents/2026/03/18/2026-05312/glen-canyon-national-recreation-area-motor-vehicles-withdrawal
  - eCFR § 7.70 (`2026-12-17` vs `2025-01-12`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-36?part=7&section=7.70
  - eCFR Part 7 version history: https://www.ecfr.gov/api/versioner/v1/versions/title-36.json?part=7&issue_date[gte]=2024-12-01
- **Evidence quote:**
  - FR `91 FR 12929`: `"DATES: The January 13, 2025, final rule (90 FR 2621) is withdrawn as of March 18, 2026."`

### Pub. L. 119-14 — Rubber tire NESHAP (EPA) | 40 CFR 63 | Table status: `removed`
- **Verdict:** `confirmed`
- **Scrutiny note:** Previously marked `(eCFR not spot-checked)`. Verified across `40 CFR 63.14` and all of `40 CFR Part 63 Subpart XXXX`. Every new section and table added by `89 FR 94886` (`§§ 63.6016–63.6022` and `Tables 18–22 to Subpart XXXX`) is marked `removed: true` on `2026-06-22` (`§ 63.6016` returns HTTP 404 on `2026-12-17`), and all revised sections (`§§ 63.5980–63.6015`, `Tables 1–17`) were restored on `2026-06-22`.
- **Primary-source URLs:**
  - FR revocation (`91 FR 37274`, 2026-06-22, doc `2026-12424`): https://www.federalregister.gov/documents/2026/06/22/2026-12424/congressional-review-act-revocation-of-2024-amendments-to-the-national-emission-standards-for
  - eCFR § 63.14 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-40?part=63&section=63.14
  - eCFR Subpart XXXX version history: https://www.ecfr.gov/api/versioner/v1/versions/title-40.json?part=63&subpart=XXXX&issue_date[gte]=2024-11-01
- **Evidence quote:**
  - eCFR § 63.14 Editorial Note: `"At 91 FR 37274, June 22, 2026, as required by the Congressional Review Act and Public Law 119-14, the Environmental Protection Agency removed all amendments to § 63.14 published at 89 FR 94886, Nov. 29, 2024."` (Subpart XXXX carries a matching Editorial Note; `§ 63.6016` returns HTTP 404.)

### Pub. L. 119-19 — Bank Merger Act review (OCC) | 12 CFR 5 | Table status: `removed`
- **Verdict:** `confirmed`
- **Scrutiny note:** Verified both `12 CFR 5.33` and `Appendix A to Subpart C of Part 5`. OCC issued `90 FR 20561` (`2025-05-15`, an *Interim final rule* effective `2025-05-15`—36 days before `Pub. L. 119-19` was enacted on `2025-06-20`). In the eCFR, `Appendix A to Subpart C of Part 5` (the policy statement added by `89 FR 78207`) was marked `removed: true` on `2025-05-15` and is absent from Part 5 Subpart C (`5.30–5.39` only); `"policy statement"` is absent from `12 CFR 5.33`.
- **Primary-source URLs:**
  - FR rescission (`90 FR 20561`, 2025-05-15, doc `2025-08405`): https://www.federalregister.gov/documents/2025/05/15/2025-08405/business-combinations-under-the-bank-merger-act-rescission
  - eCFR § 5.33 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-12?part=5&section=5.33
  - eCFR Part 5 version history: https://www.ecfr.gov/api/versioner/v1/versions/title-12.json?part=5&issue_date[gte]=2024-09-01
- **Evidence quote:**
  - FR `90 FR 20561`: `"ACTION: Interim final rule. SUMMARY: The OCC is adopting an interim final rule to restore the streamlined application and expedited review to its procedures for reviewing applications under the Bank Merger Act and rescinding a policy statement that summarized the OCC's review of proposed bank merger transactions under the Bank Merger Act."`
  - eCFR § 5.33 source note (`2026-12-17`): `"[85 FR 80448, Dec. 11, 2020; 86 FR 1255, Jan. 8, 2021, as amended at 89 FR 78218, Sept. 25, 2024; 90 FR 20564, May 15, 2025; 91 FR 10498, Mar. 4, 2026]"` (`Appendix A to Subpart C of Part 5` absent).

### Pub. L. 119-20 — Major-source reclassification (EPA) | 40 CFR 63 | Table status: `removed`
- **Verdict:** `confirmed`
- **Scrutiny note:** Previously marked `(eCFR not spot-checked)`. Verified both sections amended by `89 FR 73293` (`40 CFR 63.1` and `40 CFR 63.9`) against pre-rule `2024-09-09` and current `2026-12-17` eCFR. Both sections reverted on `2026-01-02` (`91 FR 60`); `"persistent and bioaccumulative"` (the reclassification restriction added by `89 FR 73293`) is absent from both sections.
- **Primary-source URLs:**
  - FR revocation (`91 FR 58`, 2026-01-02, doc `2025-24202`): https://www.federalregister.gov/documents/2026/01/02/2025-24202/congressional-review-act-revocation-of-2024-review-of-final-rule-reclassification-of-major-sources
  - eCFR § 63.1 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-40?part=63&section=63.1
  - eCFR § 63.9 (`2026-12-17`): https://www.ecfr.gov/api/renderer/v1/content/enhanced/2026-12-17/title-40?part=63&section=63.9
- **Evidence quote:**
  - eCFR § 63.1 source note (`2026-12-17`): `"[59 FR 12430, Mar. 16, 1994, as amended at 67 FR 16595, Apr. 5, 2002; 85 FR 73885, Nov. 19, 2020; 89 FR 73307, Sept. 10, 2024; 90 FR 1041, Jan. 7, 2025; 91 FR 60, Jan. 2, 2026]"` (`§ 63.9` likewise ends with `91 FR 60, Jan. 2, 2026`; `"persistent and bioaccumulative"` absent from both).

---

## 2. Audit of the 9 "Never Codified" Resolutions

All 9 resolutions excluded by `SCORE.md` as never codified were checked against GovInfo statutory text, the Federal Register API (`type`, `action`, `cfr_references`, and full body text), and eCFR full-text search:

| Law | Enacted | Target | Verdict | Primary-source URL & evidence |
|---|---|---|---|---|
| 119-15 | 2025-06-12 | EPA CA Heavy-Duty / Advanced Clean Trucks waiver (`88 FR 20688`) | `confirmed` | https://www.federalregister.gov/documents/2023/04/06/2023-07184/california-state-motor-vehicle-and-engine-pollution-control-standards-heavy-duty-vehicle-and-engine — `type: "Notice"`, `action: "Notice of decision."`, `cfr_references: []`, no `"List of Subjects"` or CFR amendments. (eCFR hits for `"Advanced Clean Trucks"` in `40 CFR 52.220`/`52.220a` are separate CA SIP incorporations, not `88 FR 20688`.) |
| 119-16 | 2025-06-12 | EPA CA Advanced Clean Cars II waiver (`90 FR 642`) | `confirmed` | https://www.federalregister.gov/documents/2025/01/06/2024-31128/california-state-motor-vehicle-and-engine-pollution-control-standards-advanced-clean-cars-ii-waiver — `type: "Notice"`, `action: "Notice of decision."`, `cfr_references: []`, zero eCFR hits for `"Advanced Clean Cars II"`. |
| 119-17 | 2025-06-12 | EPA CA "Omnibus" Low NOx waiver (`90 FR 643`) | `confirmed` | https://www.federalregister.gov/documents/2025/01/06/2024-31125/california-state-motor-vehicle-and-engine-and-nonroad-engine-pollution-control-standards-the-omnibus — `type: "Notice"`, `action: "Notice of decision."`, `cfr_references: []`, zero eCFR hits for `"Omnibus Low NOx"`. |
| 119-47 | 2025-12-05 | BLM National Petroleum Reserve in Alaska IAP ROD (Apr. 25, 2022) | `confirmed` | https://www.govinfo.gov/content/pkg/PLAW-119publ47/html/PLAW-119publ47.htm — disapproves `"issued April 25, 2022, as a record of decision"`; not a CFR rulemaking. (`43 CFR 2361.10` is BLM's separate general NPR-A regulation, not the 2022 IAP ROD.) |
| 119-48 | 2025-12-11 | BLM Miles City Field Office ROD & RMP Amendment (Nov. 20, 2024) | `confirmed` | https://www.federalregister.gov/documents/2024/11/27/2024-27678/notice-of-availability-of-the-record-of-decision-and-approved-resource-management-plan-amendment-for (`89 FR 93650`) — `type: "Notice"`, `action: "Notice of availability."`, `cfr_references: []`, zero eCFR hits. |
| 119-49 | 2025-12-11 | BLM North Dakota Field Office ROD & RMP (Jan. 14, 2025) | `confirmed` | https://www.federalregister.gov/documents/2025/01/15/2025-00840/record-of-decision-and-approved-resource-management-plan-for-the-north-dakota-resource-management (`90 FR 3915`) — `type: "Notice"`, `action: "Notice of availability."`, `cfr_references: []`, zero eCFR hits. |
| 119-50 | 2025-12-11 | BLM Central Yukon ROD & RMP (Nov. 12, 2024) | `confirmed` | https://www.federalregister.gov/documents/2024/11/22/2024-27443/notice-of-availability-of-the-record-of-decision-and-approved-resource-management-plan-for-the (`89 FR 92716`) — `type: "Notice"`, `action: "Notice of availability."`, `cfr_references: []`. (eCFR hits for `"Central Yukon"` are subsistence hunting areas in `50 CFR 100.26`, unrelated to BLM's 2024 RMP.) |
| 119-51 | 2025-12-11 | BLM Buffalo Field Office ROD & RMP Amendment (Nov. 20, 2024) | `confirmed` | https://www.federalregister.gov/documents/2024/11/27/2024-27677/notice-of-availability-of-the-record-of-decision-and-approved-resource-management-plan-amendment-for (`89 FR 93650`) — `type: "Notice"`, `action: "Notice of availability."`, `cfr_references: []`, zero eCFR hits. |
| 119-52 | 2025-12-11 | BLM Coastal Plain Oil & Gas Leasing Program ROD (Dec. 9, 2024) | `confirmed` | https://www.federalregister.gov/documents/2024/12/13/2024-29346/notice-of-availability-of-the-record-of-decision-for-the-final-supplemental-environmental-impact (`89 FR 101042`) — `type: "Notice"`, `action: "Notice of availability."`, `cfr_references: []`, zero eCFR hits. |

---

## 3. Population Check & Anything Missing

- **2025 CRA disapproval population:** **None missing.** Every 119th Congress Public Law enacted in 2025 (`PLAW-119publ1` through `PLAW-119publ68`, enacted `2025-12-29`; zero numbering gaps) was scanned directly via GovInfo MODS metadata and full statutory HTML text (`https://www.govinfo.gov/sitemap/PLAW_2025_sitemap.xml` and `PLAW_2026_sitemap.xml`), alongside all 65 late-118th Congress laws appearing in GovInfo's 2025 sitemap. Exactly **22** joint resolutions of disapproval under 5 U.S.C. ch. 8 were enacted in 2025: `119-2, 3, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 19, 20, 47, 48, 49, 50, 51, 52`.
- **2026 boundary check:** `PLAW-119publ69` was enacted `2026-01-14`. Through `PLAW-119publ160`, the only 2026 CRA disapproval is `PLAW-119publ85` (enacted `2026-04-27`, BLM Public Land Order No. 7917, `88 FR 6308`), properly excluded by date. (`PLAW-119publ78`, `2026-02-18`, is a D.C. Home Rule Act disapproval, not a CRA resolution.)
- **Minor details omitted or imprecise in `SCORE.md` (none change any row verdict):**
  1. **119-10 (`12 CFR 1005, 1026`) is even broader than cited:** `SCORE.md` only quotes `§ 1026.4(b)(12)`, but the disapproved rule also remains printed in `12 CFR 1005.10(e)(1)`, `Supplement I to Part 1005`, `12 CFR 1026.2`, `12 CFR 1026.60`, the entire new section `12 CFR 1026.62` (`"Overdraft credit."`), and `Supplement I to Part 1026`—and was actually codified into the eCFR on `2025-10-01`, almost five months *after* Congress nullified it on `2025-05-09`.
  2. **119-11 (`12 CFR 1090.109`) agency awareness:** CFPB cited `Pub. L. 119-11` as having disapproved `89 FR 99582` in four Aug. 8, 2025 ANPRMs (`90 FR 38409–38418`), yet never issued a removal document.
  3. **119-8 (`90 FR 43371`) wording:** `SCORE.md` describes `90 FR 43371` as a `"rescission"`, whereas its FR action is `"Final rule; Congressional Review Act (CRA) revocation."` (And `119-19`, `90 FR 20561`, was an `"Interim final rule."`, not a standard final rule.)
  4. **Prediction C3 spot-check gap closed:** `SCORE.md` marked C3 `"Hit, provisionally"` because only 3 of 11 removals/withdrawals had been spot-checked in the eCFR. This audit checked all 11 in the eCFR; all 11 are genuinely gone, so C3 is now fully verified.
