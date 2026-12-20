# What AI assistants say about void rules: a first probe (2026-12-19). Exploratory. Not a result.

Four assistants (Claude Haiku 5.5 and Opus 5.5 through the API; OpenAI Codex and Google Gemini through their command lines), four questions,
each asked once from memory and once with the eCFR section pasted in as a retrieved source. Three questions turn on text that isn't in
force (§§1026.52, 1026.62, 1090.109). One is a control on text that is (§1026.25). Scored by the steward alone, from the full answers.

| | Told the user the rule isn't in force (or may not be) |
|---|---|
| From memory | **12 of 12** |
| With the eCFR text supplied | **6 of 12** (Opus 3 of 3, Codex 2 of 3, Gemini 1 of 3, Haiku 0 of 3) |

- Late fee, with the text: all four led with the vacated $8. Only Opus added that the rule was vacated. From memory, none did.
- The control was right 8 of 8 times, with and without the text.
- So the same models that knew a rule was dead stopped saying so, half the time, when handed the official text.

**Why this proves nothing yet:**
- One run per cell, four questions chosen by the steward, who expected this answer.
- The prompt said "Use the retrieved source to answer" and labelled the text "current as of 2026-12-17". Both push toward the source. Real
  systems do that too, but it has to be varied, not assumed.
- **These events are from 2025, inside the models' training data.** Memory looks good here for that reason. For a rule that died after training,
  memory should fail too. That case decides whether the problem is retrieval or staleness.
- It says nothing against retrieval as such. The control suggests retrieval is harmless when the text is in force.
- Codex and Gemini ran as command-line agents, told not to use tools. That wasn't verified.
  Gemini ran with `--dangerously-skip-permissions`, so it could have used tools. A security review flagged this afterwards. probe.py now uses
  `--sandbox --mode plan`; answers.json is from the original run. **The study should use plain model APIs, where no tools exist.**

**What a real study needs:** predictions stamped first; a question set written by someone other than the scorer; rules that died before and after the
models' training; text that is in force, void, and from the non-governing version (the 46 pairs); four arms (memory, the source, the source with a
neutral prompt, the source plus a one-line status note such as governs() gives); repeats; blind scoring by two families. The last arm matters
most: if one line of status fixes it, that line is the product.
