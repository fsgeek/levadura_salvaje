"""Append-only observation ledger.

Measurements live here; interpretations elsewhere cite them by id. Two
times are kept apart on purpose: ``observed_at`` is when the quantity held
the value, ``recorded_at`` is when it was computed. Without the first, a
system that changes is indistinguishable from a memory that drifts.

Each line carries the sha256 of the line before it, so an edited or deleted
entry is detectable from the file alone -- except the newest line, which
nothing follows yet; it is protected only by the OTS-stamped commit.

Three ways to lose a line without ``verify`` noticing were closed on 2026-12-29. A tourist from
research-program found them (docs/requests/2026-12-28-from-research-program-ledger-reads.md):
text holding a Unicode line break, a run started from another directory, and two runs at once.
"""

import fcntl
import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

# Absolute, so a script started from another directory can't quietly begin a second chain.
LEDGER = Path(__file__).resolve().parents[2] / "ledger" / "observations.jsonl"
# json.dumps(ensure_ascii=False) leaves these raw, and str.splitlines() breaks on them.
_LINE_BREAKS = {ord(c): f"\\u{ord(c):04x}" for c in "\u0085\u2028\u2029"}
REQUIRED = ("observed_at", "instrument", "population", "quantity", "value")
ASSIGNED = ("id", "recorded_at", "prev")


class LedgerError(Exception):
    pass


def _digest(line: str) -> str:
    return hashlib.sha256(line.encode()).hexdigest()


def _lines(path: Path) -> list[str]:
    if not path.exists():
        if path == LEDGER:
            raise LedgerError(f"the ledger is missing: {path}; refusing to start a new chain")
        return []
    text = path.read_text(encoding="utf-8")
    if text and not text.endswith("\n"):
        raise LedgerError(f"{path} ends in an unfinished line")
    return text.split("\n")[:-1]


def append(entry: dict, path: Path = LEDGER) -> dict:
    missing = [k for k in REQUIRED if k not in entry]
    if missing:
        raise LedgerError(f"missing required fields: {missing}")
    supplied = [k for k in ASSIGNED if k in entry]
    if supplied:
        raise LedgerError(f"fields assigned by the ledger, not the caller: {supplied}")

    path = Path(path)
    if path != LEDGER:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()
    elif not path.exists():
        _lines(path)  # raises
    with path.open("a", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)  # held until close: two runs can't take the same id
        lines = _lines(path)
        record = {
            **entry,
            "id": f"obs-{len(lines) + 1:04d}",
            "recorded_at": datetime.now(UTC).isoformat(),
            "prev": _digest(lines[-1]) if lines else None,
        }
        f.write(json.dumps(record, sort_keys=True, ensure_ascii=False).translate(_LINE_BREAKS) + "\n")
    return record


def verify(path: Path = LEDGER) -> int:
    """Check ids are sequential and the hash chain is intact; return the count."""
    prev = None
    lines = _lines(Path(path))
    for n, line in enumerate(lines, 1):
        record = json.loads(line)
        if record.get("id") != f"obs-{n:04d}":
            raise LedgerError(f"line {n}: expected obs-{n:04d}, found {record.get('id')}")
        if record.get("prev") != prev:
            raise LedgerError(f"line {n}: chain broken (prev does not match line {n - 1})")
        prev = _digest(line)
    return len(lines)
