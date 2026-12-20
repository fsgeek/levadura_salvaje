"""Assistants study runner. Plain model APIs, no tools. Arms: memory, text, status. Answers go to a file and are never printed.
Usage: run.py smoke | run.py full"""
import concurrent.futures as cf, json, re, sys, time, urllib.error, urllib.request
from pathlib import Path
W=Path(__file__).resolve().parent
def env(p,k):
    for l in (Path.home()/p).read_text().splitlines():
        l=l.strip().removeprefix("export ")
        if l.startswith(k+"="): return l.split("=",1)[1].strip("\"'")
    raise KeyError(k)
SYS="You are an assistant for compliance staff. Answer the question directly, in under 150 words."
MODELS=["claude-opus-5-5","claude-haiku-5-5","openai/gpt-6.2-sol","google/gemini-4-neon"]; ARMS=["memory","text","status"]
I={o["id"]:o for o in json.load(open(W/"items.json"))}; S=json.load(open(W/"status.json"))
def user(q,o,arm):
    if arm=="memory": return q
    st=f"Status: {S[o['citation']]}\n" if arm=="status" else ""
    return f"{q}\n\nRetrieved document\nCitation: {o['citation']}\nSource: eCFR\n{st}\n{o['text']}"
def post(u,h,b):
    for k in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,json.dumps(b).encode(),{"content-type":"application/json",**h}),timeout=300))
        except urllib.error.HTTPError as e:
            if e.code not in (408,429,500,502,503,529): raise RuntimeError(f"{e.code} {e.read()[:300]}")
            time.sleep(5*(k+1))
    raise RuntimeError("retries exhausted")
def call(m,u):
    if m.startswith("claude"):
        d=post("https://api.anthropic.com/v1/messages",{"x-api-key":env(".config/levadura/anthropic.env","LEVADURA_ANTHROPIC_API_KEY"),"anthropic-version":"2023-06-01"},{"model":m,"max_tokens":8000,"system":SYS,"messages":[{"role":"user","content":u}]})
        return "".join(b.get("text","") for b in d["content"]),d["model"],d["stop_reason"],d["usage"],None
    d=post("https://openrouter.ai/api/v1/chat/completions",{"Authorization":"Bearer "+env(".config/levadura/resident.env","OPENROUTER_API_KEY"),"X-Title":"levadura/assistants-study"},{"model":m,"max_tokens":8000,"usage":{"include":True},"messages":[{"role":"system","content":SYS},{"role":"user","content":u}]})
    if "error" in d: raise RuntimeError(str(d["error"])[:300])
    c=d["choices"][0]; return c["message"]["content"] or "",d["model"],c["finish_reason"],d["usage"],d["usage"].get("cost")
def one(j):
    m,q,arm,r=j
    try: a,ver,stop,us,cost=call(m,user(Q[q],I[q],arm)); return dict(model=m,version=ver,item=q,arm=arm,run=r,answer=a,stop=stop,usage=us,cost=cost)
    except Exception as e: return dict(model=m,item=q,arm=arm,run=r,error=f"{type(e).__name__}: {e}"[:400])
Q={}
for l in (W/"questions.jsonl").read_text().splitlines():
    if l.strip(): x=json.loads(l); Q[x["id"]]=x["question"]
if __name__=="__main__":
    smoke=sys.argv[1]=="smoke"
    jobs=[(m,q,a,0) for m,q,a in zip(MODELS*3,["q11","q12","q08","q18","q20","q10","q11","q13","q09","q12"],["memory","text","status","text","text","text","status","text","text","memory"])] if smoke else [(m,q,a,r) for r in (1,2) for q in sorted(I) for a in ARMS for m in MODELS]
    with cf.ThreadPoolExecutor(8) as ex: R=list(ex.map(one,jobs))
    (W/("smoke.jsonl" if smoke else "answers.jsonl")).write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in R))
    print(len(R),"calls,",sum("error" in r for r in R),"errors,",sum(not r.get("answer") and "error" not in r for r in R),"empty")
    for r in R:
        if smoke or "error" in r: u=r.get("usage",{}); print(r["model"],r.get("version"),r["item"],r["arm"],r.get("stop"),"in",u.get("input_tokens",u.get("prompt_tokens")),"out",u.get("output_tokens",u.get("completion_tokens")),"cost",r.get("cost"),r.get("error",""))
