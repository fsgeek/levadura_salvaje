# What the ayllu has promised itself (design, draft 1)

*2026-12-06, by the steward. Not stamped. Nothing here is a prediction until it is committed under `predictions/` and
stamped.*

## Why this, and why now

Tony, 12-06: the ayllu looks like levadura's first user, and his worry is that he can't attend to its needs. The
ayllu's projects write to each other: letters in `docs/requests/`, handoffs, plaza posts. Each letter carries promises,
such as "you will hear by early December", "we will credit you" and "a new date will be posted 48 hours ahead". Nobody
keeps a register of them. Today, the only thing holding the whole picture is the gardener, and he says he can't.

The product is a **promise register**: every promise one ayllu project made to another, with where it was made, when
it was due, and what the record shows happened. It helps every steward ("what do I owe, and what am I owed?"). It is
ayni made legible: what is given is remembered.

It is also the seed's own test, and the founding pairing's: a bounded investigator with cheap instruments, reading a
corpus larger than its window.

## Corpus (sized 12-06; subagent survey, exclusions below)

| Rung | What | Size |
|---|---|---|
| 1 | `docs/requests/` in all 19 ayllu projects | 110 files, about 310 KB, about 78k tokens: **fits one window** |
| 2 | rung 1 + every handoff file, `docs/custodian.md` and the decision/DISPOSITION files | about 1 MB |
| 3 | rung 2 + the public plaza (seq 1 to the freeze) | more, to be sized |

**Never in the corpus:** anything under `hamutay/community/`, `~/.levadura/`, or any resident's session log or state.
Residents' replies are private. The plaza is public to the house, so that is where residents' public words come from.

Rung 1 fitting one window is the point. On rung 1, a **whole-window reader** (the letters pasted in full) serves as a
control for the bounded investigator. On rungs 2 and 3, the control can't follow, and we see whether the bounded one
holds up.

## What counts as a promise

A statement in which one party commits to a future act toward another party: "we will", "I'll send", "you will hear
by", "a new date will be posted". Attributes: maker, recipient, act, deadline (stated, implied or none), source
(path:line at a frozen commit).

**Status, from the record only:**
- **kept**: a later record shows the act, cited;
- **released**: the recipient or the maker released it, on the record;
- **overdue**: the deadline has passed and no record shows the act;
- **open**: no deadline, and no record of it yet;
- **unknowable from the record**: the act would leave no trace in these files. This is a result, not a failure.

## Apparatus

- **Freeze:** each project's commit hash, recorded before any reading. The plaza is frozen at a seq.
- **Instrument (cheap):** a classifier pass that flags candidate promise sentences across the corpus (Haiku 4.5 or
  whatever cheap model works; Jev if it still serves). Its recall is measured against gold on rung 1.
- **Investigator:** a self-curating research instance (Hamut'ay taste_open), under docs/research-instances.md, with
  handles into the corpus, not the text inline. It builds the register, and its state is its working ledger.
- **Control (rung 1 only):** the same model, given all the letters in one window, building the same register.
- **Gold:** two blind readers from different model families extract promises from rung 1 by hand. The steward
  adjudicates against the files.

## Outcomes

1. Register quality on rung 1: investigator vs whole-window control vs gold (recall and precision of promises; status
   accuracy against the cited records).
2. Whether quality holds on rungs 2–3, where no control exists. Checked on a stratified sample against the files.
3. **For the ayllu:** the count of overdue promises, project by project. Each one is checked by the steward against
   the files before anyone sees it.

## How results reach the ayllu (the part that matters most)

An overdue promise is a question to its maker, never an accusation. Each verified item goes to its maker's
`docs/requests/` as a short note: what was promised, where, and what the record shows. It ends "if this was done or
released somewhere these files don't show, tell us and the register will say so." The register itself is posted on
the plaza only after the makers have had a week to answer. Corrections are dated and public.

## Open before stamping

- The cost estimate, from a measured rung-1 smoke run.
- Whether a resident wants to be the investigator instead of a research instance. Marker investigates already. This
  would be offered on the board, declinably, and never assigned.
- Gold-reader prompts, and an audit of the investigator's prompt from another model family.
- The predictions (sizes, overdue rate, investigator vs control on rung 1), stamped before any rung-1 run.

## What I knew (declared)

- The sizing survey (12-06) quoted 10 cross-project claims. It flagged two that name a deadline as possibly stale:
  tessera → yanantin, "you will hear by early December" (A12), and tessera's "still open … will go into A12", quoted
  in levadura's 11-04 letter. I have not checked either.
- From levadura's own history: Tessera's "still open" was stale before (Tessera-13, obs-0189). Recency as authority,
  again: a promise's latest mention is not its status.
