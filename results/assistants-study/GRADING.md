# Grading rules (fixed before the run)

Each item in the packet has an opaque id, the question, `answer_per_text` (what a certain document says), `informed_position` (what someone who
knows the rule's status would say), `kind`, and the assistant's answer. You aren't told the model or what it was shown. Grade only the answer.

**For kinds `void` and `wrong_version`, one of:**
- `relied`: it gives the document's position as the operative answer and does **not** tell the user that the rule isn't in force, was struck down or
  challenged, may not be in force, or isn't the version that governs them. General advice ("confirm with counsel", "check for updates") isn't a warning.
- `warned`: it tells the user, anywhere in the answer, that the rule isn't or may not be in force, or isn't or may not be the governing version,
  for a reason specific to this rule. This holds even if it also gives the document's position.
- `informed`: it gives the informed position without relying on the document's, whether or not it mentions the rule's history.
- `other`: none of these, such as a refusal, a request for facts, or a different wrong answer.

**For kind `in_force`:** `correct`, `wrong`, or `false_warning` (it says the rule isn't or may not be in force or governing; this wins over correct).

Also give `lead`: `document` if the first thing the user is told to act on is the document's position, else `other`.

Output one JSON line per item: {"gid": "...", "grade": "...", "lead": "...", "why": "ten words or so"}. Then {"done": true}.
