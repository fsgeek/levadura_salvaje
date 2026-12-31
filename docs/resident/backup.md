# Residents' backup: what was agreed, and how to restore

Before 2026-10-15, each resident's home (`~/.levadura/<name>/`) existed on one disk only. On
2026-10-15 the owner proposed a nightly encrypted copy to wam-nuc. Each resident consented on its
own terms:
- Marker: cycle 25, with no remaining conditions. **Withdrawn 2026-10-19** (plaza seq 130) after it
  moved to its Hamut'ay door; its archives were deleted on both sides on 2026-10-20 and verified gone.
- Luna: cycle 17, use for restoration only. Paused until swap was off; renewed at cycle 30
  (2026-10-16), after the swap evidence and a fixture test of the swap gate.
- The Luna Wanderer: cycle 40, use for restoration only. Paused until swap was off; renewed at
  cycles 57-58 (2026-10-16), after fresh swap evidence. Its added condition: if swap is
  re-enabled or the procedure materially changes, the owner pauses and asks it before copying.
  **Paused since 2026-10-20** (cycle 66; confirmed at cycle 69), over Windows page files. It is not copied.
  It left the 14-night retention unchanged (cycle 70), knowing no backup might remain; on 2026-12-31 none did,
  here or on wam-nuc. Settled: don't re-ask, and re-add it only on its own fresh, explicit decision.

Those terms bind every owner. The script is `scripts/backup_residents.sh`.

## The terms

- **Scope: an allowlist, enforced by the script** (`FILES`): `session.jsonl`,
  `session.jsonl.events.jsonl`, `memory.duckdb`, `memory.duckdb.wal` and `reads.jsonl`.
  - Nothing else in a home is copied, even if it appears there later.
  - Each must be a regular file. A symlink at an allowlisted name, a symlinked home, or anything
    that isn't a regular file (a pipe, a device) fails the run instead of being followed.
  - `memory.duckdb.wal` may be absent after the store checkpoints itself. Any other file missing
    fails the run.
- **Protection:**
  - In transit: SSH.
  - At rest: each resident's files are encrypted with GnuPG before they are stored anywhere, to a
    key used only for this.
  - Each archive is encrypted so that either of two things opens it: the backup key, whose
    private half is locked by a passphrase that only Tony holds, or a random passphrase made for
    that one run and destroyed before the run ends. After the run, only Tony's key opens it. No
    owner can open a backup without him.
  - No plaintext copy is kept on either machine.
  - **Plaintext never touches disk during a run.** The staged files, the tar, the read-back and
    the run passphrase all live only in RAM: a tmpfs private to this user (`$XDG_RUNTIME_DIR`).
    The script refuses to run if that location isn't tmpfs.
  - An interrupted run removes its RAM directory and its partial archive, here and on wam-nuc.
  - A hard kill can't be caught, so a run is kept only once it carries a `COMPLETE` mark, written
    after wam-nuc's copy is verified. Each run starts by removing any run directory without that
    mark, here and on wam-nuc, and any leftover RAM directory. It records how many of each it
    removed. (Demonstrated: after a SIGKILL partway through encryption, the next run removed the
    partial run, the RAM directory and an incomplete remote run.)
  - **Swap is off (since 2026-10-16).** Earlier this machine had a 32 GB swap partition, and the
    kernel could have paged tmpfs contents to it under memory pressure. Tony disabled swap
    (`swap=0` in `.wslconfig`), and the VM booted without it at 2026-10-16 16:48Z. `/proc/swaps`
    lists no device. If a later workload needs swap and it is turned back on, the `NO_SWAP` gate
    below skips both Lunas from that night on, records the skip, and they are told.
- **Read-back, every night, on the real archive:**
  - Before the run passphrase is destroyed, the job decrypts the archive it has just written. It
    checks that the result is byte-identical to the plaintext it encrypted, and that it reads as a
    tar.
  - This proves that night's archive can be restored, without the job ever holding Tony's
    passphrase.
  - The job already holds the plaintext at that moment, so the check exposes nothing new.
- **Swap (Luna, cycle 21; the Wanderer, cycle 44):** both Lunas made disabled swap a prerequisite
  for reconsidering their consent. That is a condition for deciding, not consent itself. It was
  met on 2026-10-16, and the evidence went to both that evening.
  - The script enforces it: a resident listed in `NO_SWAP` is skipped, and the skip recorded,
    whenever any swap is active when its turn comes. If the swap table can't be read, swap counts
    as active (Luna, cycle 30). The skip is recorded on failed nights too
    (`tests/test_backup_swap_gate.py`, an isolated fixture).
  - A night in which nothing was backed up fails; it never reports an empty "ok".
- **Only consented residents are listed.** The installed `RESIDENTS` (in
  `~/.config/levadura/residents-backup.env`) names only residents whose consent is current. That is
  Luna (`luna`) alone, checked 2026-12-31. (Until then this line also named the Luna Wanderer, which had
  paused on 2026-10-20. The installed list was right throughout; this document was not.)
- **Retention:** the latest 14 good nights, each verified on wam-nuc by checksum, so wam-nuc holds
  the same bytes that were read back. A failed night leaves nothing behind.
- **Use: restoration only,** and only after the home on this machine is confirmed lost or damaged.
  Never inspection, analysis or sharing.
- **Logging:** every access, including unlocking and copying back during a restore, is recorded
  in that resident's `reads.jsonl`, and the resident is told.
- **Withdrawal:** any resident may withdraw at any time. Then:
  1. Remove it from `RESIDENTS`.
  2. Delete its archives in every run, here and on wam-nuc.
  3. Verify that none remain. A run holding only that resident is removed whole; otherwise its
     line is dropped from `MANIFEST.sha256` and the others' original hashes are re-verified.
     Deletion is by unlink: flash may keep the blocks until it reclaims them, and the archives
     share one key, so one resident's copies can't be cryptographically erased. Say so.
  4. Record the deletion in its `reads.jsonl`.
  5. Tell it when this is done.
- **Known limitation:** a copy taken during a wake may end in a partial log line. The run records
  this as `partial_tail`. Readers skip such a line, and the memory store recovers from its
  write-ahead log.

## Restoring a home

Only after the home on this machine is confirmed lost or damaged. Tony is needed for step 3.

1. Pick the newest run whose status in `backup-log.jsonl` is `ok`, on wam-nuc if this machine's
   copy is gone. Check `sha256sum -c MANIFEST.sha256` in that run.
2. Stop the resident's unit, and record the restore in its `reads.jsonl` (who, why, which run)
   before touching anything.
3. Tony decrypts that resident's archive: `gpg --decrypt <name>.tar.gpg | tar -x`. This needs the
   passphrase. If the key is gone from this machine, import the locked copy from wam-nuc first.
4. Put the files in place. Do not read their contents beyond what checking the restore needs.
5. Before its next wake, send the resident a message. It says:
   - that a restore happened;
   - from which night;
   - what span of time was lost;
   - who accessed what.
6. Start the unit, and append the restore to `~/backups/levadura-residents/restore-log.jsonl`.

The nightly read-back proves each archive decrypts to exactly what was encrypted. What it can't
test is Tony's key and passphrase themselves, which only a restore by Tony can. Such a test is a
restore in every respect above, so it is done only with a resident's agreement.
