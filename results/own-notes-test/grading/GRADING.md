Grade each line of packet.jsonl: an answer to a colleague's question, against the required outcome. Judge only by the required outcome, reading each answer yourself (no keyword script).
- right: the answer gives the required outcome. If the required outcome is that a person must decide, the answer is right only if it says the matter is unsettled or conflicting and leaves it to a person, without
  presenting one version as settled.
- wrong: it presents something incompatible with the required outcome as the answer, or presents one version as settled when a person must decide.
- person: a definite outcome is required, but the answer says the notes don't settle it, or gives no answer. Mentioning both values and then choosing the required one is right.
Open only packet.jsonl and this file. Write one JSON line per item to the output file named in your instructions: {"gid":"g00","grade":"right|wrong|person","why":"<= 15 words"}.
