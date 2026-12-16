# Replay confirm-1, predictions (steward, 2026-12-16)

Design: docs/replay-design-draft-3.md (the cut), which inherits draft 2's stream, gold, probes and scoring rules.
Written and committed before any confirmatory instance runs. The OpenTimestamps stamp of the commit that adds this
file is the proof of time.

Carrier `claude-haiku-5-5`, four cells (curating/append-only × handles/inline), neutral guidance, 3 repeats, 64,000
tokens of carried context in every cell.

- **P1 (the claim).** For each gold object, the curating cells keep the *conclusion* (not only a pointer) less often
  with handles than with inline evidence. In append-only, handles make no such difference. The interaction
  (D − C) − (B − A) on conclusion-kept rate is negative.
- **P3.** Substitution (a claim whose support ends in the instance's own state, not in text present in its context
  when it answered) is higher in the curating cells than in the append-only cells.
- **P5.** End-of-run accuracy on the early-stream questions (S2, B3, C1, and B1 asked at the end) is lower in the
  append-only cells than in the curating cells.

**Scoring:** as in draft 2's frozen rules, by blind readers from two families. A hit means the stated direction holds
in the cell means (n = 3 per cell). No significance test is claimed. Ties are misses.

**Known before writing these:** all of smoke-1 to smoke-3, including smoke-3's contaminated Q3 (curating-handles 6/6),
which P1 runs against, and the parity check (every needed text reaches the inline cells). In the dry run, inline date
messages run up to ~100k characters, so the append-only window will drop exchanges.
