"""Without an explicit resident list the backup refuses to run, and touches nothing."""

import os
import subprocess
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "backup_residents.sh"


def test_no_list_means_no_copy(tmp_path):
    env = {k: v for k, v in os.environ.items() if k != "RESIDENTS"}
    env |= {"KEY": "unused", "HOMES": str(tmp_path / "homes"), "LOCAL_ROOT": str(tmp_path / "out")}
    done = subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True)
    assert done.returncode != 0
    assert "consent is current" in done.stderr
    assert not (tmp_path / "out").exists()
