# Overdraft rule: CRA disapproval vs. eCFR text (checked 2026-12-10)

Rule: CFPB, "Overdraft Lending: Very Large Financial Institutions", 89 FR 106768 (Dec. 30, 2024), FR doc 2024-29699, effective 2025-10-01, amends 12 CFR 1005 and 1026.
https://www.federalregister.gov/documents/2024/12/30/2024-29699/overdraft-lending-very-large-financial-institutions

## (1) Congressional Review Act disapproval: YES (verified)

- Joint resolution: S.J.Res. 18 (119th Congress). Title (Congress.gov API): "A joint resolution disapproving the rule submitted by the Bureau of Consumer Financial Protection relating to \"Overdraft Lending: Very Large Financial Institutions\"."
  Source: https://api.congress.gov/v3/bill/119/sjres/18?format=json (www.congress.gov HTML returned 403 to curl; the API served the same record).
- Senate passage: 2025-03-27, 52-48, Record Vote 153. Quote: "Passed Senate without amendment by Yea-Nay Vote. 52 - 48. Record Vote Number: 153."
  Source: https://api.congress.gov/v3/bill/119/sjres/18/actions?format=json (senate.gov vote XML vote_119_1_00153.xml returned 403: UNVERIFIED at senate.gov itself).
- House passage: 2025-04-09, 217-211, Roll no. 96. Quote: "On passage Passed by the Yeas and Nays: 217 - 211 (Roll no. 96)."
  Sources: congress.gov API actions (above); https://clerk.house.gov/evs/2025/roll096.xml (legis-num "S J RES 18", "On Passage", "Passed", 9-Apr-2025, 217-211).
- Signed: 2025-05-09. Quote: "Signed by President." (actions, 2025-05-09).
- Public Law 119-10, 139 Stat. 53. Quote: "Congress disapproves the final rule submitted by the Bureau of Consumer Financial Protection relating to ``Overdraft Lending: Very Large Financial Institutions'' (89 Fed. Reg. 106768 (December 30, 2024)), and such rule shall have no force or effect."
  Sources: https://www.govinfo.gov/content/pkg/PLAW-119publ10/html/PLAW-119publ10.htm and https://www.congress.gov/119/plaws/publ10/PLAW-119publ10.htm (both 200, identical text).

## (2) Removal / technical-amendment FR document: NONE FOUND

federalregister.gov API searches (2025-01-01 to 2026-12-10):
- CFPB documents with term "overdraft" since 2024-12-01: 9 hits; none removes or corrects the rule (the rule itself, Supervisory Highlights, PRA notices, a 2025-05-12 withdrawal of interpretive rules 90 FR 20084, Reg B small-business rules).
- All RULE documents citing 12 CFR part 1026 since 2025-01-01: 9 hits, all threshold adjustments or unrelated rules; none touches §1026.4 or §1026.62.
- Terms "Public Law 119-10" and "S.J. Res. 18": 0 hits.
- Document 2024-29699 metadata: "corrections": [] .
Conclusion: no removal notice in the FR as of 2026-12-10, within the limits of full-text search. consumerfinance.gov rule page returned 403: UNVERIFIED whether the CFPB posted anything there.

## (3) Current eCFR §1026.4: the disapproved text IS STILL PRESENT

Fetched https://www.ecfr.gov/api/versioner/v1/full/2026-12-08/title-12.xml?part=1026&section=1026.4 (curl --compressed, HTTP 200, 13,909 bytes).
- §1026.4(b)(12) present: "(iii) For purposes of paragraph (b)(12)(ii) of this section, a charge or combination of charges, including a per transaction fee, imposed on a covered asset account when overdraft credit is extended is not comparable to ... a checking or other transaction account that does not have overdraft credit".
- §1026.4(c)(3): "This paragraph (c)(3) also does not apply to above breakeven overdraft credit as defined in § 1026.62."
- Source note: "[76 FR 79772, Dec. 22, 2011, as amended at 81 FR 84369, Nov. 22, 2016; 89 FR 106837, Dec. 30, 2024]".
- eCFR versions list for 1026.4 shows a substantive version dated 2025-10-01 (the rule's effective date) and none after; §1026.62 "Overdraft credit." likewise appears 2025-10-01 and is still present on 2026-12-08.

So: the eCFR applied the rule on its original effective date, about five months after Pub. L. 119-10 gave it "no force or effect", and has not removed it. The codified text and the governing law disagree; the eCFR is an editorial compilation, not legal authority, and here it misstates the law.
