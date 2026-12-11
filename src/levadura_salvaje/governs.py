"""Which copy of Regulation Z, E or B governs a section, for whom, as of when.

The first layer of the Radiant over the lending twins (docs/radiant-twins-design-draft-1.md). Each regulation has
two official copies: the Federal Reserve Board's (12 CFR 226, 205, 202) and the CFPB's (12 CFR 1026, 1005, 1002).
Coverage comes from results/twins-authority/TABLE.md (primary sources, eCFR 2026-12-08): the CFPB's copies govern
everyone except motor vehicle dealers covered by Dodd-Frank §1029(a), whom the Board's copies govern. The Board's
parts don't say so in their own text.

"copies_differ" means the section is one of the stale twins judged by blind readers (obs-0179) and re-checked on
2026-12-10 (results/twins-recheck-2026-12/). For a §1029 dealer, the Board's copy governs even where it differs: a
difference isn't an error in the governing text, it's a fact a reader must not miss.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_AS_OF = "2026-12-08"  # eCFR "up to date as of" for title 12 at the re-check
# The CFPB's republished parts start here. Not verified this session; dates before it are refused, not guessed.
CFPB_COPIES_FROM = "2011-12-30"

PARTS = {"Z": ("1026", "226"), "E": ("1005", "205"), "B": ("1002", "202")}
BY_PART = {p: (reg, side) for reg, (cfpb, board) in PARTS.items() for p, side in ((cfpb, "cfpb"), (board, "board"))}
COVERAGE_SOURCE = {
    "Z": "https://www.ecfr.gov/current/title-12/section-1026.1",
    "E": "https://www.ecfr.gov/current/title-12/section-1005.2",
    "B": "https://www.ecfr.gov/current/title-12/section-1002.1",
}
INSTITUTIONS = {"bank", "credit_union", "nonbank_creditor", "motor_vehicle_dealer_1029"}


# Text still printed in the eCFR that has "no force or effect" (results/twins-authority/overdraft-cra-check.md,
# verified on the eCFR of 2026-12-08). Keyed by section; the value names the law and what is void.
# Sections whose eCFR source notes cite the 2024 overdraft rule (89 FR 106836-106838), found by Codex's audit of
# the public page and re-checked by the steward on 2026-12-11. Supplement I to parts 1026 and 1005 also carries it.
VOID = {
    sec: {"how": "congressional disapproval", "law": "Pub. L. 119-10", "signed": "2025-05-09",
          "what": ("amendments made by the 2024 overdraft rule (89 FR 106768), which Congress disapproved; those "
                   "amendments have no force or effect, and the rest of the section stands"),
          "source": "https://www.govinfo.gov/app/details/PLAW-119publ10"}
    for sec in ("1026.2", "1026.4", "1026.60", "1026.62", "1005.10")
}
# eCFR 2026-12-08 §1026.52 still prints the 2024 late-fee rule's $8 safe harbor (89 FR 19202). Vacated by consent
# judgment, Chamber of Commerce v. CFPB, No. 4:24-cv-00213 (N.D. Tex. Apr. 15, 2025). Found by Gemini's audit; the
# steward confirmed the eCFR text and the vacatur in secondary reports (ABA Banking Journal, Holland & Knight). The
# docket itself was not read.
VOID["1026.52"] = {
    "how": "court vacatur", "law": "Chamber of Commerce v. CFPB (N.D. Tex.), judgment of 2025-04-15", "signed": "2025-04-15",
    "what": ("the 2024 credit card late-fee amendments (89 FR 19128), including the $8 safe harbor, which a federal "
             "court vacated; the rest of the section stands"),
    "source": "https://bankingjournal.aba.com/2025/04/court-vacates-cfpb-credit-card-late-fee-rule/",
}


# Sections whose numbers match but whose rules don't (titles on the eCFR of 2026-12-08). Found by Grok's audit of the
# public page, 12-11; the steward compared every pair's title, and this is the only one.
NOT_TWIN = {
    "1026.43": {
        "note": ("§ 226.43 is a different rule (the Board's appraisals for higher-priced mortgage loans); "
                 "§ 1026.43 is the CFPB's ability-to-repay rule. The CFPB's appraisal rule is § 1026.35(c)."),
        "counterpart_of_board": "12 CFR 1026.35(c)",
        "board_coverage": "Board copy: jointly issued appraisal rule, applying to Board-supervised creditors (§ 226.43(g))",
    },
}


class NotModeled(Exception):
    """The question is outside what this tool's sources cover."""


@lru_cache(maxsize=1)
def _stale() -> dict[str, dict]:
    rows = (json.loads(l) for l in (ROOT / "results/twins-recheck-2026-12/recheck.jsonl").open())
    return {r["new"].removeprefix("12 CFR "): r for r in rows if r.get("kind") == "stale_twin" and r.get("still_stale")}


@lru_cache(maxsize=1)
def _audit_key() -> dict[str, str]:
    """new section -> which copy the blind readers saw as "A" ("new" = CFPB, "old" = Board)."""
    rows = (json.loads(l) for l in (ROOT / "results/banking-twins-audit-w1/key.jsonl").open())
    return {r["new"]: r["A_is"] for r in rows}


def _labels(cfpb_sec: str, board_sec: str) -> dict[str, str] | None:
    a_is = _audit_key().get(cfpb_sec)
    if a_is is None:
        return None
    new, old = f"12 CFR {cfpb_sec} (CFPB)", f"12 CFR {board_sec} (Board)"
    return {"A": new, "B": old} if a_is == "new" else {"A": old, "B": new}


@lru_cache(maxsize=1)
def _ratios() -> dict[str, float]:
    rows = (json.loads(l) for l in (ROOT / "results/banking-twins-2025.jsonl").open())
    return {r["new"]: r["ratio"] for r in rows if r.get("kind") == "pair"}


def _parse(section: str) -> tuple[str, str]:
    m = re.fullmatch(r"\s*(?:12\s*CFR\s*)?(\d+)\.(\S+)\s*", section)
    if not m or m[1] not in BY_PART:
        raise ValueError(f"{section!r} is not a section of 12 CFR 226/205/202 or 1026/1005/1002")
    return m[1], m[2]


def governs(section: str, institution: str, as_of: str) -> dict:
    if institution not in INSTITUTIONS:
        raise ValueError(f"unknown institution {institution!r}; one of {sorted(INSTITUTIONS)}")
    if as_of < CFPB_COPIES_FROM:
        raise NotModeled(f"before {CFPB_COPIES_FROM} the CFPB's copies did not exist; not modeled")
    if as_of > DATA_AS_OF:
        raise NotModeled(f"data is as of {DATA_AS_OF}; re-run the twins re-check for later dates")
    part, rest = _parse(section)
    reg, asked_side = BY_PART[part]
    cfpb, board = PARTS[reg]
    gov_side = "board" if institution == "motor_vehicle_dealer_1029" else "cfpb"
    gov_part, other_part = (board, cfpb) if gov_side == "board" else (cfpb, board)
    note = NOT_TWIN.get(f"{cfpb}.{rest}")
    if note:  # same number, different rule: never pair them
        if asked_side == "board":
            return {"regulation": reg, "governing": f"12 CFR {board}.{rest}", "other_copy": note["counterpart_of_board"],
                    "asked_for_non_governing_copy": False, "copies_differ": None, "difference": None,
                    "difference_labels": None, "text_similarity_2025": None, "coverage": note["board_coverage"],
                    "coverage_source": COVERAGE_SOURCE[reg], "board_text_states_its_narrowing": False,
                    "void_text": None, "numbering_note": note["note"], "data_as_of": DATA_AS_OF}
        return {"regulation": reg, "governing": f"12 CFR {cfpb}.{rest}", "other_copy": None,
                "asked_for_non_governing_copy": False, "copies_differ": None, "difference": None,
                "difference_labels": None, "text_similarity_2025": None,
                "coverage": "CFPB copy; the Board has no counterpart rule", "coverage_source": COVERAGE_SOURCE[reg],
                "board_text_states_its_narrowing": False, "void_text": VOID.get(f"{cfpb}.{rest}"),
                "numbering_note": note["note"], "data_as_of": DATA_AS_OF}
    stale = _stale().get(f"{cfpb}.{rest}")
    return {
        "numbering_note": None,
        "regulation": reg,
        "governing": f"12 CFR {gov_part}.{rest}",
        "other_copy": f"12 CFR {other_part}.{rest}",
        "asked_for_non_governing_copy": asked_side != gov_side,
        "copies_differ": stale is not None,
        "difference": stale["reader_note"] if stale else None,
        "difference_labels": _labels(f"{cfpb}.{rest}", f"{board}.{rest}") if stale else None,
        "text_similarity_2025": _ratios().get(f"{cfpb}.{rest}"),
        "coverage": ("Board copy: §1029(a) motor vehicle dealers only" if gov_side == "board"
                     else "CFPB copy: everyone except §1029(a) motor vehicle dealers"),
        "coverage_source": COVERAGE_SOURCE[reg],
        "board_text_states_its_narrowing": False,
        "void_text": VOID.get(f"{gov_part}.{rest}"),
        "data_as_of": DATA_AS_OF,
    }
