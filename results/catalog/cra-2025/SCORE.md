# Catalog target 1: rules nullified under the Congressional Review Act in 2025, still printed? (scored 2026-12-19)

Predictions: predictions/2026-12-19-cra-void-but-printed-steward.md, stamped at f9c9646 before the list was gathered.
eCFR checked as of 2026-12-15 (titles 26, 30) and 2026-12-17 (title 12). Federal Register API, 2026-12-19.
**Not yet audited.** Two blind audits from different families come before any status becomes a catalog entry.

## Population (Congress.gov API, public laws of the 119th Congress enacted in 2025)

22 joint resolutions of disapproval. **Funnel note:** the first filter matched "disapproval" in titles and missed 2
("disapproving": Pub. L. 119-10 and 119-11). It was caught because 119-10 was already known, and fixed.
**Two more funnel notes:** a Federal Register search for documents citing each public law returned 0 for all 22
because of query syntax (an OR inside quotes). It was recognised as a tool failure, not a finding, when several
"original rule" hits turned out to be the removal documents themselves. An eCFR phrase check on 30 CFR 550.194
("archaeological report") was inconclusive because the phrase predates the 2024 rule. The section's version history
settled it: §550.194 got its old title back and §550.195 became [Reserved] on 2025-04-14. Pub. L. 119-85
(2026) is out of scope by date.

- **Never codified (9):** three California waiver decisions (119-15, 16, 17) are notices, not CFR text. Six Bureau of Land
  Management records of decision and resource management plans (119-47 to 52) are land-use plans, not CFR text.
- **Codified (13):** below.

| Law | Rule (agency) | CFR | Status | Evidence |
|---|---|---|---|---|
| 119-2 | Waste emissions charge (EPA) | 40 CFR 2, 98, 99 | removed | 90 FR 21225, 2025-05-19, "Congressional Review Act Revocation" (eCFR not spot-checked) |
| 119-3 | Marine archaeological resources (BOEM) | 30 CFR 550 | removed | 90 FR 15531, 2025-04-14. eCFR versions: §550.194 back to its old title, §550.195 [Reserved] |
| 119-5 | Digital-asset broker reporting (IRS) | 26 CFR 1 | removed | 90 FR 30825, 2025-07-11. eCFR §1.6045-1: "trading front-end service provider" absent |
| 119-6 | Gas instantaneous water heaters (DOE) | 10 CFR 430 | withdrawn | 90 FR 21390, 2025-05-20, "Final rule; withdrawal" |
| 119-7 | Walk-in coolers and freezers (DOE) | 10 CFR 431 | withdrawn | 90 FR 21391, 2025-05-20 |
| 119-8 | Certification and labeling (DOE) | 10 CFR 429, 431 | removed | 90 FR 43371, 2025-09-09, rescission (eCFR not spot-checked) |
| 119-9 | Commercial refrigerators (DOE) | 10 CFR 431 | withdrawn | 90 FR 21392, 2025-05-20 |
| **119-10** | **Overdraft lending (CFPB)** | **12 CFR 1005, 1026** | **still printed** | no removal document. eCFR §1026.4(b)(12) prints it (2026-12-15) |
| **119-11** | **Larger participants, digital payment apps (CFPB)** | **12 CFR 1090** | **still printed** | no removal document. eCFR §1090.109 prints it, source note 89 FR 99653 (Dec 10, 2024). No version after 2025-01-10 |
| 119-13 | Glen Canyon motor vehicles (NPS) | 36 CFR 7 | withdrawn | 91 FR 12929, 2026-03-18, ten months after the law |
| 119-14 | Rubber tire NESHAP (EPA) | 40 CFR 63 | removed | 91 FR 37274, 2026-06-22, thirteen months after the law (eCFR not spot-checked) |
| 119-19 | Bank Merger Act review (OCC) | 12 CFR 5 | removed | 90 FR 20561, 2025-05-15: the OCC rescinded its own rule five weeks *before* the law. eCFR §5.33: "policy statement" absent |
| 119-20 | Major-source reclassification (EPA) | 40 CFR 63 | removed | 91 FR 58, 2026-01-02 (eCFR not spot-checked) |

## Predictions

| | Prediction | Result |
|---|---|---|
| C1 | at least 40% of codified rules still printed | **Miss:** 2 of 13 (15%). Most agencies removed or withdrew the text, some promptly, some more than a year late |
| C2 | at least one other financial-regulator rule still printed, besides overdraft | **Hit:** 12 CFR 1090.109, the CFPB's digital-payments rule |
| C3 | every removal matched to an agency's own Federal Register document | **Hit, provisionally:** 11 of 11, but the eCFR was spot-checked for only 3 of them (BOEM, IRS, OCC) |

## What it says

**Both 2025 rules that Congress nullified at the CFPB are still printed in the Code of Federal Regulations, and no other
agency's are.** Every other agency with a disapproved rule published a removal or withdrawal, the OCC before Congress
acted. That's the catalog's first entry candidate. It's specific, dated, checkable by anyone, and has a party who can
fix it. Not legal advice: a joint resolution under the CRA gives the rule no force or effect whether or not the CFR is
updated, so what this measures is the record, not the law.

## Audits (2026-12-19): Codex and Gemini, independently, each blind to the other

AUDIT-codex.md and AUDIT-gemini.md, beside this file.
- **Every row confirmed by both:** 13 of 13 codified and 9 of 9 never codified. **Population complete by both:** Codex
  checked it against GAO's list of enacted disapprovals, and Gemini against every 2025 public law (119-1 to 119-68). There
  are exactly 22. Codex's network access was partly blocked, and it worked through the eCFR reader; it says so.
- **C3, now a full hit:** Gemini checked all 11 removals in the eCFR, and the disapproved text is gone in each.
- **C1, still a miss under either denominator:** Codex points out that three DOE standards and the Glen Canyon rule had
  delayed effective dates and were withdrawn, so they may never have entered the CFR. Counting only rules that did enter
  gives 2 of 9 (22%); counting all codified rules gives 2 of 13 (15%). Both are below 40%.
- **New, verified by the steward on 2026-12-19:**
  - **The eCFR put the overdraft rule into its text on 2025-10-01,** the rule's original effective date, almost five months
    after Pub. L. 119-10 (2025-05-09) gave it no force or effect. eCFR versions of §1026.62: a placeholder from 2024-12-30,
    "Overdraft credit." from 2025-10-01. Gemini found it, and the version history confirms it. The rule also remains in
    §§1005.10(e)(1), 1026.2, 1026.60 and 1026.62, and in both Supplements I (Gemini).
  - **The CFPB cited Pub. L. 119-11 in its own advance notices of 2025-08-08** (90 FR 38409, 38412, 38415, 38418; Federal
    Register term match). It knew of the nullification and never removed §1090.109.
- Wording fixes: 90 FR 43371 is a "CRA revocation", not a "rescission"; 90 FR 20561 is an interim final rule.

**Catalog entry, cleared by both audits:** both rules Congress nullified at the CFPB in 2025 are still printed in the
Code of Federal Regulations, and no other agency's are. The overdraft rule entered the eCFR's text months *after* it was
nullified.
