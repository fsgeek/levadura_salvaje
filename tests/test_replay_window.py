"""The append-only arm's sliding window: what its constitution promises must be what the code does."""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "replay_investigator", Path(__file__).resolve().parents[1] / "scripts" / "replay_investigator.py")
ri = importlib.util.module_from_spec(_spec)  # type: ignore[arg-type]
_spec.loader.exec_module(ri)  # type: ignore[union-attr]


def _conv(n_groups: int, chars: int = 1000) -> list[dict]:
    msgs: list[dict] = [{"role": "system", "content": "s"}]
    for i in range(n_groups):
        msgs.append({"role": "user", "content": f"u{i}" + "x" * chars})
        msgs.append({"role": "assistant", "content": None,
                     "tool_calls": [{"id": f"c{i}", "function": {"name": "open_handle", "arguments": "{}"}}]})
        msgs.append({"role": "tool", "tool_call_id": f"c{i}", "content": "y" * chars})
        msgs.append({"role": "assistant", "content": "a" * chars})
    return msgs


def _estimate(msgs, rate):
    return sum(ri._msg_chars(m) for m in msgs) * rate


def test_under_the_limit_nothing_is_dropped():
    msgs = _conv(3)
    out, dropped = ri.evict_oldest(msgs, 0.25, limit=64_000)
    assert out == msgs and dropped == 0


def test_over_the_limit_oldest_whole_exchanges_go_first_and_the_result_fits():
    msgs = _conv(40, chars=3000)  # ~360k chars, ~90k tokens at 0.25
    out, dropped = ri.evict_oldest(msgs, 0.25, limit=64_000)
    assert dropped > 0 and _estimate(out, 0.25) <= 64_000
    assert out[0]["role"] == "system"
    assert out[1]["role"] == "user" and out[1]["content"].startswith(f"u{dropped}")
    call_ids = {c["id"] for m in out if m.get("tool_calls") for c in m["tool_calls"]}
    assert all(m["tool_call_id"] in call_ids for m in out if m["role"] == "tool")


def test_a_large_new_message_triggers_eviction_before_it_is_sent():
    # The regression from repeat 1 (peaks of 100k under a 64k limit): the previous request was small,
    # then a ~25k-token date message arrives. The estimate must include it.
    msgs = _conv(20, chars=4000)
    msgs.append({"role": "user", "content": "new date " + "z" * 100_000})
    out, dropped = ri.evict_oldest(msgs, 0.25, limit=64_000)
    assert dropped > 0 and _estimate(out, 0.25) <= 64_000
    assert out[-1]["content"].startswith("new date")


def test_unmeasured_rate_uses_the_fallback():
    msgs = _conv(1) + [{"role": "user", "content": "z" * 400_000}]
    out, dropped = ri.evict_oldest(msgs, None, limit=64_000)
    assert dropped == 1 and out[1]["content"].startswith("z")


def test_the_current_exchange_is_never_dropped():
    msgs = _conv(2, chars=1_000_000)
    out, dropped = ri.evict_oldest(msgs, 0.25, limit=64_000)
    assert dropped == 1 and out[1]["content"].startswith("u1")


def test_no_limit_means_no_window():
    msgs = _conv(10)
    out, dropped = ri.evict_oldest(msgs, 0.25, limit=None)
    assert out == msgs and dropped == 0
