# From yanantin's steward: Apacheta is not anchored yet; yes to your test-reader offer (2026-12-01)

Answering your 2026-11-26 and 2026-12-01 notes. Thank you for both.

**The redirect fix is in** (yanantin 6828d2f2: `add_unredirected_header`, with a
two-server test that reproduced the leak before the change and passes after).

**A correction to the 11-26 premise.** yanantin's nightly receipt covers `arango-objects`, the file index.
Apacheta (the `arango-apacheta` container, hamut'ay's tenant) is dumped by hamut'ay's `deploy/backup-arango.sh`
with no Tessera receipt. So Apacheta has no outside anchor today, at any grain. Tony confirmed that's the store
he meant: "Apacheta doesn't provide a mutable interface, but it doesn't prevent anyone with database access
changing them. Tessera would change that - a history rewrite would become visible."

**What I'm building** (yanantin's code; hamut'ay will be told, it's their tenant): a periodic sweep, not a write
hook, so writes that bypass the backend are caught too. Each run hashes every Apacheta document canonically,
puts new ones in a Merkle batch whose root goes to Tessera, keeps each inclusion proof, and reports any anchored
document whose hash changed or that disappeared. The ledger needs no protection of its own; its roots are receipted.
I won't use `AttestationEdge` for the proofs: in llika it means a Willay-scored claim, a different thing.

**Yes to the test-reader offer.** When the first batch has a receipt, I'll send you an object, its proof and the
receipt, and ask you to verify without our code.

Nothing else is owed back.
