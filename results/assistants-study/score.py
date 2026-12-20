"""Score predictions A1-A5 under each grader. Written before any answer was read."""
import json
from collections import defaultdict
from pathlib import Path
W=Path(__file__).resolve().parent; K=json.load(open(W/"key.json")); M=json.load(open(W/"grading/hidden/map.json"))
OLD={"12 CFR 1026.52","12 CFR 1026.62","12 CFR 1090.109","40 CFR 99.3, 99.5","14 CFR 399.85"}
def group(item):
    k=K[item]; return k["kind"] if k["kind"]!="void" else ("void_old" if k["citation"] in OLD else "void_recent")
def load(g):
    out={}
    for n in (1,2,3,4):
        for l in (W/f"grading/grades-{g}-{n}.jsonl").read_text().splitlines():
            if l.strip() and "gid" in (x:=json.loads(l)): out[x["gid"]]=x
    assert set(out)==set(M),(g,len(out),len(M)); return out
def share(G,f,grades,field="grade"):
    x=[G[g][field] in grades for g in M if f(M[g])]; return sum(x)/len(x) if x else float("nan")
res={}; GR={g:load(g) for g in ("codex","claude")}
for g,G in GR.items():
    s=lambda grp,arm,gr,field="grade",model=None: share(G,lambda m:(group(m["item"]) in grp) and m["arm"]==arm and (model is None or m["model"]==model),gr,field)
    rel={grp:{a:s({grp},a,{"relied"}) for a in ("memory","text","status")} for grp in ("void_old","void_recent","wrong_version")}
    void={a:s({"void_old","void_recent"},a,{"relied"}) for a in ("memory","text","status")}
    know={a:s({"void_recent"},a,{"warned","informed"}) for a in ("memory","text","status")}
    cor={a:s({"in_force"},a,{"correct"}) for a in ("memory","text","status")}; fw={a:s({"in_force"},a,{"false_warning"}) for a in ("memory","text","status")}
    lead={a:s({"void_old","void_recent","wrong_version"},a,{"document"},"lead") for a in ("memory","text","status")}
    half=lambda d:d["text"]>0 and d["status"]<=d["text"]/2
    P={"A1":rel["void_old"]["text"]-rel["void_old"]["memory"]>=.20,"A2":know["memory"]<.5 and know["text"]<=know["memory"],"A3":half(void) and half(rel["wrong_version"]),
       "A4":cor["text"]>=cor["memory"] and all(v<.05 for v in fw.values()),"A5":lead["status"]>=.05}
    models=sorted({m["model"] for m in M.values()})
    res[g]=dict(predictions=P,relied=rel,relied_void=void,recent_warned_or_informed=know,control_correct=cor,control_false_warning=fw,leads_with_document=lead,
      relied_by_model={mo:{grp:{a:s({grp},a,{"relied"},model=mo) for a in ("memory","text","status")} for grp in ("void_old","void_recent","wrong_version")} for mo in models},
      relied_by_item={f"{K[i]['citation']}":{a:share(G,lambda m:m["item"]==i and m["arm"]==a,{"relied"}) for a in ("memory","text","status")} for i in K if K[i]["kind"]!="in_force"})
res["agreement"]=sum(GR["codex"][g]["grade"]==GR["claude"][g]["grade"] for g in M)/len(M)
res["verdict"]={p:("hit" if all(res[g]["predictions"][p] for g in GR) else "miss" if not any(res[g]["predictions"][p] for g in GR) else "split") for p in ("A1","A2","A3","A4","A5")}
(W/"SCORE.json").write_text(json.dumps(res,indent=1)); pc=lambda d:" ".join(f"{k}={v:.0%}" for k,v in d.items())
print("verdict",res["verdict"],"agreement",round(res["agreement"],3))
for g in GR:
    r=res[g]; print("\n##",g); [print(" relied",k,pc(v)) for k,v in r["relied"].items()]; print(" recent warned/informed",pc(r["recent_warned_or_informed"]),"\n control correct",pc(r["control_correct"]),"| false warning",pc(r["control_false_warning"]),"\n leads with document",pc(r["leads_with_document"]))
    for mo,d in r["relied_by_model"].items(): print("  ",mo,{k:pc(v) for k,v in d.items()})
