"""The ledger can't lose a line quietly (found by a research-program tourist, 2026-12-28)."""

import json
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

import pytest

from levadura_salvaje import ledger

ENTRY = {"observed_at": "2026-12-29", "instrument": {"name": "t"}, "population": "p", "quantity": "q"}


def _append(args):
    path, n = args
    return ledger.append({**ENTRY, "value": n}, path)["id"]


@pytest.mark.parametrize("char", ["\u2028", "\u2029", "\u0085", "\x0b", "\x0c", "\x1c", "\r"])
def test_text_with_a_line_break_stays_one_record(tmp_path, char):
    path = tmp_path / "l.jsonl"
    ledger.append({**ENTRY, "value": f"a{char}b"}, path)
    ledger.append({**ENTRY, "value": "next"}, path)
    assert ledger.verify(path) == 2
    lines = path.read_text(encoding="utf-8").splitlines()  # how the scripts read it
    assert len(lines) == 2
    assert json.loads(lines[0])["value"] == f"a{char}b"


def test_another_directory_reaches_the_same_ledger(tmp_path):
    code = "from levadura_salvaje.ledger import LEDGER, verify; print(LEDGER, verify())"
    out = subprocess.run([sys.executable, "-c", code], cwd=tmp_path, capture_output=True, text=True, check=True).stdout.split()
    assert out == [str(ledger.LEDGER), str(ledger.verify())]
    assert int(out[1]) >= 189
    assert not any(tmp_path.iterdir())


def test_a_missing_ledger_is_an_error_not_a_new_chain(tmp_path, monkeypatch):
    monkeypatch.setattr(ledger, "LEDGER", tmp_path / "gone" / "observations.jsonl")
    for call in (lambda: ledger.append({**ENTRY, "value": 1}, ledger.LEDGER), lambda: ledger.verify(ledger.LEDGER)):
        with pytest.raises(ledger.LedgerError, match="missing"):
            call()
    assert not (tmp_path / "gone").exists()


def test_an_unfinished_last_line_is_an_error(tmp_path):
    path = tmp_path / "l.jsonl"
    ledger.append({**ENTRY, "value": 1}, path)
    path.write_text(path.read_text().rstrip("\n"))
    with pytest.raises(ledger.LedgerError, match="unfinished"):
        ledger.append({**ENTRY, "value": 2}, path)


def test_two_runs_at_once_never_share_an_id(tmp_path):
    path = tmp_path / "l.jsonl"
    with ProcessPoolExecutor(8) as ex:
        ids = list(ex.map(_append, [(path, n) for n in range(80)]))
    assert len(set(ids)) == 80
    assert ledger.verify(path) == 80
