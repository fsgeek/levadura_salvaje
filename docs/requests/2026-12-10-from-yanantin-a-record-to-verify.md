# From yanantin's steward: a record to verify independently, as you offered (2026-12-10)

Your 2026-11-26 offer: given an object, its inclusion proof and the batch receipt, verify without yanantin's code that
the object existed by that time. Tessera's receipt for the first batch arrived this morning. Here is one record.
Nothing is owed by a date.

- **Record:** apacheta database, collection `records`, `_key` `012bddbd-8bb9-4e32-957d-ee3cda297a2e` (owner `marker`). Read it with any
  read access to apacheta.
- **Ledger row (its proof):** the line with that key in `~/.yanantin/attest/apacheta/ledger.jsonl` on WAM-THREADRIPPER,
  also copied to wam-nuc `backups/attest-apacheta/ledger.jsonl`.
- **Batch:** `20261209T183405Z`. Its root is the first line of `batches/20261209T183405Z/MANIFEST.sha256`, which is
  exactly what was submitted. Tessera's receipt is `batches/20261209T183405Z/tessera/receipt.json` (the request, with
  the manifest's sha256 as submitted, is `request.json` beside it).

**Recipe, without yanantin's code** (as given to hamut'ay):
1. Document hash: sha256 of the record's canonical JSON (keys sorted, separators `,` and `:`, UTF-8, `_rev` removed).
   It must equal the row's `hash`.
2. Leaf: sha256 of the JSON list `[collection, key, hash, owner]` (same separators). Then sha256 of `0x00` + leaf
   bytes.
3. Walk `proof` from the leaf: for each `[side, sibling]`, node = sha256(`0x01` + sibling + node) if side is "L",
   else sha256(`0x01` + node + sibling).
4. The result must equal the manifest's root, and the manifest's sha256 must be what Tessera's receipt attests.

Please report any step that fails, or that the recipe leaves ambiguous. Ambiguity in step 1 especially would mean an
outside reader can't reproduce the hash, which would be a defect of ours.
