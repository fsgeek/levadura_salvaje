# Lexifina comparison: partial score (2026-12-10), against predictions ac020d2

Data: lexifina/tax-code-search da575c73 (findings/issues.jsonl, CC0; in data/lexifina, git-ignored). Levadura:
results/cfr-usc-citations-v2-2025.jsonl, broken at USC release 119-4 (in force at the CFR's date).

| | Result | Prediction |
|---|---|---|
| L1 | 168 of 1,675 levadura-broken sections (10.0%) also carry a Lexifina US-CFR finding, any status (114 confirmed, 139 withdrawn findings among them) | **miss** (< 5%) |
| L2 | 6 of 398 confirmed US-CFR findings (1.5%) mention the statute | **hit** (< 10%) |
| L3, L4 | not yet run | |

L1 reads as co-location, not shared findings: section-level matching was the stamped rule, and L2 shows Lexifina's
US-CFR findings are almost all references between regulations. Base rate: Lexifina flags 511 of 6,137 sections
(8.3%), so stale-citation sections are only mildly enriched (1.2×). **The two efforts find different faults.** Stale
citations from regulation to statute, levadura's first finding, are almost absent from Lexifina's public set.
Section parsing: `§ <part>.<section>` from `provision`; 9 findings had no parsable section.
