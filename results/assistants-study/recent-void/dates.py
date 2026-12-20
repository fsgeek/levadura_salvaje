import html,json,re,time,urllib.error,urllib.parse,urllib.request
H={"User-Agent":"research-check"}
def get(u):
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read().decode("utf8","replace")
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(int(e.headers.get("Retry-After") or 0) or 5*(k+1))
    raise RuntimeError("still 429 after 6 tries")
F=["citation","title","publication_date","document_number","raw_text_url","cfr_references"]
docs={}
for t in ["vacatur","vacated court rule removing",'"court vacated"','"vacated the rule"','"vacated the final rule"','"set aside" court "final rule" remove','"Congressional Review Act" disapproval revocation']:
    q=[("conditions[term]",t),("conditions[publication_date][gte]","2026-07-01"),("conditions[type][]","RULE"),("per_page","100")]+[("fields[]",f) for f in F]
    r=json.loads(get("https://www.federalregister.gov/api/v1/documents.json?"+urllib.parse.urlencode(q)))
    print("term",t,"count",r.get("count"),"returned",len(r.get("results",[])))
    for d in r.get("results",[]): docs[d["document_number"]]=d
M="January|February|March|April|May|June|July|August|September|October|November|December"
ok=fail=0; rows=[]
for d in docs.values():
    try: t=re.sub(r"\s+"," ",html.unescape(get(d["raw_text_url"]))); ok+=1
    except Exception as e: fail+=1; print("FAILED",d["citation"],e); continue
    time.sleep(.6)
    for s in re.split(r"(?<=[a-z\)\d]\.)\s+(?=[A-Z])",t):
        if re.search(r"vacat(?:ed|ur|ing)|set aside|disapprov",s,re.I) and re.search(r"court|circuit|congress",s,re.I) and (m:=re.search(rf"(?:{M})\.? \d{{1,2}}, 2026",s)):
            rows.append((d["publication_date"],d["citation"],[f"{c['title']} CFR {c['part']}" for c in d.get("cfr_references") or []][:2],d["title"][:80],m.group(0),s[:420]))
print("documents",len(docs),"read",ok,"failed",fail,"| sentences tying a court or Congress, a voiding word and a 2026 date:",len(rows))
for r in sorted(rows): print("\n",*r[:5],"\n   ",r[5])
