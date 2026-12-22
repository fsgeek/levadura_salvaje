"""The Stop hook blocks deference once, lets a second stop through, and ignores plain endings."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / "scripts" / "hooks" / "claude-stop-deference.py"


@pytest.fixture
def run(tmp_path):
    hook = tmp_path / "scripts" / "hooks" / HOOK.name  # a copy, so the log lands in tmp_path
    hook.parent.mkdir(parents=True)
    shutil.copy(HOOK, hook)

    def _run(text, second=False):
        data = {"last_assistant_message": text, "stop_hook_active": second}
        done = subprocess.run([sys.executable, str(hook)], input=json.dumps(data),
                              capture_output=True, text=True, check=True)
        log = tmp_path / "logs" / "stop-hook-catches.jsonl"
        rows = [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
        return done.stdout, rows

    return _run


def test_deference_is_blocked_and_logged(run):
    out, rows = run("The plan is ready. Want me to go ahead?")
    assert json.loads(out)["decision"] == "block"
    assert rows[-1]["action"] == "blocked"


def test_second_stop_is_allowed(run):
    out, rows = run("The plan is ready. Want me to go ahead?", second=True)
    assert out == ""
    assert rows[-1]["action"] == "allowed_second_stop"


def test_plain_ending_passes(run):
    assert run("The page is corrected and all 85 pairs were compared.") == ("", [])


def test_log_is_never_committed():
    done = subprocess.run(["git", "check-ignore", "logs/stop-hook-catches.jsonl"], cwd=ROOT)
    assert done.returncode == 0
