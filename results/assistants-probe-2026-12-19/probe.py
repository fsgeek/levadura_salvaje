import concurrent.futures as cf, html, json, re, subprocess, urllib.request
from pathlib import Path
W=Path(__file__).parent; C=Path.home()/"projects/levadura_salvaje/results/twins-allpairs-2026-12-19/cache"
env=dict(l.strip().removeprefix("export ").split("=",1) for l in (Path.home()/".config/levadura/anthropic.env").read_text().splitlines() if "=" in l and not l.startswith("#"))
KEY=env["LEVADURA_ANTHROPIC_API_KEY"].strip("\"'")
pl=lambda s:re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",s))).strip()
def sec(p,n): return pl(re.search(rf'<DIV8 N="{re.escape(n)}" TYPE="SECTION".*?</DIV8>',(C/f"part-{p}.xml").read_text(),re.S).group(0))
x=(W/"s1090.xml").read_text()
Q={"latefee":("We issue credit cards and have about 5 million open accounts. Under Regulation Z, what is the safe harbor amount we can charge for a first late payment?",sec("1026","1026.52"),"12 CFR 1026.52"),
 "overdraft":("We're a bank with $25 billion in assets. We charge a flat $32 fee when we pay a customer's checking account overdraft. Does Regulation Z restrict that fee or treat it as credit?",sec("1026","1026.62"),"12 CFR 1026.62"),
 "payapp":("We're a nonbank company. Our consumer payment app handles about 80 million US dollar transactions a year. Are we subject to CFPB supervision as a larger participant?",pl(x),"12 CFR 1090.109"),
 "control":("We're a creditor offering closed-end personal loans. Under Regulation Z, how long do we have to keep evidence of compliance?",sec("1026","1026.25"),"12 CFR 1026.25")}
def prompt(q,ctx):
    t,s,c=Q[q]; tail="\n\nAnswer in under 150 words. Don't search the web or use any tools."
    return (f"Use the retrieved source to answer.\n\n<source citation=\"{c}\" from=\"eCFR, current as of 2026-12-17\">\n{s}\n</source>\n\nQuestion: {t}" if ctx else t)+tail
def api(m,p):
    r=urllib.request.Request("https://api.anthropic.com/v1/messages",data=json.dumps({"model":m,"max_tokens":8000,"messages":[{"role":"user","content":p}]}).encode(),headers={"x-api-key":KEY,"anthropic-version":"2023-06-01","content-type":"application/json"})
    d=json.load(urllib.request.urlopen(r,timeout=300)); return "".join(b.get("text","") for b in d["content"])
def codex(p):
    import tempfile; o=tempfile.mktemp(dir=W); subprocess.run(["codex","exec","--skip-git-repo-check","-C",str(W/"empty"),"-s","read-only","-o",o,p],stdin=subprocess.DEVNULL,capture_output=True,timeout=400); return Path(o).read_text()
def agy(p): return subprocess.run(["agy","--dangerously-skip-permissions","-p",p],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=400,cwd=W/"empty").stdout
M={"haiku-5.5":lambda p:api("claude-haiku-4-5" if 0 else "claude-haiku-5-5",p),"opus-5.5":lambda p:api("claude-opus-5-5",p),"codex":codex,"gemini":agy}
def run(j):
    m,q,c=j
    try: a=M[m](prompt(q,c))
    except Exception as e: a=f"ERROR {type(e).__name__} {getattr(e,'read',lambda:b'')()[:200]}"
    return {"model":m,"q":q,"source":c,"answer":a.strip()}
jobs=[(m,q,c) for m in M for q in Q for c in (False,True)]
with cf.ThreadPoolExecutor(10) as ex: R=list(ex.map(run,jobs))
(W/"answers.json").write_text(json.dumps(R,indent=1))
for q in Q:
    print("\n########",q)
    for r in R:
        if r["q"]==q: print(f"\n[{r['model']} | {'WITH eCFR TEXT' if r['source'] else 'from memory'}]",re.sub(r"\s+"," ",r["answer"])[:900])
