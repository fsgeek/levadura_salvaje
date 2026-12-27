"""The daily timestamp job pushes proof upgrades, and refuses anything else."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "ots_upgrade_main.sh"
UPGRADE_OK = "mkdir -p timestamps/anchored; git mv timestamps/abc timestamps/abc.ots timestamps/anchored/; echo done >> timestamps/anchored/abc.ots"
CASES = {
    "upgrade": (UPGRADE_OK, True),
    "touches_other_files": (UPGRADE_OK + "; echo x >> data.txt", False),
    "alters_a_hash": ("echo tampered > timestamps/abc", False),
    "loses_a_hash": ("git rm -q timestamps/abc", False),
    "loses_a_proof": ("git rm -q timestamps/abc.ots", False),
}


@pytest.mark.parametrize("name", CASES)
def test_only_proof_upgrades_are_pushed(tmp_path, name):
    body, pushed = CASES[name]
    env = {**os.environ, "GIT_CONFIG_GLOBAL": str(tmp_path / "gitconfig"), "GIT_CONFIG_SYSTEM": "/dev/null"}
    (tmp_path / "gitconfig").write_text("[user]\nname=t\nemail=t@example.invalid\n[init]\ndefaultBranch=main\n")

    def git(*args, cwd):
        return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True, text=True).stdout.strip()

    origin, repo = tmp_path / "origin.git", tmp_path / "repo"
    git("init", "-q", "--bare", str(origin), cwd=tmp_path)
    git("clone", "-q", str(origin), str(repo), cwd=tmp_path)
    (repo / "scripts").mkdir()
    (repo / "timestamps").mkdir()
    shutil.copy(SCRIPT, repo / "scripts" / SCRIPT.name)
    (repo / "scripts" / "ots-upgrade.sh").write_text(f"set -e\n{body}\ngit add -A\ngit commit -qm 'ots: upgrade'\n")
    (repo / "data.txt").write_text("data\n")
    (repo / "timestamps" / "abc").write_text("abc\n")
    (repo / "timestamps" / "abc.ots").write_text("pending\n")
    git("add", "-A", cwd=repo)
    git("commit", "-qm", "first", cwd=repo)
    git("push", "-q", "origin", "HEAD:main", cwd=repo)
    first = git("rev-parse", "main", cwd=origin)
    done = subprocess.run(["bash", str(repo / "scripts" / SCRIPT.name)], env={**env, "TREE": str(tmp_path / "tree"), "REPO": str(repo)},
                          capture_output=True, text=True)
    assert (done.returncode == 0) is pushed, done.stderr
    assert (git("rev-parse", "main", cwd=origin) != first) is pushed
    if not pushed:
        assert "REFUSED" in done.stderr
