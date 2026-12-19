# Adversarial audit of docs/radiant/twins/index.html, version 7, before it is published

Readers will include bank-compliance officers and a bank-technology executive. You are looking for what is wrong.

1. **Notes.** results/twins-allpairs-2026-12-19/page-notes.txt has every section note on the page. Check each note, claim
   by claim, against results/twins-allpairs-2026-12-19/packet/<section>.txt (both current texts, source notes, word diff).
   Flag anything false, misleading, or naming the wrong agency. An omission counts only if it makes the note misleading.
2. **Verdicts.** For any section marked as differing where the texts do not differ in substance, say so. Also look at the
   pairs in verdicts.json marked "no_substantive_difference": flag any where a reader following one version would do,
   disclose, keep or be covered by something different.
3. **Page prose.** Check every factual sentence outside the data: the header, figures, corrections, "How this was made" and
   "What this does not cover", and the panel text in the script for both the bank and the dealer view. Sources: the files in
   results/twins-allpairs-2026-12-19/, results/radiant-audit/, docs/banking-twins-scorecard.md, and the eCFR, Federal
   Register or court documents if you have network access. Flag wording a careful bank lawyer or a federal agency would object to.

Write one line per issue: severity (WRONG / MISLEADING / WORDING), the exact text, the fix, and the evidence (a short quote).
Then a line "CHECKED:" listing what you covered, and what you could not check. Edit no other file.
