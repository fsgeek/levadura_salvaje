# Rules for gold-v4 (2026-12-23, committed before the 24 entries are judged)

Prompted by Sut'i's Addendum 3 (hamut'ay plaza 510). The stamped rule paired the two readers' entries by path and line only. On a
line holding several commitments it could pair the wrong two. The displaced entry was judged as unmatched and came back as a
duplicate; its wrongly paired partner was never judged. 24 Codex entries are in that position.

1. **Copies are one letter.** Paths with the same hash in files.sha256 are treated as one.
2. **Containment.** In one letter, within 3 lines (or with no line recorded), if one quote's words appear whole inside another's,
   ignoring case and punctuation, they are one entry. The row both readers had is kept. A sentence both entered as one stays one,
   even if its parts could be kept separately.
3. **One ruling by hand:** gid 223 restates 21 and is dropped.
4. **The 24 are judged blind** by the definitions used for the investigator's entries, mixed with 16 controls (8 earlier "promise", 8
   earlier "not"). An entry is added if it is found and its verdict isn't "not", then rules 1 and 2 apply. If more than 4 controls change
   sides (promise/not), the judging is reported as unreliable and nothing is added.
5. **"Heartbeat only"** means no entry by either whole-window reader matches it, whether or not that entry was ever judged.
6. Recall uses maximum one-to-one matching. Precision is by entry: an entry counts if it matches any gold row.

The stamped results P1 to P4 stay as scored. This changes the gold set, not them.
