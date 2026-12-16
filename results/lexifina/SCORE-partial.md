# Lexifina comparison: partial score (2026-12-10), against predictions ac020d2

Data: lexifina/tax-code-search da575c73 (findings/issues.jsonl, CC0; in data/lexifina, git-ignored). Levadura:
results/cfr-usc-citations-v2-2025.jsonl, broken at USC release 119-4 (in force at the CFR's date).

| | Result | Prediction |
|---|---|---|
| L1 | 168 of 1,675 levadura-broken sections (10.0%) also carry a Lexifina US-CFR finding, any status (114 confirmed, 139 withdrawn findings among them) | **miss** (< 5%) |
| L2 | 6 of 398 confirmed US-CFR findings (1.5%) mention the statute | **hit** (< 10%) |
| L3 | 19 of 30 sampled confirmed dead-references (63%) fall in sections levadura flags; all 30 are reg-to-reg | **miss** (< 20%) |
| L4 | 5 of 14 scorable (36%) | **miss** (≥ half) |

L1 reads as co-location, not shared findings: section-level matching was the stamped rule, and L2 shows Lexifina's
US-CFR findings are almost all references between regulations. Base rate: Lexifina flags 511 of 6,137 sections
(8.3%), so stale-citation sections are only mildly enriched (1.2×). **The two efforts find different faults.** Stale
citations from regulation to statute, levadura's first finding, are almost absent from Lexifina's public set.
Section parsing: `§ <part>.<section>` from `provision`; 9 findings had no parsable section.

## L4 (2026-12-10)

Population: 23 non-withdrawn US dead/repealed-reference findings citing the IRC. **First pass invalid, declared:** my
parser counted Public Law section numbers (1409, 13401, 70423…) as Code sections and scored 14/23 "dead". Fixed to
read only `IRC s.` references as targets (every reference after the first, which is the citing one).

**Result: 5 of 14 scorable (36%) have a target that levadura's 26 USC 119-110 shows as absent or repealed. 9
unscorable (no IRC target parsed). L4 (≥ half) missed.**

Why: most of Lexifina's "dead" references point at provisions that **still exist at their address but no longer say
what the citing text relies on** (DR-US-10: §163(m) relies on "the requirement of section 6664(d)(2)(A)", which still
exists, while the requirement moved in 2010). Levadura resolves addresses, so it calls them live; Lexifina's AI
reading resolves meaning. This is the banking crosswalk's lesson (obs-0178) again: addresses don't move, meaning
does. Address resolution is a lower bound on dead references.
L3 was scored below.

## L3 (2026-12-10)

Population: 325 confirmed US-CFR dead-reference findings, sorted by id; 30 drawn with
`random.Random(20261210).sample(...)`. Ids, parsed sections and flags in results/lexifina/L3.jsonl. Rule as given:
a finding is flagged if its CFR section (from `provision`) has broken > 0 at 119-4 or 119-110 in
results/cfr-usc-citations-v2-2025.jsonl. **Parser slip, declared:** a first regex cut sections at the first "(" (so
§ 1.263(a)-3 became 1.263) and matched none of them; fixed to strip trailing paragraph groups until the section is
found, before anything was scored. 4 of the 30 are outside levadura's file (3 are Title 19, Customs, which Lexifina
files under US-CFR; 1 is 26 CFR § 58.4501-5) and count as not flagged.

**Result: 19 of 30 (63%) flagged. L3 (< 20%) missed.** 19 findings fall in 14 of 25 distinct sections; levadura's
base rate is 1,697 of 6,137 sections (27.7%).

Not the scoring rule: by reading each title and provision, **30 of 30 are references between regulations, 0 are
regulation-to-statute** (23 within the same section, 7 to another section).

Reading: the miss is co-location, not agreement. None of the 30 faults is one levadura's instruments detect, but
Lexifina's dead references cluster in long, heavily amended sections (four draws from § 1.263(a)-3 alone), which are
the same sections that carry stale statute citations, so a section-level rule scores far above the base rate.
