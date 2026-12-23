"""List levadura's public pages whose scheduled check is due. Exit 1 if any is overdue.

    python3 scripts/check_pages.py [YYYY-MM-DD]

The register is docs/pages.json. "Last checked" moves only when the facts were re-checked against
their sources, never for a wording change."""

import json
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    overdue = 0
    for p in json.loads((ROOT / "docs/pages.json").read_text()):
        due = date.fromisoformat(p["next_check_due"])
        state = "OVERDUE" if today > due else "due soon" if due - today <= timedelta(days=3) else "ok"
        overdue += state == "OVERDUE"
        print(f"{state}: {p['page']} (checked {p['last_checked']}, due {due})" + ("" if state == "ok" else f"\n  how: {p['how']}"))
    return 1 if overdue else 0


if __name__ == "__main__":
    sys.exit(main())
