import json, sys, time, urllib.parse, urllib.request
def q(params):
    url = "https://www.federalregister.gov/api/v1/documents.json?" + urllib.parse.urlencode(params, doseq=True)
    time.sleep(0.4)
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-check"}), timeout=60))
F = ["citation", "title", "type", "publication_date", "effective_on", "cfr_references", "document_number", "html_url"]
pop = [x for x in json.load(open("population.json")) if "Medal" not in x["title"]]
out = []
for x in pop:
    t = x["title"]; i = t.find('relating to'); name = t[i+11:].strip(' ".').split('"')[0].strip() if i > 0 else t
    name = name.replace("“", "").replace("”", "").strip()[:180]
    orig = q({"conditions[term]": f'"{name}"', "conditions[type][]": ["RULE", "NOTICE"], "per_page": 5, "fields[]": F, "order": "relevance"}).get("results", [])
    law = x["law"]
    rem = q({"conditions[term]": f'"Public Law {law}" OR "Pub. L. {law}" OR "Public Law No. {law}"', "conditions[publication_date][gte]": "2025-01-01",
             "per_page": 10, "fields[]": F}).get("results", [])
    out.append({"law": law, "name": name, "orig": orig[:3], "citing_law": rem})
    o = orig[0] if orig else {}
    print(law, "|", name[:70], "|", o.get("citation"), o.get("type"), "eff", o.get("effective_on"), "| cfr", [f"{c['title']} CFR {c['part']}" for c in (o.get("cfr_references") or [])][:4], "| docs citing law:", len(rem), flush=True)
json.dump(out, open("fr.json", "w"), indent=1)
