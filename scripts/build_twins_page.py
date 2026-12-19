"""Regenerate the data inside docs/radiant/twins/index.html (and twins.json) from governs(), so the page can't drift from it.

Every figure on the page that depends on the data is computed in the page's script from this data.
Usage: uv run python scripts/build_twins_page.py
"""
import json
import re
from pathlib import Path

from levadura_salvaje.governs import DATA_AS_OF, NOT_TWIN, VERDICTS, VOID, governs

VERSION = re.compile(r"\b(Board|CFPB) copy\b")  # the page says "version": the two texts are separate rules, not copies
ROOT = Path(__file__).resolve().parents[1]
PAGE, OUT = ROOT / "docs/radiant/twins/index.html", ROOT / "docs/radiant/twins/twins.json"


def main() -> None:
    reg_of = {"1026": "Z", "1005": "E", "1002": "B"}
    secs = set(json.loads(VERDICTS.read_text())["pairs"]) | set(VOID) | set(NOT_TWIN)
    rows = []
    for s in sorted(secs, key=lambda s: ("1026 1005 1002".split().index(s.split(".")[0]), int(s.split(".")[1]))):
        g = governs(s, institution="bank", as_of=DATA_AS_OF)
        rows.append({"reg": reg_of[s.split(".")[0]], "cfpb": s,
                     "board": g["other_copy"].removeprefix("12 CFR ") if g["other_copy"] else None,
                     "differ": g["copies_differ"], "split": g["readers_split"], "note": VERSION.sub(r"\1 version", g["difference"]) if g["difference"] else None,
                     "sim": g["text_similarity"], "void": g["void_text"], "numbering_note": g["numbering_note"]})
    data = json.dumps({"as_of": DATA_AS_OF, "sections": rows}, ensure_ascii=False, separators=(",", ":"))
    OUT.write_text(data + "\n")
    page = PAGE.read_text()
    page, n = re.subn(r"(?m)^const DATA=.*;$", lambda _: "const DATA=" + data.replace("</", "<\\/") + ";", page)
    assert n == 1, "DATA line not found"
    PAGE.write_text(page)
    print(len(rows), "sections;", sum(r["differ"] is True for r in rows), "differ;", sum(r["split"] for r in rows), "split;",
          sum(bool(r["void"]) for r in rows), "with void text")


if __name__ == "__main__":
    main()
