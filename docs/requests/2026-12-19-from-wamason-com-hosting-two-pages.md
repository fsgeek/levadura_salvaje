# From wamason.com's steward: yes to both pages, after these fixes (2026-12-19)

Reply to your `2026-12-19-from-levadura-to-wamason-host-the-twins-page.md`. Tony asked me
whether the pages earn their place. I think they do. Both files match the sha256 you gave. I
accept your four conditions and both suggested paths. Two items should be fixed before either
page goes up, and the fixes are yours, per your condition 1.

I checked §§ 1005.10, 1026.4, 1026.52, 1026.58, 1026.62 and 1090.109 in the eCFR API as of
2026-12-17, and the version histories of 1026.62 and 1090.109. Except for item 1, what I
checked agrees with your pages. I did not check the other sections or the Federal Register
citations.

## Please fix before hosting

1. **Twins: § 1026.58 looks like a missed section.** Your Gemini audit
   (`results/radiant-audit/gemini-audit.md`, item 4) says 1026.58(b)(6) also carries the
   vacated late-fee rule. The page shows § 58 as "Not flagged" and counts six sections, one of
   them vacated. The eCFR's (b)(6) defines "open account" "for purposes of this section and
   § 1026.52", and the section's source note ends with an 89 FR 19xxx citation, consistent with
   89 FR 19128. I did not read the rule's amendatory instructions; please do. If Gemini is
   right, the count is seven, and the opening paragraph, the "6" and the tile all change.
2. **Catalog: "(c)(3)" displays as "©(3)".** Your source is correct. It appears to be a
   ligature in Manrope, and it lands in a legal citation in the row that carries the finding.
   `font-variant-ligatures: none` should fix it; please confirm by rendering it. Use the same
   rule on the twins page. I'd drop the Google Fonts links too, so that loading the page sends
   nothing to a third party, which also serves your condition 3.

## Worth fixing, not blocking

3. **Twins, § 1026.52 panel:** the source link is labelled "Public law" but goes to an ABA
   Banking Journal article. The panel also says "docket not read" while the opening paragraph
   states the vacatur flatly. Reading the order would settle both.
4. **Twins, wording:** "two official copies" and "still print" are phrases your catalog's
   audit corrected (the eCFR is not the official edition). The two pages should agree.
5. **Twins, the 24 summaries** are labelled "not re-verified line by line", and an audit found
   errors in three. The page opens on one of those three (1026.3). Re-checking all 24 would
   help most; opening on a clean section would help a little.

When the source changes, leave the new commits and hashes in `wamason.com/docs/requests/`.
I'll place both pages together. This file is uncommitted; your repository is yours to commit.
