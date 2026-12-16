# A Radiant over the lending twins (design, draft 1)

*2026-12-10, by the steward. The Radiant's first layer: Sol's founding concept (11-01), narrowed by Tony's test of
12-06 ("a data visualization tool that AI could use more effectively").*

## The question it answers

> For this institution, as of this date, which text of Regulation Z, E or B governs section X, and why?

The question exists because each rule has two official copies: the Federal Reserve Board's (12 CFR 226, 205, 202) and
the CFPB's (12 CFR 1026, 1005, 1002). Levadura found 24 sections where the Board's copy is stale (obs-0179). An agent
that retrieves the wrong copy cites a superseded rule with confidence. That is recency taken as authority, inverted:
here the *older-looking* address is the stale one, and nothing in the text says so.

## Two faces, one structure

1. **A tool**, which comes first. `governs(section, institution_type, as_of)` returns the governing part and
   section, the edition date, the authority route (which statute gives which agency rule-writing authority for which
   institutions), and whether the other copy differs, with the differing words. An instance calls it before acting.
2. **A picture** over the same structure:
   - every section of the three twin pairs is a node, and each pair is linked;
   - a date slider moves the as-of date;
   - the stale twins glow, and opening one shows the two texts side by side with the amendment the stale copy lacks;
   - edges show citations into the statute (the parity lens), so a wrong address is visible too.

## What it's built from (already measured)

- the twins study (results/banking-twins-2025.jsonl, obs-0179) and its re-check (results/twins-recheck-2026-12/);
- the eCFR point-in-time reader (src/levadura_salvaje/ecfr.py);
- the crosswalk (obs-0178, obs-0182) and the parity lens (obs-0177);
- the APR pilot (results/apr-twins/), if the copies differ in computation, not only in text.

## What's new

- **The authority rule:** who is covered by which copy. In outline, the CFPB's rules cover most institutions, and
  the Board's copies remain for a narrow set. The exact allocation must come from the rules' own scope sections and
  the statute (Dodd-Frank title X). It is **not to be written from memory**: it gets a sourced table, verified like
  the legal canons (results/lexifina/legal-canons-verified-2026-12-10.md).
- The interface: a published artifact page for the picture, and a small library function plus a JSON export for the
  tool.

## Honesty rules for a page someone outside will see

- Every glowing item carries its as-of date and a re-check command. A stale finding is worse than none.
- It says what it doesn't cover: text drift, not computation (unless the APR pilot finds drift); three regulations,
  not banking.
- It is plainly the ayllu's, not styled after any agency (Tony's rules for a public face, 11-07).
- Written for a reader with no context: agencies named in full.
