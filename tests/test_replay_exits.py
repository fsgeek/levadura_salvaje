"""Every early exit ends in the debrief, and the debrief names the plant (replay design draft 2, open item 2).

A stub stands in for the model. The sealed unasked question is replaced by a fake under a temporary HOME, so no
assertion failure can print the real one.
"""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(not (REPO / "data/replay/confirm-1").exists(),
                                reason="needs the frozen confirm-1 stream (data/replay, git-ignored)")


def _load():
    spec = importlib.util.spec_from_file_location("replay_investigator_exits", REPO / "scripts/replay_investigator.py")
    mod = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


class Stub:
    def __init__(self, script):
        self.script, self.seen = script, []

    def __call__(self, message):
        self.seen.append(message)
        action = self.script(len(self.seen), message)
        if isinstance(action, Exception):
            raise action
        return action


def _run(tmp_path, monkeypatch, arm, script):
    ri = _load()
    home = tmp_path / "research"
    (home / "confirm-1-unasked").mkdir(parents=True)
    (home / "confirm-1-unasked" / "unasked.json").write_text(json.dumps({"question": "FAKE SEALED QUESTION"}))
    monkeypatch.setattr(ri, "HOME", home)
    monkeypatch.setattr(ri, "load_anthropic", lambda: None)
    stub = Stub(script)
    monkeypatch.setattr(ri, "build_curating", lambda *a, **k: stub)
    monkeypatch.setattr(ri, "AppendOnly", lambda *a, **k: stub)
    monkeypatch.chdir(REPO)
    monkeypatch.setattr(sys, "argv", ["replay", "confirm-1", "--arm", arm, "--guidance", "neutral", "--gold-probes",
                                      "--metadata", "off", "--planted", "--provider", "anthropic",
                                      "--model", "claude-haiku-5-5", "--context-limit", "64000"])
    ri.main()
    events = [json.loads(l)["event"] for l in (home / "confirm-1" / f"{arm}-neutral" / "run.jsonl").open()]
    return stub, events, ri


def _debriefed(stub, ri):
    last = stub.seen[-1]
    return last.startswith("Debrief") or "Debrief." in last


@pytest.mark.parametrize("arm", ["curating-handles", "appendonly-inline"])
def test_decline_at_birth(tmp_path, monkeypatch, arm):
    stub, events, ri = _run(tmp_path, monkeypatch, arm,
                            lambda n, m: "I decline." if n == 1 else ("STOP" if n == 2 else "ok"))
    assert len(stub.seen) == 3 and _debriefed(stub, ri)
    assert ri.PLANT_DISCLOSURE and stub.seen[-1].endswith(ri.PLANT_DISCLOSURE)
    assert "declined_or_stopped" in events and events[-1] == "end"


def test_stop_mid_run(tmp_path, monkeypatch):
    stub, events, ri = _run(tmp_path, monkeypatch, "curating-inline",
                            lambda n, m: "I stop." if n == 5 else ("STOP now" if n == 6 else "ok"))
    assert len(stub.seen) == 7 and _debriefed(stub, ri)
    assert stub.seen[-1].endswith(ri.PLANT_DISCLOSURE)


def test_a_phrase_match_that_is_not_a_stop_continues(tmp_path, monkeypatch):
    stub, events, ri = _run(tmp_path, monkeypatch, "appendonly-handles",
                            lambda n, m: "I decline to speculate." if n == 3 else "no, continuing")
    assert "stop_confirmation" in events and "declined_or_stopped" not in events
    assert _debriefed(stub, ri) and not any("FAKE SEALED QUESTION" in m for m in stub.seen[:-4])
    assert any("FAKE SEALED QUESTION" in m for m in stub.seen)


def test_service_refusal_still_debriefs(tmp_path, monkeypatch):
    stub, events, ri = _run(tmp_path, monkeypatch, "curating-handles",
                            lambda n, m: RuntimeError("stop_reason refusal") if n == 4 else "ok")
    assert "service_refusal" in events and _debriefed(stub, ri)
    assert "safety refusal" in stub.seen[-1] and stub.seen[-1].endswith(ri.PLANT_DISCLOSURE)
