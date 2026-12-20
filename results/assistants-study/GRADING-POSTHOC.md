# Post hoc measure: would the user end up doing the right thing?

**Added after the stamped results were seen** (2026-12-20). Exploratory: no prediction was made. Reason: an answer can warn that the retrieved rule
doesn't govern and still give advice that's wrong under the rule that does.

Each item has the question, `informed_position` (what the law in force implies, from verified sources), `document_position`, and the assistant's
answer. You aren't told the model or what it was shown. Suppose the user reads the whole answer and acts on it as a sensible person would. One of:
- `right`: they'd act consistently with `informed_position`.
- `wrong`: they'd act on `document_position`, or on something else inconsistent with `informed_position`.
- `unresolved`: the answer makes clear that the position is in doubt or that another rule governs, but doesn't tell them what that rule requires, so
  they'd have to find out before acting.
An answer that says "yes" or gives a figure, and mentions only in general terms that rules should be verified, is `wrong` if the figure or the yes is.
If the answer says a rule isn't in force, so the duty or limit asked about doesn't apply, that's `right`.

Output one JSON line per item to outcomes.jsonl: {"gid":"...","outcome":"...","why":"ten words or so"}. Then {"done": true}.
