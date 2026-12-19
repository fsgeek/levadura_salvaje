# Reading task: twin sections of Regulations Z, E and B (eCFR of 2026-12-17)

`packet/<cfpb section>.txt` holds, for one pair, both current texts (Federal Reserve Board and CFPB), their source
notes, and a word-level diff. Work from those files only. Don't rely on memory of the regulations. Don't open any
other reader's output (`reader-*.jsonl`).

**Task A, the pairs in `unflagged.json`.** For each, write one JSON line:
`{"task":"A","cfpb":"1026.19","verdict":"substantive|editorial|identical","copy_lacking_amendments":"board|cfpb|neither|both","note":"...","evidence":"a short exact quote from one copy that the other lacks"}`
- `substantive`: a reader following one copy would do, disclose, keep or be covered by something different from a reader
  following the other. Count scope and coverage differences, exemptions, amounts, time periods and definitions.
- `editorial`: the only differences are agency names, cross-reference renumbering, footnotes moved into text, style,
  or statutory-citation updates with no change in what is required.
- `note`: one or two plain sentences naming the main difference(s) and saying which copy has what. Name the copies "Board"
  and "CFPB", never A and B.
- If the only substantive difference is text from the 2024 overdraft rule (89 FR 106768, nullified) or the 2024 late-fee
  rule (89 FR 19128, vacated), say so in the note and set `"only_void_text": true`.

**Task B, every entry in `notes24.json`.** Each has the summary now on a public page. Check every claim in it against the
texts and write:
`{"task":"B","cfpb":"...","verdict":"accurate|inaccurate|incomplete","problems":"what is wrong or missing, or empty","note":"a corrected one- or two-sentence summary naming the copies Board and CFPB","evidence":"short exact quote"}`

Read every file; don't classify from the ratio. Write to the output file named in your prompt, then a last line
`{"done": true}`.
