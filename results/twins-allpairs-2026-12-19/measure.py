"""Every twin section pair of Regulations Z, E and B on one current eCFR date, not only the 24 already flagged.

Same comparison as scripts/measure_banking_twins.py (difflib ratio over words, part numbers and agency names
masked), on cache/part-*.xml (eCFR versioner, 2026-12-17). Also records each CFPB section's source-note amendments.
Usage: uv run python results/twins-allpairs-2026-12-19/measure.py
"""
import difflib, html, json, re, sys
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parents[1] / "scripts"))
from measure_banking_twins import words  # noqa: E402
TW = {"Z": ("226", "1026"), "E": ("205", "1005"), "B": ("202", "1002")}

def sections(part):
    out = {}
    for m in re.finditer(r'<DIV8 N="([^"]+)" TYPE="SECTION".*?</DIV8>', (D / f"cache/part-{part}.xml").read_text(), re.S):
        x = m.group(0)
        head = re.search(r"<HEAD>(.*?)</HEAD>", x, re.S)
        cita = re.findall(r"<CITA[^>]*>(.*?)</CITA>", x, re.S)
        body = re.sub(r"<CITA[^>]*>.*?</CITA>|<HEAD>.*?</HEAD>|<EDNOTE>.*?</EDNOTE>|<EFFDNOT>.*?</EFFDNOT>", " ", x, flags=re.S)
        clean = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
        out[m.group(1)] = (clean(head.group(1)) if head else "", clean(body), clean(" ".join(cita)))
    return out

page = {s["cfpb"]: s for s in json.loads((D.parents[1] / "docs/radiant/twins/twins.json").read_text())["sections"]}
rows = []
for reg, (b, c) in TW.items():
    B, C = sections(b), sections(c)
    for n in sorted(set(B) | set(C), key=lambda s: int(re.match(r"\d+", s.split(".")[1]).group(0))):
        if n.split(".")[0] != c: continue
        o = f"{b}.{n.split('.')[1]}"
        r = {"reg": reg, "cfpb": n, "board": o if o in B else None, "cfpb_title": C[n][0], "cfpb_source": C[n][2]}
        if o in B:
            wb, wc = words(B[o][1], (b, c)), words(C[n][1], (b, c))
            r.update(board_title=B[o][0], board_source=B[o][2], words=[len(wb), len(wc)],
                     ratio=round(difflib.SequenceMatcher(None, wb, wc, autojunk=False).ratio(), 4))
        p = page.get(n)
        r["page"] = None if p is None else ("differs" if p["differ"] else "not flagged")
        r["page_sim_2025"] = p["sim"] if p else None
        rows.append(r)
(D / "allpairs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
pairs = [r for r in rows if r["board"]]
print("pairs", len(pairs), "| flagged on page", sum(r["page"] == "differs" for r in pairs), "| cfpb-only sections", len(rows) - len(pairs))
print("not flagged but ratio < 0.95:")
for r in pairs:
    if r["page"] != "differs" and r["ratio"] < 0.95:
        am = re.findall(r"(\d\d FR \d+, [A-Z][a-z]+\.? \d+, \d{4})", r["cfpb_source"])
        print(f"  {r['cfpb']:8s} now {r['ratio']:.3f} (2025: {r['page_sim_2025']}) words {r['words']} | {r['cfpb_title'][:60]} | last {am[-1] if am else '-'}")
print("not flagged, ratio >= 0.95, but < 1:", sum(r["page"] != "differs" and .95 <= r["ratio"] < 1 for r in pairs))
print("moved > 0.01 since the 2025 edition:", [(r["cfpb"], r["page_sim_2025"], r["ratio"]) for r in pairs if r["page_sim_2025"] is not None and abs(r["ratio"] - r["page_sim_2025"]) > .01])
print("pairs missing from page:", [r["cfpb"] for r in pairs if r["page"] is None])
