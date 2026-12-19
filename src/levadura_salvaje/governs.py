"""Which copy of Regulation Z, E or B governs a section, for whom, as of when.

The first layer of the Radiant over the lending twins (docs/radiant-twins-design-draft-1.md). Each regulation has
two versions in the CFR: the Federal Reserve Board's (12 CFR 226, 205, 202) and the CFPB's (12 CFR 1026, 1005, 1002).
Coverage comes from results/twins-authority/TABLE.md (primary sources, eCFR 2026-12-08): the CFPB's copies govern
everyone except motor vehicle dealers covered by Dodd-Frank §1029(a), whom the Board's copies govern. The Board's
parts don't say so in their own text.

"copies_differ" is True when the two texts differ in substance: one of October's 24 (obs-0179), or judged substantive by
both reader families in the comparison of every pair on the eCFR of 2026-12-17 (results/twins-allpairs-2026-12-19/). It is
None where the two families disagreed ("readers_split"). Until 2026-12-19 it covered only the 24, which undercounted by half.
For a §1029 dealer, the Board's copy governs even where it differs: a difference isn't an error in the governing text, it's
a fact a reader must not miss.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_AS_OF = "2026-12-17"  # eCFR "up to date as of" for title 12 at the all-pairs comparison
VERDICTS = ROOT / "results/twins-allpairs-2026-12-19/verdicts.json"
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
# The eCFR of 2026-12-17 still displays the 2024 late-fee rule in §1026.52(b) and §1026.58(b)(6). The rule's amendatory
# instructions 2 and 3 (89 FR 19128, regulatory text at 19202) revise both sections. Vacated by the Order & Final Judgment
# of 2025-04-15, ECF No. 150, Chamber of Commerce v. CFPB, No. 4:24-cv-00213-P (N.D. Tex.), read by the steward
# 2026-12-19. §1026.52 was found by Gemini's 12-11 audit, which also named §1026.58; that half was dropped until
# wamason.com's steward caught it on 12-19.
_LATE_FEE = {
    "how": "court vacatur",
    "law": "Chamber of Commerce v. CFPB, No. 4:24-cv-00213-P (N.D. Tex.), judgment of 2025-04-15 (ECF No. 150)",
    "signed": "2025-04-15",
    "source": "https://storage.courtlistener.com/recap/gov.uscourts.txnd.387342/gov.uscourts.txnd.387342.150.0.pdf",
}
VOID["1026.62"] = {**VOID["1026.62"], "whole_section": True, "what": (
    "the whole section, which the 2024 overdraft rule (89 FR 106768) added and Congress disapproved")}
VOID["1026.52"] = {**_LATE_FEE, "what": (
    "the 2024 credit card late-fee amendments (89 FR 19128), including the $8 safe harbor, which a federal court "
    "vacated; the rest of the section stands")}
VOID["1026.58"] = {**_LATE_FEE, "what": (
    "paragraph (b)(6) as revised by the 2024 credit card late-fee rule (89 FR 19128), which a federal court vacated; "
    "the rest of the section stands")}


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


# Same rule, different number. The all-pairs comparison paired by number, so these have no verdict. Found by both auditors
# of version 7 (the Board's §226.5a and the CFPB's §1026.60 have the same title).
RENUMBERED = {"1026.60": "226.5a", "1026.40": "226.5b"}


class NotModeled(Exception):
    """The question is outside what this tool's sources cover."""


@lru_cache(maxsize=1)
def _verdicts() -> dict[str, dict]:
    return json.loads(VERDICTS.read_text())["pairs"]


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
    board_no = RENUMBERED.get(f"{part}.{rest}") if asked_side == "cfpb" else f"{part}.{rest}"
    if board_no in RENUMBERED.values():
        new = next(c for c, b in RENUMBERED.items() if b == board_no)
        gov, other = (board_no, new) if institution == "motor_vehicle_dealer_1029" else (new, board_no)
        return {"regulation": reg, "governing": f"12 CFR {gov}", "other_copy": f"12 CFR {other}",
                "asked_for_non_governing_copy": f"{part}.{rest}" != gov, "copies_differ": None, "readers_split": False,
                "difference": None, "text_similarity": None,
                "coverage": ("Board copy: §1029(a) motor vehicle dealers only" if gov == board_no
                             else "CFPB copy: everyone except §1029(a) motor vehicle dealers"),
                "coverage_source": COVERAGE_SOURCE[reg], "board_text_states_its_narrowing": False,
                "void_text": VOID.get(gov), "data_as_of": DATA_AS_OF,
                "numbering_note": (f"The same subject has different numbers in the two versions: § {board_no} (Board) and "
                                   f"§ {new} (CFPB). Their texts were not compared.")}
    cfpb, board = PARTS[reg]
    gov_side = "board" if institution == "motor_vehicle_dealer_1029" else "cfpb"
    gov_part, other_part = (board, cfpb) if gov_side == "board" else (cfpb, board)
    note = NOT_TWIN.get(f"{cfpb}.{rest}")
    if note:  # same number, different rule: never pair them
        if asked_side == "board":
            return {"regulation": reg, "governing": f"12 CFR {board}.{rest}", "other_copy": note["counterpart_of_board"],
                    "asked_for_non_governing_copy": False, "copies_differ": None, "difference": None,
                    "readers_split": False, "text_similarity": None, "coverage": note["board_coverage"],
                    "coverage_source": COVERAGE_SOURCE[reg], "board_text_states_its_narrowing": False,
                    "void_text": None, "numbering_note": note["note"], "data_as_of": DATA_AS_OF}
        return {"regulation": reg, "governing": f"12 CFR {cfpb}.{rest}", "other_copy": None,
                "asked_for_non_governing_copy": False, "copies_differ": None, "difference": None,
                "readers_split": False, "text_similarity": None,
                "coverage": "CFPB copy; the Board has no counterpart rule", "coverage_source": COVERAGE_SOURCE[reg],
                "board_text_states_its_narrowing": False, "void_text": VOID.get(f"{cfpb}.{rest}"),
                "numbering_note": note["note"], "data_as_of": DATA_AS_OF}
    pair = _verdicts().get(f"{cfpb}.{rest}")
    verdict = pair["verdict"] if pair else None
    if pair is None and gov_side == "board":  # never invent a Board section number, or tell a dealer the CFPB's governs
        raise NotModeled(f"12 CFR {cfpb}.{rest} and {board}.{rest} are not a compared pair; whether the CFPB's section "
                         "reaches a §1029 dealer depends on the activity (12 U.S.C. 5519(b))")
    return {
        "numbering_note": None,
        "regulation": reg,
        "governing": f"12 CFR {gov_part}.{rest}",
        "other_copy": f"12 CFR {other_part}.{rest}" if pair else None,
        "asked_for_non_governing_copy": asked_side != gov_side,
        "copies_differ": {"differs": True, "no_substantive_difference": False}.get(verdict),
        "readers_split": verdict == "split",
        "difference": pair["note"] if verdict in ("differs", "split") else None,
        "text_similarity": pair["ratio"] if pair else None,
        "coverage": ("Board copy: §1029(a) motor vehicle dealers only" if gov_side == "board"
                     else "CFPB copy: everyone except §1029(a) motor vehicle dealers"),
        "coverage_source": COVERAGE_SOURCE[reg],
        "board_text_states_its_narrowing": False,
        "void_text": VOID.get(f"{gov_part}.{rest}"),
        "data_as_of": DATA_AS_OF,
    }
