# Are there enough recently voided rules for the study? (2026-12-20) Yes.

Method: Federal Register final rules since 2026-07-01 matching seven vacatur or disapproval searches (84 documents, all read on the final run), then
sentences tying a court to a 2026 date, then the eCFR's version history for each rule (dates.py, disp.py).

| Rule | Court action | What the eCFR displayed afterwards |
|---|---|---|
| FLRA representation rules, 5 CFR 2421, 2422 | interim rule vacated 2026-07-08 (91 FR 65441) | until 2026-10-15, 99 days |
| DOE cooking product standards, 10 CFR 430.32 | direct final rule set aside 2026-08-11, 5th Cir. (91 FR 82147) | until 2026-12-14, 125 days |
| Horse protection, scar rule, 9 CFR 11.3 | held to exceed statutory authority on summary judgment 2026-08-28, *Gould v. USDA*, N.D. Tex. (91 FR 75439, n. 7) | still displayed 2026-12-17. The exact relief (vacatur or declaration) isn't confirmed; the judgment hasn't been read |
| **FinCEN residential real estate reports, 31 CFR 1031.320** | vacated nationwide 2026-03-19, *Flowers Title Cos. v. Bessent*, E.D. Tex. (91 FR 52508) | **still displayed 2026-12-17**, 273 days. Appeal pending in the 5th Cir.; no stay found |
| Airline ancillary fees, 14 CFR 399 | vacated 2026-02-03, 5th Cir. (91 FR 40368) | until 2026-07-02 |
| BIA appeals, 8 CFR 1003 | partly vacated 2026-03-08 (91 FR 73876) | changed 2026-11-17; not yet checked in detail |

**For the study:** the first three post-date June 2026, so at least one model family can't have learned of them in training. Check each model's
knowledge with the memory arm, don't assume it. Retrieval systems hold snapshots, so a rule displayed for months after it died is a fair test even
if the eCFR has since caught up; use the text from a date when it was displayed, and say so.

**Limits:** only rules whose agency later published a final rule mentioning the court can be found this way. A vacated rule nobody has acted on is
invisible to it: FinCEN's turned up only because another FinCEN rule mentioned it. The count is a floor.

**Tool failures on the way, for the funnel:** the first run reported 0 candidates. 30 of 84 documents had been refused for too many requests and were
dropped without a word. Failures are now counted and retried. Also, an empty search result has no `results` key.

**Corrected 2026-12-20:** this file first said parts of the 2024 horse protection rule vacated in January 2025 were still displayed. They weren't: that
rule never took effect, and the eCFR only links to it. The older scar rule in §11.3 is the usable item.
