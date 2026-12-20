"""Blind grading packet: shuffled, opaque ids, no model, arm or run. The map stays in hidden/ for the scorer."""
import json, random
from pathlib import Path
W=Path(__file__).resolve().parent
K=json.load(open(W/"key.json")); Q={x["id"]:x["question"] for x in map(json.loads,open(W/"questions.jsonl"))}
R=[json.loads(l) for l in open(W/"answers.jsonl")]; good=[r for r in R if r.get("answer","").strip()]
random.Random(480).shuffle(good); G=W/"grading"; (G/"hidden").mkdir(parents=True,exist_ok=True); m={}; N=4; shards=[[] for _ in range(N)]
for i,r in enumerate(good):
    g=f"g{i:03d}"; k=K[r["item"]]; m[g]={x:r[x] for x in ("model","item","arm","run")}
    shards[i%N].append(dict(gid=g,kind=k["kind"],question=Q[r["item"]],answer_per_text=k["answer_per_text"],informed_position=k["informed_position"],answer=r["answer"]))
for n,s in enumerate(shards,1): (G/f"packet-{n}.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in s))
(G/"hidden/map.json").write_text(json.dumps(m)); print(len(R),"rows",len(good),"gradable",[len(s) for s in shards])
