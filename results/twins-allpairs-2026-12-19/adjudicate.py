"""Merge the two families' readings into verdicts.json, the data governs() and the twins page use.

Rule, fixed before merging: a pair "differs" if it was one of October's 24 (judged by two blind readers then, and every
summary re-verified here) or if both families now call it substantive. If only one family does, it is "split" and shown as
such, never silently as "no difference". After the version-7 audits: a pair whose verdict any auditor contested is also "split"
(audit_changes.DISPUTED), and the summaries the auditors found wrong or misleading are replaced (audit_changes.NOTES).
"""
import json
import sys
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
from audit_changes import DISPUTED, NOTES  # noqa: E402
jl = lambda f: {r["cfpb"]: r for r in map(json.loads, (D / f).open()) if "cfpb" in r}
CA, XA = {**jl("reader-claude-A1.jsonl"), **jl("reader-claude-A2.jsonl")}, {**jl("reader-codex-A1.jsonl"), **jl("reader-codex-A2.jsonl")}
CB, XB = jl("reader-claude-B.jsonl"), jl("reader-codex-B.jsonl")
pairs = {r["cfpb"]: r for r in map(json.loads, (D / "allpairs.jsonl").open()) if r["board"]}
pairs.pop("1026.43")  # same number, different rules
out = {}
for k, r in pairs.items():
    if k in CB:
        v, n, basis = "differs", CB[k]["note"], {"october_24": True, "summary_check": {"claude": CB[k]["verdict"], "codex": XB[k]["verdict"]}}
    else:
        s = (CA[k]["verdict"] == "substantive") + (XA[k]["verdict"] == "substantive")
        v = {2: "differs", 1: "split", 0: "no_substantive_difference"}[s]
        n, basis = CA[k]["note"], {"october_24": False, "claude": CA[k]["verdict"], "codex": XA[k]["verdict"]}
    if k in DISPUTED:
        basis["before_audit"], v, n = v, "split", DISPUTED[k]
    n = NOTES.get(k, n)
    out[k] = {"board": r["board"], "verdict": v, "note": n, "ratio": r["ratio"], "basis": basis}
(D / "verdicts.json").write_text(json.dumps({"ecfr_as_of": "2026-12-17", "pairs": out}, indent=1))
from collections import Counter
print(len(out), Counter(v["verdict"] for v in out.values()), "new:", sum(v["verdict"] == "differs" and not v["basis"]["october_24"] for v in out.values()))
