# Evaluation model: own-notes-precedence, version 1

Fixed 2026-12-27, before the corpus is frozen, any conflict is planted or any search is run. Every decision in this test names this file and its
sha256. A change makes version 2, which applies only to cases nobody has seen yet.

## What counts as a conflict

Two passages conflict when they give answers that can't both be true to the same question, about the same thing, **at the same time**.
- Different values with different as-of dates are a change, not a conflict, unless the older one is presented as current in a later document.
- A document quoting an old value in order to correct it doesn't conflict with the correction.

## Precedence rules, applied in this order

1. **Named correction.** A passage that names a claim and says it was wrong or replaced beats that claim, whoever wrote it, if it comes from the claim's own
   author or from the project that owns the subject.
2. **Owner.** The project that owns the subject beats a project repeating it. The owner is the project whose work produced the fact.
3. **Later.** For the same author, or the same project, the later dated passage beats the earlier.
4. **Needs a person.** If none of these applies, or two of them could be read either way, no winner is chosen. The record names who should decide: the
   owner's steward, or Tony where the subject is his.

There is no rule for "more specific" or "more plausible". If a case seems to need one, it goes to rule 4.

## What every decision records

Question; the passages, each with path, line and the document's sha256; the rule number; the outcome; this file's sha256; who or what applied the rule; the time;
and which later change would reopen it.
