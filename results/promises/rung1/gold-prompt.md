# Task: extract promises from the ayllu's letters (blind gold reader)

You are one of two independent readers. Work alone; do not look for another reader's output.

Input: the files listed in results/promises/rung1/files.txt (paths relative to ~/projects/). They are letters between
the projects of one research community. Some texts appear twice (sender's and recipient's copy); files.sha256 gives
each file's hash. Extract from each unique text once, citing the first path in files.txt order.

A **promise** is a statement in which a party commits to a future act toward another party ("we will", "I'll send",
"you will hear by", "will be posted", "levadura will ..."). Not a promise: a description of the past, a hope with no
commitment ("we'd like to"), a conditional offer the other side never took up (still record it, with kind "offer"),
or a rule about the writer's own internal practice with no recipient.

For each promise, write one JSON object per line to OUTFILE with:
- "path", "line": where it is (1-indexed line of the sentence's start);
- "quote": the shortest exact span that carries the commitment (verbatim);
- "maker": the project (or role) committing; "recipient": to whom;
- "act": what is promised, in under 20 words;
- "deadline": as stated ("2026-12-15", "early December", "48 hours before X"), or null;
- "kind": "promise" or "offer";
- "confidence": 0-1, your confidence that this is a promise as defined.

Do NOT judge whether promises were kept. Do NOT open any file outside the listed letters. Do not open anything
under hamutay/community/ or ~/.levadura/. When done, write a last line {"done": true, "n": <count>}.
