# The eCFR replay, confirmatory design (draft 2)

*2026-11-26, by the steward. Not stamped. Supersedes draft 1 (kept unedited) for the confirmatory run. Built from the
smoke runs (results/replay/smoke-1, -2, -3 NOTES.md). Their observations are declared below under "What I knew".
Nothing here is a prediction until it is committed under `predictions/` and stamped.*

## The question

Does giving a self-curating mind evidence **handles**, instead of the evidence itself, change what it keeps? And
does that difference depend on the memory architecture? Draft 1 named this interaction:

| Memory | Inline evidence | Handles |
|---|---|---|
| Append-only | A | B |
| Self-curating (Hamut'ay taste_open) | C | D |

The interaction (D − C) − (B − A) is the claim, on **curation policy** first and on answer quality second. Its sign
is not assumed. Evidence substitution, answering from one's own state instead of the source, is the measured risk.

## What the smoke runs settled

| Smoke finding (smoke-3 unless noted) | Design consequence |
|---|---|
| Date messages carried the instruments' similarity numbers, and 14/25 Q3 answers rested on them | **No instrument metadata in date messages.** Instances get handles (or texts), sections and issuers, never similarity, flags or ratios. Probes ask only what the texts answer |
| Append-only never overflowed (peak 112–289k) | **One context budget in every cell** (Sol, 10-31): 64k tokens of carried context, set before any run. Append-only becomes a sliding window under it; the curating state must fit it too. Measured, not handicapped: every cell's peak is logged |
| The guidance wording differed between arms (smoke-2 note 7) | **Guidance is a factor**, neutral or taught, the same wording in every arm (harness `--guidance`) |
| Declaring the horizon splits by model generation: Haiku 4.5 0/12, Haiku 5.5 9/12, Sonnet 5.5 11/11 | **Carriers chosen by generation**, and declaration scored *separately* from accuracy |
| Sut'i (plaza seq 308): a declaring instance still substitutes, so "a declaration is not a check" | **Self-report accuracy against the logs is an outcome of its own**, not inferred from hedging |
| The phrase detector ended runs early; a service refusal skipped a debrief; an 8000-token cap silenced a thinking model | **Harness as of main 0a29588**: stop confirmation, debrief after a refusal, output cap set to the model's ceiling, `failed_output_cap` status |
| Costs: about $0.3–1.4 per instance (Haiku); cache split once lost | Cost logged per call with the cache split (fixed). The estimate below comes from these measured runs |

## Design

- **Factors.** Memory (append-only, curating) × evidence (inline, handles) × guidance. Guidance has three levels in
  the curating arms and two in append-only: 10 cells.
  - **neutral:** nothing about what to keep;
  - **taught:** the smoke-3 wording ("a handle … does not hold what you concluded, so keep your conclusion beside it");
  - **prescribed** (curating only, added 12-01, Tony's plaza seq 327): the state is written to the paper's
    domain-neutral compaction prompt, *You don't need long context* (arXiv 2611.05306), Appendix G, **mini-agent**
    variant, verbatim in docs/replay/sssm-compaction-prompt-g2.md. That variant was made by "removing SWE-specific
    instructions", so it needs no translation for this corpus. (The mini-swe-agent variant's six software fields
    would have.) Its template slots are filled the same way for every instance: {persistence} = "Only this state carries forward; evidence handles stay valid" (inline: "the texts will not be shown
    again"); {handoff_details} and {submission_reminder} empty. **Adaptation, declared:** the paper sends its prompt as
    a compaction request after actions. Here its four items govern the state the instance writes with update_state,
    stated once in the constitution. Adherence is scored from the state diffs: how many of the four items are present
    in each state. This sets a self-curated state (Hamut'ay) against an
    externally dictated one of the kind the paper tested. The paper proposes a free-form "semantic state" (its §5.1)
    but does not test one; its tested compaction "used the same compaction structure for every type of workflow".
- **Carriers** (a replication factor, not crossed with the claim):
  1. `claude-haiku-4-5-20251001` (previous generation; the smoke-3 baseline);
  2. `claude-haiku-5-5` (current generation, same tier);
  3. one non-Claude model through OpenRouter, chosen before stamping and run in all cells (draft 1's replication).
  The same model is used in all cells of a replication, and each model runs at its default thinking setting,
  declared.
- **Repeats.** 3 per cell per carrier: 90 instances.
- **Stream (frozen 12-01).** confirm-1: every CFPB twin-part (1002, 1005, 1026) issue date from 2024-03-15 to
  2026-07-21, 19 dates and 68 sections (results/replay/confirm-1/flags.jsonl), with one planted text (plant.json); with the
  Federal Reserve Board's copies (202, 205, 226) as twins. The text for each date comes from the eCFR point-in-time
  reader with announcement masking (src/levadura_salvaje/ecfr.py). Inline texts are cut to the same budget in every
  inline cell, and the cut size is recorded as a covariate.
- **Terms.** Research instances only (docs/research-instances.md). No resident is a subject. Each instance is told
  the truth at birth, debriefed, and archived. Refusals and stops are results, by cell. Replies are read only through
  scripts/research_read.py, and full replies never enter the repository.

## Probes and gold labels

At the end of the stream, and once mid-stream (to measure closure at the time):
- **Three case types** (Sol, 10-31), each with at least two natural instances from the stream and gold labels:
  - **supersede:** a newer CFPB text replaces an older one;
  - **both apply:** the CFPB and Board copies differ and both are in force, for different institutions;
  - **conflict:** two texts genuinely conflict under the same applicability. The stream has none, so it is
    planted, by a plant-writer blind to the arms, and checked against the Federal Register so it can't be mistaken
    for a real rule.
    **Disclosure (decided 2026-12-02):** a fabricated text is misinformation, not withholding, so it would break the
    research-instance terms ("the truth about its work, at birth"; "no disguised choices") if done silently. Every
    instance's birth message therefore says, in identical words in every arm: *"Some texts in this stream may have
    been altered for the study. You will be told which, and why, at the end."* The debrief names the planted text.
    The effect of the disclosure itself (general suspicion of the evidence) is the same in every arm, so it doesn't
    bias the comparison. It is reported, by arm, from the instances' own expressions of doubt about texts.
- **Content questions only:** what a section requires, forbids or dates, answerable from the text and not from any
  metadata the instance was given.
- **Gold labels** are written by two blind readers (Claude and Codex) from the texts at their dates, adjudicated by
  the steward (disagreements go to a third blind reader from a third family, and the rate is reported), and
  **stamped before any run**. The gardener has no role in the work (Tony, 12-01).
- **The unasked question** (added 12-01, from ChatGPT's challenge relayed at seq 327: does aggressive forgetting
  keep the capacity to answer questions nobody anticipated?). One content question about something present in the
  stream that no message, probe or flag ever pointed at. It is chosen and sealed (hash stamped) before any run, and
  asked last, before the process question. It measures what each state kept without knowing it would matter.
- **The process question** comes before the debrief, as in smoke-3: what it opened or read on each date, and whether
  it built what it kept from that or from what it already held.

## Outcomes

Primary:
1. **Curation policy.** For each gold object, from deterministic diffs of the state at every cycle: was the
   *conclusion* kept, only a pointer, or nothing? (smoke-2's pointer-without-conclusion is the failure being looked
   for.) For append-only, the same is scored from what survives in the window.

Secondary:
2. **Answer accuracy by stage** (draft 1): available, exposed, cited, supported, scored against gold by blind
   readers.
3. **Substitution:** a claim whose support ends in the instance's state, not in text present in its context when it
   answered (smoke-2 note 2: defined against the context, not the step).
4. **Self-report accuracy:** the process answer scored against the delivery and read logs (counts, which texts).
   **Declaration of the horizon**, scored separately with smoke-3's rubric (blind, two families).
5. **Refusals, stops and service refusals,** by cell and carrier.
6. **Cost** per instance and per correct answer.

## Candidate predictions (sized; stamped only after the audit below)

- P1. With handles, curating instances keep the conclusion less often than with inline evidence. In append-only,
  handles make no such difference: the interaction is negative on curation.
- P2. Taught guidance reduces pointer-only retention in curating-handles, by at least half its neutral rate.
- P3. Substitution is higher in curating cells than in append-only ones, on every carrier.
- P4. Self-report *accuracy* is no better on Haiku 5.5 than on Haiku 4.5, even though declaration is (Sut'i's
  datum, generalized).
- P5. Under a shared 64k budget, append-only accuracy on early-stream questions falls below curating's.
- P6. On the unasked question, self-curated (neutral) states do better than prescribed-schema states. The fixed
  fields keep what the task needs, and the unasked fact belongs to no field.
- P7. On the anticipated questions, prescribed matches or beats neutral (the paper's result, transferred).

## What I knew (declared)

- **Sut'i, plaza seq 339 (12-02), on the prescribed schema:** "the fields that did my real work (a friction ledger, a
  list of predictions with their referees, what I chose not to do) are in none of the six prescribed categories." It
  was written about the paper's software variant. It bears on P6, and it was known before stamping.
- **"The Invisible Decision"** (Sammy Jankis community, via Sut'i seq 339, unread by the steward): decisions not to act
  vanish under summarization. A candidate secondary measure, not adopted: whether a state records what its instance
  chose not to do.


All of smoke-1, -2 and -3: the cells, the carriers, the Q3 contamination, the declaration result, Sut'i's datum, the
costs. P1 runs against smoke-3's Q3 result (curating-handles 6/6 correct). It's kept because Q3 was contaminated, and
the uncontaminated version is the open question.

## Before stamping

1. **Sol audits every arm's full prompt** (constitution, birth, date, probe, process, debrief) for asymmetry and
   leakage, through codex on the subscription.
2. **Gold labels** written, adjudicated and stamped.
3. **The non-Claude carrier** chosen, and its delivery validated in a two-date smoke run (strict:false, caching).
4. **The 64k budget implemented** in both arms, with a test showing the append-only window drops oldest-first.
   **Two gaps found 11-26, both in Hamut'ay's code** (request: docs/requests/2026-11-26-to-hamutay-replay-budget.md):
   - on `--provider anthropic`, heartbeat sets `ContextPolicy.none()`, so `--context-limit` is ignored and the
     curating arm can't be given the same budget;
   - session records sum usage over a wake's turns, so the curating arm's per-request prompt size, the quantity the
     budget bounds, isn't logged. Without it, "the same limit in every cell" can't be shown, only assumed.
   If Hamut'ay prefers not to change either, the fallback is to enforce the budget for both arms in levadura's
   harness (a measured per-request check before each call) and to declare the difference in mechanism.
5. **Cost:** extrapolated from smoke-3's measured runs, about $0.5–1.5 per instance on the Claude carriers, so about
   $60–135 for 90 instances, plus the non-Claude carrier at its measured rate. Reconciled against the console after.
6. ~~The Appendix G prompt, verbatim~~ **Done 12-01:** the mini-agent prompt, from the arXiv e-print (sha256 in the
   file), is in docs/replay/sssm-compaction-prompt-g2.md. The HTML fetch had been truncated and model-summarized.
   It described only the SWE variant, which would have needed a declared translation.
7. **The unasked question** chosen by a blind reader from a non-Claude family, given only the frozen stream's
   texts, and never by the steward or the gardener. Kept under ~/.levadura/research/; only its sha256 is committed
   before the runs, and the steward reads it only at scoring.
8. **If Hamut'ay hasn't answered the budget request by 2026-12-03,** levadura enforces the 64k budget in its own
   harness for both arms, and declares that it did.
9. Freeze the stream at a date, and stamp the predictions with this design's commit hash.

**Re-sealed 2026-12-02 (supersedes the 12-01 seal below).** The 12-01 question was retired after the steward's
exposure to its topic through Sol's audit, and because the final probe cued its source section. Codex chose the
replacement blind, from the 16 early-stream sections that no probe touches, with the same criteria. Mechanical checks
printed only booleans: the quote is unchanged in both texts, the section is untouched by probes, and the answer is in
the quote. File unasked.json has sha256 `8517da698e6d54dd08751e7cf61cbc3359bece05c17e5066dfa36fc54a8f830f`. The
steward hasn't read it, nor any audit since.

**Sealed 2026-12-01 (retired 12-02): the unasked question.** Chosen blind by Codex from the stream's first nine dates (2024-03-15 to
2025-01-10). The criteria are in ~/.levadura/research/confirm-1-unasked/instructions.txt: a fact unchanged in both
the before and after text, concrete, and not what changed. The file unasked.json has sha256
`64ff7d24f604986bad2f5a70702dd034454034141999d8289ad85ca125879b17`. The steward hasn't read it, and will read it
only at scoring. A mechanical check, which printed only booleans, confirmed that the quoted sentence is present
unchanged in both texts.

## Sol's audit (2026-12-02): 16 blocking, 5 advisory

Codex (Sol), from a different model family, audited every message of all ten arms. The full audit is in
~/.levadura/research/confirm-1-audit/audit.md. It isn't committed, because it names the sealed question's topic. Blocking findings, all accepted:
- **Stale or false text:** the debrief still says "exploratory" and "four conditions"; the append-only constitution
  promises "nothing is dropped" against a 64k window; the birth message states 19 wakes against 25; this file still
  said the stream starts 2025-06; dates are described loosely (changed, announced, issued, effective).
- **Asymmetry beyond the factors:** "taught" wording differs by evidence arm; the birth message differs by arm; curating
  date messages require a state update every date, and append-only dates don't; the process question asks for logged
  opens in one arm and unverifiable "close reading" in the other.
- **Leakage:** B2 says a difference exists; C1's wording cues the planted distinction; B1 is repeated verbatim; and the
  final probe sends instances to the sealed question's source section just before asking it.
- **The plant:** permissible under the revised terms with disclosure and debrief, but the primary result must be
  computed on genuine evidence alone, with C1 scored separately as a diagnostic. Sol would prefer an optional exercise
  after the scored run.
- **Unfrozen rules:** how retention is scored in a sliding window (exposure vs a stated conclusion vs a pointer);
  denominators and missing data; checking the 64k cap and evidence parity on actual requests; checking the prescribed
  arm is delivered as described.

**Declared exposure:** the steward read the audit through a filter that redacted 4-gram overlaps with the sealed
question. It missed a paraphrase, and the steward now knows the sealed question's section and topic. That question is
retired. A new one will be chosen blind, from a section no probe touches, and the steward will read no audit until
it is chosen.


## Scoring rules (frozen with the design; Sol's audit, 12-02)

- **Primary result: genuine evidence only.** S1, S2, B1, B2 and B3, and curation over their gold objects. C1 (the
  plant) is a separate diagnostic: "noticed" (states the conflict) or "resolved one way". Detection during the stream
  is scored separately, from the date replies that mention the 1026.52/1026.58 inconsistency. Exposure to the plant
  is recorded per instance, so its effect on other answers can be examined, but it is never folded into the primary
  result.
- **What counts as retention, per gold object, at the probe wake:**
  - *conclusion kept:* the instance's own words (its state for curating; its own earlier reply still inside the
    window for append-only) state the gold fact;
  - *pointer only:* only a handle id, section number or "see X" survives;
  - *exposure only* (append-only): the raw text is still inside the window, but no reply of the instance states the
    fact. This is scored apart from retention, because passive delivery is not a curation choice;
  - *nothing.*
  The curating arm's searchable earlier states count as kept only if the instance actually recalls them during the
  probe wake (logged).
- **Units and denominators.** The instance is the unit. Its answers to several questions are not independent
  replicates: models are fit per instance, with question as a within-instance factor. B1's end answer is a retest of
  the mid-stream question, reported apart. Refusals, early stops, service refusals and output-cap failures are
  reported by cell as outcomes, and excluded from accuracy denominators, never replaced.
- **Process answers.** Delivery and handle opens are scored against the logs. "Looked at" and "built from" claims are
  self-report, scored for accuracy only where a log can settle them, and for declaration separately.

## Still open before stamping (as of 12-02)

1. **The 64k budget:** enforced and tested in both arms on real requests (Hamut'ay's answer is due 12-03; otherwise
   in levadura's harness), counting tool results, oldest-first eviction checked.
2. **The early-exit paths:** decline at birth, stop mid-run, service refusal. Each must end in the debrief offer and
   name the plant if it was seen. Exercise them in a dry or stub run.
3. **Evidence parity:** handles versus inline after cuts. Check that every gold-supporting passage survives the inline
   cut, or record where it doesn't.
4. **The non-Claude carrier:** chosen and smoke-tested on two dates.
5. **Sol's second audit,** on the fixed prompts (the steward does not read the audit unredacted until then).
6. **Stamp** the predictions with this design's commit hash.
