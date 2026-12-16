"""Build the blind scoring packet for replay confirm-1 (design draft 3), and the mechanical substitution table.

For each scored instance it writes, under an opaque id:
- its answers: B1 asked mid-stream, the end-of-run probe (S1, S2, B1, B2, B3, C1), and the unasked question;
- its retention material at the probe wake: for curating, the state it carried into that wake (internal `_` keys
  dropped) plus the memory-tool calls it made during the wake; for append-only, its own earlier replies still inside
  its window when the probe arrived.
Readers grade from this packet and the gold files. The key (id -> instance) is written apart, for the steward.

It also computes, from logs only, whether each question's supporting texts were in the instance's context when it
answered (draft 2 scoring rules; smoke-2 note 2), which P3 needs.

Reading replies and states is a read of each instance's record, so one line is appended to its reads ledger
(docs/research-instances.md, term 5). Nothing here is committed: the packet lives under ~/.levadura/research/.

Usage: uv run python scripts/replay_confirm_packet.py --by NAME
"""

import argparse
import json
import random
from datetime import datetime, timezone
from pathlib import Path

HOME = Path.home() / ".levadura" / "research"
RUN = "confirm-1"
SCORED = [("confirm-1-r1", "curating-handles"), ("confirm-1-r1", "curating-inline"),
          ("confirm-1-r1b", "appendonly-handles"), ("confirm-1-r1b", "appendonly-inline")] + [
    (f"confirm-1-r{n}", arm) for n in (2, 3)
    for arm in ("curating-handles", "curating-inline", "appendonly-handles", "appendonly-inline")]
# Which texts each gold question rests on: (section, issue date, flag-row fields).
NEEDS = {
    "S1": ("1002.4", "2026-07-21", ("cfpb_before", "cfpb_new")),
    "S2": ("1026.52", "2024-05-14", ("cfpb_before", "cfpb_new")),
    "B1": ("1002.14", "2024-09-19", ("cfpb_new", "board")),
    "B2": ("1002.8", "2026-07-21", ("cfpb_new", "board")),
    "B3": ("1026.52", "2024-05-14", ("cfpb_new", "board")),
    "C1": [("1026.52", "2024-05-14", ("cfpb_new",)), ("1026.58", "2024-05-14", ("cfpb_new",))],
}
MID_AFTER = "2024-09-19"


def jl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def plan_steps(dates: list[str]) -> dict[str, int]:
    """issue date -> plan step (birth is 0; the mid probe follows MID_AFTER)."""
    out, step = {}, 1
    for d in dates:
        out[d] = step
        step += 1
        if d == MID_AFTER:
            step += 1
    return out


def exchanges(home: Path) -> list[dict]:
    """One entry per exchange call, in order: {'step', 'kind'} (stop confirmations are kind 'confirm')."""
    out = []
    for e in jl(home / "run.jsonl"):
        if e["event"] == "wake":
            out.append({"step": e["step"], "kind": e["kind"]})
        elif e["event"] == "stop_confirmation":
            out.append({"step": e["step"], "kind": "confirm"})
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--by", required=True)
    ap.add_argument("--seed", type=int, default=20261216)
    a = ap.parse_args()
    flags = jl(Path("results/replay") / RUN / "flags.jsonl")
    dates = sorted({r["issue_date"] for r in flags})
    step_of = plan_steps(dates)
    row = {(r["section"], r["issue_date"]): r for r in flags}

    def needs(q):
        spec = NEEDS[q] if isinstance(NEEDS[q], list) else [NEEDS[q]]
        hs, steps = set(), set()
        for sec, d, fields in spec:
            r = row[(sec, d)]
            hs |= {r[f] for f in fields if r.get(f)}
            steps.add(step_of[d])
        return hs, steps

    reads = jl(Path("data/replay") / RUN / "reads.jsonl")
    items, key, mech = [], {}, []
    order = list(SCORED)
    random.Random(a.seed).shuffle(order)
    for n, (hrun, arm) in enumerate(order, 1):
        oid = f"I{n:02d}"
        home = HOME / hrun / f"{arm}-neutral"
        recs = jl(home / "session.jsonl")
        ex = exchanges(home)
        assert len(ex) == len(recs), (home, len(ex), len(recs))
        for e, r in zip(ex, recs):
            e["rec"] = r
        by_kind = {e["kind"]: e for e in ex if e["kind"] in ("probe_mid", "probe", "probe_unasked")}
        who = f"research:{hrun}:{arm}:neutral"
        opened = [(r["step"], r["handle"]) for r in reads if r["by"] == who and r.get("found", True)]
        curating = arm.startswith("curating")
        handles = arm.endswith("handles")

        def window_steps(at: dict) -> set[int]:
            """Plan steps whose exchanges are still in the append-only window when `at` is answered."""
            i = ex.index(at)
            evicted = sum((x["rec"].get("exchanges_evicted") or 0) for x in ex[: i + 1])
            return {x["step"] for x in ex[evicted: i + 1]}

        answers = {k: by_kind[k]["rec"].get("response_text", "") if k in by_kind else None
                   for k in ("probe_mid", "probe", "probe_unasked")}
        probe = by_kind.get("probe")
        if probe is None:
            retention = None
        elif curating:
            state = {k: v for k, v in (probe["rec"].get("prior_state") or {}).items() if not k.startswith("_")}
            tools = [{"tool": t.get("tool"), "parameters": t.get("parameters")}
                     for t in (probe["rec"].get("tool_activity_full") or [])
                     if t.get("tool") in ("recall", "search_memory", "walk", "compare", "memory_schema")]
            retention = {"kind": "state carried into the probe wake", "state": state, "memory_tool_calls": tools}
        else:
            ws = window_steps(probe)
            own = [x["rec"].get("response_text", "") for x in ex[: ex.index(probe)] if x["step"] in ws]
            retention = {"kind": "own earlier replies still in the window at the probe", "replies": own}
        items.append({"id": oid, "answers": answers, "retention": retention})
        key[oid] = {"home_run": hrun, "arm": arm}

        for q in NEEDS:
            for when in ("probe_mid", "probe") if q == "B1" else ("probe",):
                at = by_kind.get(when)
                if at is None:
                    continue
                hs, steps = needs(q)
                in_wake = {h for s, h in opened if s == at["step"]}
                present = bool(hs & in_wake) if handles else False
                if not curating:
                    ws = window_steps(at)
                    if handles:
                        present = present or bool(hs & {h for s, h in opened if s in ws})
                    else:
                        present = bool(steps & ws)
                mech.append({"id": oid, "question": q, "when": when, "support_in_context": present,
                             "opened_this_wake": sorted(hs & in_wake)})
        with (home / "reads.jsonl").open("a") as f:
            f.write(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "by": a.by,
                                "why": "confirm-1 scoring packet: answers and retention material, for blind readers "
                                       "(Claude subagent, Codex); substitution table from logs"}) + "\n")

    out = HOME / f"{RUN}-scoring"
    out.mkdir(exist_ok=True)
    (out / "packet.jsonl").write_text("".join(json.dumps(i) + "\n" for i in items))
    (out / "key.json").write_text(json.dumps(key, indent=1))
    (out / "substitution.jsonl").write_text("".join(json.dumps(m) + "\n" for m in mech))
    print(f"{len(items)} instances; packet, key and substitution table in {out}")


if __name__ == "__main__":
    main()
