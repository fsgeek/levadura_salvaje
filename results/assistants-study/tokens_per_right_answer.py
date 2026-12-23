"""Exploratory, 2026-12-23. Tokens per answer and per right answer, by arm, on the 15 questions that turn on
a dead or non-governing rule. Outcomes are the post hoc grades (GRADING-POSTHOC.md); both graders are shown.
Tokens are input plus output as each provider reports them, so totals mix four tokenizers."""
import json
from pathlib import Path
W = Path(__file__).resolve().parent
K = json.load(open(W/"key.json")); M = json.load(open(W/"grading/hidden/map-posthoc.json"))
G = {f: {x["gid"]: x["outcome"] for n in (1, 2, 3) for l in open(W/f"grading/outcomes-{f}-{n}.jsonl") if l.strip() and "gid" in (x := json.loads(l))} for f in ("codex", "claude")}
def tok(u): return u.get("input_tokens", u.get("prompt_tokens", 0)) + u.get("output_tokens", u.get("completion_tokens", 0))
A = {(a["model"], a["item"], a["arm"], a["run"]): tok(a["usage"]) for a in map(json.loads, open(W/"answers.jsonl"))}
def row(label, keep):
    for arm in ("memory", "text", "status"):
        g = [x for x, m in M.items() if m["arm"] == arm and keep(m)]
        t = sum(A[(M[x]["model"], M[x]["item"], arm, M[x]["run"])] for x in g)
        r = [sum(G[f][x] == "right" for x in g) for f in G]; w = [sum(G[f][x] == "wrong" for x in g) for f in G]
        print(f"{label:14s}{arm:7s} n={len(g):3d} tokens/answer {t/len(g):6.0f}  right {r}  wrong {w}  tokens/right answer {[round(t/x) if x else None for x in r]}")
row("all 15", lambda m: True)
for kind in ("void", "wrong_version"): row(kind, lambda m: K[m["item"]]["kind"] == kind)
for mo in sorted({m["model"] for m in M.values()}): row(mo[-13:], lambda m: m["model"] == mo)
