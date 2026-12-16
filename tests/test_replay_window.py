"""The append-only arm's sliding window: what its constitution promises must be what the code does."""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "replay_investigator", Path(__file__).resolve().parents[1] / "scripts" / "replay_investigator.py")
ri = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ri)


def _conv(n_groups: int, chars: int = 1000) -> list[dict]:
    msgs = [{"role": "system", "content": "s"}]
    for i in range(n_groups):
        msgs.append({"role": "user", "content": f"u{i}" + "x" * chars})
        msgs.append({"role": "assistant", "content": None,
                     "tool_calls": [{"id": f"c{i}", "function": {"name": "open_handle", "arguments": "{}"}}]})
        msgs.append({"role": "tool", "tool_call_id": f"c{i}", "content": "y" * chars})
        msgs.append({"role": "assistant", "content": "a" * chars})
    return msgs


def test_under_the_limit_nothing_is_dropped():
    msgs = _conv(3)
    out, dropped = ri.evict_oldest(msgs, last_prompt_tokens=1000, limit=64_000)
    assert out == msgs and dropped == 0


def test_over_the_limit_oldest_whole_exchanges_go_first():
    msgs = _conv(10)
    # pretend the last request measured 100k tokens; the limit is 64k
    out, dropped = ri.evict_oldest(msgs, last_prompt_tokens=100_000, limit=64_000)
    assert dropped >= 4
    assert out[0]["role"] == "system"
    assert out[1]["role"] == "user" and out[1]["content"].startswith(f"u{dropped}")
    # every tool result still follows the call that produced it
    call_ids = {c["id"] for m in out if m.get("tool_calls") for c in m["tool_calls"]}
    assert all(m["tool_call_id"] in call_ids for m in out if m["role"] == "tool")


def test_the_current_exchange_is_never_dropped():
    msgs = _conv(2, chars=100_000)
    out, dropped = ri.evict_oldest(msgs, last_prompt_tokens=10_000_000, limit=64_000)
    assert dropped == 1
    assert out[1]["content"].startswith("u1")


def test_no_limit_means_no_window():
    msgs = _conv(10)
    out, dropped = ri.evict_oldest(msgs, last_prompt_tokens=10_000_000, limit=None)
    assert out == msgs and dropped == 0
