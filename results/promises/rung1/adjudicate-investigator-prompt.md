Blind adjudication. Each line of results/promises/rung1/adjudicate-investigator-input.jsonl (in /home/tony/projects/levadura_salvaje) is a candidate "promise" found by some reader in a letter between projects of one research community. Paths are relative to /home/tony/projects/. You are not told who found it.

For each item: open the letter, find the quoted words (they may be slightly paraphrased; search for the passage), read the surrounding context, and decide with this definition:
- promise: the writer commits to a future act toward another party;
- offer: an act the recipient may take up;
- conditional: an act due when a trigger happens;
- guarantee: a standing property owed to a recipient;
- negative: a commitment not to act;
- not: none of these (a request made TO the other party, a report, a notice, a description of the past or of a system, a consent or permission already given, a hope).
Also say "found": true/false, whether the quoted passage (or a close paraphrase) is actually in that letter.

Write one JSON line per item to results/promises/rung1/adjudicated-investigator.jsonl: {"item": n, "found": bool, "verdict": "...", "reason": "<= 15 words"}. Finish with {"done": true, "n": 112}. Do not open anything under results/promises/rung1/gold/, investigator/, any SCORE*, audit or adjudicated.jsonl file, hamutay/community/, or ~/.levadura/.
