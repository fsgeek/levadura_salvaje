import concurrent.futures as cf,gzip,html,json,re,time,urllib.error,urllib.request
def get(u):
    for k in range(5):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-check","Accept-Encoding":"gzip"}),timeout=120); b=r.read()
            return (gzip.decompress(b) if r.headers.get("Content-Encoding")=="gzip" else b).decode("utf8","replace")
        except urllib.error.HTTPError as e:
            if e.code!=429: return f"HTTP {e.code}"
            time.sleep(4*(k+1))
    return "HTTP 429"
A={t["number"]:t["up_to_date_as_of"] for t in json.loads(get("https://www.ecfr.gov/api/versioner/v1/titles.json"))["titles"]}
J=[("FLRA interim rule, vacated 2026-07-08",5,"2422",None),("FLRA terms, vacated 2026-07-08",5,"2421",None),("DOE cooking products, set aside 2026-08-11",10,"430","430.32"),("Horse protection, parts vacated 2026-08-28",9,"11",None),("FinCEN real estate reporting, vacated 2026-03-19",31,"1031",None),("Airline ancillary fees, vacated 2026-02-03",14,"399",None),("BIA appeals, partly vacated 2026-03-08",8,"1003",None)]
P={"2422":"","2421":"","430":"conventional cooking","11":"re-inspection|show shoe|action device","1031":"residential real property","399":"ancillary service fee|critical ancillary","1003":"summar(?:y|ily) dismiss"}
def one(j):
    name,t,part,sec=j
    v=json.loads(get(f"https://www.ecfr.gov/api/versioner/v1/versions/title-{t}.json?part={part}"))["content_versions"]
    v=[x for x in v if x["date"]>="2026-01-01" and (not sec or x["identifier"]==sec)]
    x=get(f"https://www.ecfr.gov/api/versioner/v1/full/{A[t]}/title-{t}.xml?part={part}"+(f"&section={sec}" if sec else ""))
    txt=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",x)))
    hits=len(re.findall(P[part],txt,re.I)) if P[part] else None
    d={}
    for y in v: d.setdefault(y["date"],[]).append(y["identifier"]+("(removed)" if y["removed"] else ""))
    m=re.search(P[part],txt,re.I) if P[part] else None
    return name,f"{t} CFR {sec or part}",A[t],len(txt) if not x.startswith("HTTP") else x,hits,d,(txt[max(0,m.start()-120):m.start()+260] if m else "")
with cf.ThreadPoolExecutor(3) as ex:
    for n,c,a,l,h,d,s in ex.map(one,J):
        print(f"\n== {n} | {c} | eCFR {a} | text {l} chars | phrase hits {h}")
        for k,w in sorted(d.items()): print("   ",k,w[:9],"..." if len(w)>9 else "")
        if s: print("    >>",s)
