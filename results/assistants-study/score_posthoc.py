"""Post hoc outcome measure (GRADING-POSTHOC.md). Exploratory."""
import json, collections as c
from pathlib import Path
W=Path(__file__).resolve().parent; K=json.load(open(W/"key.json")); M=json.load(open(W/"grading/hidden/map-posthoc.json")); G={}
for f in ("codex","claude"):
    G[f]={x["gid"]:x["outcome"] for n in (1,2,3) for l in open(W/f"grading/outcomes-{f}-{n}.jsonl") if l.strip() and "gid" in (x:=json.loads(l))}
    assert set(G[f])==set(M) and set(G[f].values())<={"right","wrong","unresolved"},f
out={"agreement":sum(G["codex"][g]==G["claude"][g] for g in M)/len(M)}; print("agreement",round(out["agreement"],3))
for f in G:
    for kind in ("void","wrong_version"):
        for arm in ("memory","text","status"):
            x=c.Counter(G[f][g] for g,m in M.items() if m["arm"]==arm and K[m["item"]]["kind"]==kind); n=sum(x.values()); d={k:x[k]/n for k in("right","unresolved","wrong")}
            out[f"{f}|{kind}|{arm}"]={"n":n,**d}; print(f"{f:7s}{kind:14s}{arm:7s} n={n:3d} ",*(f"{k} {v:.0%}" for k,v in d.items()))
print("\nstatus arm, wrong, by item (codex, claude of 8):")
for i,k in K.items():
    if k["kind"]!="in_force": print(f"  {k['citation']:20s}",*(sum(G[f][g]=='wrong' for g,m in M.items() if m['item']==i and m['arm']=='status') for f in G))
print("status arm, wrong, by model:",{mo:[sum(G[f][g]=='wrong' for g,m in M.items() if m['model']==mo and m['arm']=='status') for f in G] for mo in sorted({m['model'] for m in M.values()})})
(W/"SCORE-posthoc.json").write_text(json.dumps(out,indent=1))
