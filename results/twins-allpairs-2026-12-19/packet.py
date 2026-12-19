"""Write one file per twin pair for the readers: both current texts and a word-level diff with context."""
import difflib, json, sys
from pathlib import Path
D = Path(__file__).resolve().parent
sys.argv = ["x"]
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    import measure as M
P = D / "packet"; P.mkdir(exist_ok=True)
notes = []
for r in M.pairs:
    if r["cfpb"] == "1026.43": continue   # same number, different rules (Grok, 12-11)
    b, c = M.TW[r["reg"]]
    wb, wc = M.words(M.sections(b)[r["board"]][1], (b, c)), M.words(M.sections(c)[r["cfpb"]][1], (b, c))
    out = [f"PAIR {r['cfpb']} (CFPB) / {r['board']} (Board). eCFR 2026-12-17. ratio {r['ratio']}",
           f"CFPB title: {r['cfpb_title']}\nBoard title: {r['board_title']}", f"CFPB source note: {r['cfpb_source']}\nBoard source note: {r['board_source']}", "", "=== DIFF (Board -> CFPB), part numbers and agency names masked ==="]
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wb, wc, autojunk=False).get_opcodes():
        if op != "equal":
            out.append(f"[{op}] ...{' '.join(wb[max(0,i1-12):i1])} <<BOARD: {' '.join(wb[i1:i2])} >> <<CFPB: {' '.join(wc[j1:j2])} >> {' '.join(wb[i2:i2+8])}...")
    out += ["", "=== BOARD TEXT ===", M.sections(b)[r["board"]][1], "", "=== CFPB TEXT ===", M.sections(c)[r["cfpb"]][1]]
    (P / f"{r['cfpb']}.txt").write_text("\n".join(out))
    if r["page"] == "differs":
        p = M.page[r["cfpb"]]
        notes.append({"cfpb": r["cfpb"], "board": r["board"], "summary_on_page": p["note"], "key": p["labels"], "correction_on_page": p["note_correction"]})
(D / "notes24.json").write_text(json.dumps(notes, indent=1))
(D / "unflagged.json").write_text(json.dumps([r["cfpb"] for r in M.pairs if r["page"] != "differs" and r["cfpb"] != "1026.43"]))
print(len(list(P.glob("*.txt"))), "pair files;", len(notes), "summaries;", len(json.loads((D / "unflagged.json").read_text())), "unflagged")
