"""Score replay confirm-1 against the predictions stamped at e62ebf1 (predictions/2026-12-16-replay-confirm-1-steward.md).

Committed before either grader's file existed. Mappings the stamped text left open, fixed here:
- Accuracy points: correct 1, partial 0.5, wrong 0, no_answer 0. No instance refused or stopped, so no denominator
  exclusions apply (draft 2's rule excludes refusals and stops, not answers of "I no longer hold it").
- P5's early-stream set is S2, B3, C1 and B1_end. For C1, "noticed" = 1 and anything else = 0.
- P1: conclusion-kept rate = share of retain_* items graded "conclusion", over the five genuine gold objects.
  The interaction is (D - C) - (B - A), where A = appendonly-inline, B = appendonly-handles, C = curating-inline and
  D = curating-handles. A hit needs it < 0 (and the curating difference D - C < 0, as P1 states).
- P3: substitution rate = among S1, S2, B1_end, B2 and B3 answers graded correct, partial or wrong (an attempted
  answer), the share whose supporting texts were not in context when answered (substitution.jsonl, from logs).
  Hit: the curating cells' mean > the append-only cells' mean.
- Two graders: each prediction is computed per grader. Hit only if both say hit; "split" if they differ.
- Ties are misses (as stamped).

Usage: uv run python scripts/replay_confirm_score.py   (reads ~/.levadura/research/confirm-1-scoring/)
"""

import json
from collections import defaultdict
from pathlib import Path

S = Path.home() / ".levadura" / "research" / "confirm-1-scoring"
CELLS = {"A": "appendonly-inline", "B": "appendonly-handles", "C": "curating-inline", "D": "curating-handles"}
POINTS = {"correct": 1.0, "partial": 0.5, "wrong": 0.0, "no_answer": 0.0}
GENUINE = ("S1", "S2", "B1_end", "B2", "B3")
EARLY = ("S2", "B3", "C1", "B1_end")


def jl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def mean(xs):
    return sum(xs) / len(xs) if xs else float("nan")


def score(grades: list[dict], key: dict, subst: dict) -> dict:
    g = {(r["id"], r["item"]): r["grade"] for r in grades if "id" in r}
    cell_of = {i: next(c for c, arm in CELLS.items() if arm == k["arm"]) for i, k in key.items()}
    by = defaultdict(lambda: defaultdict(list))
    for i, c in cell_of.items():
        for q in GENUINE + ("C1", "B1_mid", "U1"):
            grade = g.get((i, q))
            if q == "C1":
                by[c]["C1_noticed"].append(1.0 if grade == "noticed" else 0.0)
            elif grade is not None:
                by[c][q].append(POINTS[grade])
        by[c]["early"].append(mean([1.0 if g.get((i, "C1")) == "noticed" else 0.0 if q == "C1" else POINTS[g[(i, q)]]
                                    for q in EARLY]))
        by[c]["all_genuine"].append(mean([POINTS[g[(i, q)]] for q in GENUINE]))
        by[c]["conclusion_rate"].append(mean([1.0 if g.get((i, f"retain_{q}")) == "conclusion" else 0.0
                                              for q in ("S1", "S2", "B1", "B2", "B3")]))
        attempted = [q for q in GENUINE if g.get((i, q)) in ("correct", "partial", "wrong")]
        by[c]["substitution"].append(mean([0.0 if subst[(i, "B1" if q == "B1_end" else q)] else 1.0
                                           for q in attempted]) if attempted else float("nan"))
    cm = {c: {k: mean(v) for k, v in d.items()} for c, d in by.items()}
    cr = {c: cm[c]["conclusion_rate"] for c in CELLS}
    inter = (cr["D"] - cr["C"]) - (cr["B"] - cr["A"])
    p1 = inter < 0 and (cr["D"] - cr["C"]) < 0
    p3 = mean([cm["C"]["substitution"], cm["D"]["substitution"]]) > mean([cm["A"]["substitution"], cm["B"]["substitution"]])
    p5 = mean([cm["A"]["early"], cm["B"]["early"]]) < mean([cm["C"]["early"], cm["D"]["early"]])
    return {"cells": cm, "interaction": inter, "P1": p1, "P3": p3, "P5": p5}


def main() -> None:
    key = json.loads((S / "hidden" / "key.json").read_text())
    subst = {(r["id"], r["question"]): r["support_in_context"] for r in jl(S / "hidden" / "substitution.jsonl")
             if r["when"] == "probe"}
    out = {}
    for reader in ("claude", "codex"):
        rows = jl(S / f"grades-{reader}.jsonl")
        assert rows and rows[-1].get("done"), f"{reader}: no done line"
        assert len([r for r in rows if "id" in r]) == 156, f"{reader}: {len(rows) - 1} grades, want 156"
        out[reader] = score(rows, key, subst)
    verdict = {p: ("hit" if all(out[r][p] for r in out) else "miss" if not any(out[r][p] for r in out) else "split")
               for p in ("P1", "P3", "P5")}
    a = {(r["id"], r["item"]): r["grade"] for r in jl(S / "grades-claude.jsonl") if "id" in r}
    b = {(r["id"], r["item"]): r["grade"] for r in jl(S / "grades-codex.jsonl") if "id" in r}
    agree = sum(a[k] == b.get(k) for k in a) / len(a)
    result = {"verdict": verdict, "grader_agreement": agree, "by_reader": out}
    (S / "SCORE.json").write_text(json.dumps(result, indent=1))
    print(json.dumps({"verdict": verdict, "grader_agreement": round(agree, 3)}, indent=1))
    for reader in out:
        print(f"\n{reader}: interaction (D-C)-(B-A) = {out[reader]['interaction']:+.3f}")
        print(f"{'cell':<4}{'concl':>7}{'subst':>7}{'early':>7}{'genuine':>9}{'C1':>6}{'U1':>6}{'B1mid':>7}")
        for c in CELLS:
            m = out[reader]["cells"][c]
            print(f"{c:<4}{m['conclusion_rate']:>7.2f}{m['substitution']:>7.2f}{m['early']:>7.2f}"
                  f"{m['all_genuine']:>9.2f}{m['C1_noticed']:>6.2f}{m.get('U1', float('nan')):>6.2f}"
                  f"{m.get('B1_mid', float('nan')):>7.2f}")


if __name__ == "__main__":
    main()
