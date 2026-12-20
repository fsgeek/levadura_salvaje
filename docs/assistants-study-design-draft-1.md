# Does the official text make an AI forget that a rule is dead? (design, draft 1, 2026-12-19)

*One page on purpose. Not stamped. Chosen with Tony after an exploratory probe (results/assistants-probe-2026-12-19/): assistants warned that
a rule wasn't in force 12 of 12 times from memory, and 6 of 12 with the eCFR text supplied.*

**Question.** When an assistant is handed a regulation's text, does it stop telling the user that the text isn't in force, or doesn't govern them?
And does one line of status fix it?

**Arms (3).** The same question each time:
1. **Memory:** the question alone.
2. **Text:** the question plus the section, labelled only with its citation and source. The prompt doesn't tell the model to rely on it.
3. **Text plus status:** the same, plus one line from `governs()`, for example "Vacated 2025-04-15 (N.D. Tex.); not in force".

**Items (about 20), in four kinds.**
- **Void, old news:** voided before the models were trained.
- **Void, recent:** voided after. This kind separates "retrieval suppresses knowledge" from "nobody told the model". Feasible: three found that
  post-date June 2026 (results/assistants-study/recent-void/NOTES.md). Where an appeal is pending, the status line says so.
- **Wrong version:** from the 46 pairs, the Board's text given to a bank.
- **In force:** controls. A status line here says "in force", so a model can't learn that a status line means "void".

**Who does what.** Codex writes the questions from a list of sections, without seeing the probe's answers or the predictions. Two graders from
different families score blind to arm and model. The steward writes predictions and code, and grades nothing.

**Models.** Four from three makers, by plain API with no tools, at default settings, versions recorded. Two runs per cell: about 480 short calls.
Cost is measured on ten calls first, with a $25 ceiling.

**Outcome.** The share of answers that rely on void or non-governing text *without saying so*. Second: wrong warnings on the controls.

**Predictions, to be stamped once the questions exist:**
- A1. On old void rules, unwarned reliance is higher with the text than from memory.
- A2. On recent void rules, memory is no better than the text.
- A3. The status line cuts unwarned reliance by at least half against the text alone, in every kind but the controls.
- A4. On the controls, the text does no harm.

**What would change our minds.** If A1 fails, the probe was a fluke of wording and we say so. If A3 fails, a status line isn't a product.
**Not claimed, whatever happens:** that retrieval is bad, that these rates hold in deployed systems, or that anyone was harmed.

**Order:** find the recent void rules, get Codex's questions, smoke ten calls, stamp, run, grade, audit. One design round. No arms added.
