Re-classify each item in /home/tony/projects/levadura_salvaje/results/promises/rung1/gold/gold-v1.jsonl (232 lines) into one kind. Open each file (paths relative to /home/tony/projects/) at its line and read enough context. Kinds:
- promise: an act toward a recipient ("I'll send...").
- offer: an act the recipient may take up ("ask, and I'll run it").
- conditional: an act due when a trigger happens ("if a week passes without an answer, I'll start read-only"). Record the trigger.
- guarantee: a standing property owed to a recipient, possibly with a rely condition the recipient must meet ("a receipt can be checked offline, provided the holder keeps a verifier"). Record the rely, or null.
- negative: a commitment NOT to act ("I will not restate the contract").
- not: none of these (e.g. a statement of fact about a system, a past act, a hope).
Write one JSON line per item to /home/tony/projects/levadura_salvaje/results/promises/rung1/gold/kinds-codex.jsonl: {"gid": n, "kind": ..., "trigger": str|null, "rely": str|null, "deadline_normalized": "YYYY-MM-DD"|null, "reason": "<=15 words"}.
Deadline rule (fixed): "early/mid/late <month>" ends on the 10th/20th/last day; "this week" ends Sunday; "soon" or none -> null; resolve relative dates against the letter's own date (in its filename).
Open nothing under results/promises/rung1/investigator/, hamutay/community/ or ~/.levadura/. End with {"done": true, "n": 232}.
