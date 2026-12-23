"""Public pages carry their check dates, and the register agrees with what the page says."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = json.loads((ROOT / "docs/pages.json").read_text())


def run(day):
    return subprocess.run([sys.executable, str(ROOT / "scripts/check_pages.py"), day], capture_output=True, text=True)


def test_dates_on_page_match_the_register():
    for p in PAGES:
        if p["dates_on_page"]:
            html = (ROOT / p["source"]).read_text()
            assert f'<time datetime="{p["last_checked"]}"' in html
            assert f'<time id="due" datetime="{p["next_check_due"]}"' in html


def test_overdue_pages_are_reported():
    assert run(min(p["last_checked"] for p in PAGES)).returncode == 0
    late = run("2099-01-01")
    assert late.returncode == 1
    assert late.stdout.count("OVERDUE") == len(PAGES)
