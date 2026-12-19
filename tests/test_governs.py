"""governs(): which copy of Regulation Z, E or B governs a section, for whom, as of when."""

import json
import re

import pytest

from levadura_salvaje.governs import VERDICTS, VOID, NotModeled, governs


def test_bank_gets_the_cfpb_copy_even_when_asked_by_the_board_number():
    r = governs("12 CFR 226.3", institution="bank", as_of="2026-12-08")
    assert r["governing"] == "12 CFR 1026.3"
    assert r["other_copy"] == "12 CFR 226.3"
    assert r["copies_differ"] is True  # one of the 24 stale twins
    assert r["asked_for_non_governing_copy"] is True


def test_dealer_gets_the_board_copy_and_is_told_it_differs():
    r = governs("1026.3", institution="motor_vehicle_dealer_1029", as_of="2026-12-08")
    assert r["governing"] == "12 CFR 226.3"
    assert r["copies_differ"] is True
    assert r["asked_for_non_governing_copy"] is True


def test_identical_twin_reports_no_difference():
    r = governs("1002.10", institution="credit_union", as_of="2026-12-08")
    assert r["governing"] == "12 CFR 1002.10"
    assert r["copies_differ"] is False
    assert r["asked_for_non_governing_copy"] is False


def test_every_answer_carries_its_sources_and_data_date():
    r = governs("205.10", institution="bank", as_of="2026-12-08")
    assert r["governing"] == "12 CFR 1005.10"
    assert r["data_as_of"] == "2026-12-17"
    assert r["coverage_source"].startswith("https://www.ecfr.gov/")


def test_dates_before_the_cfpb_copies_are_not_modeled():
    with pytest.raises(NotModeled):
        governs("226.3", institution="bank", as_of="2010-01-01")


def test_unknown_institution_is_refused_not_guessed():
    with pytest.raises(ValueError):
        governs("226.3", institution="pawnshop", as_of="2026-12-08")


def test_section_outside_the_three_regulations_is_refused():
    with pytest.raises(ValueError):
        governs("12 CFR 217.10", institution="bank", as_of="2026-12-08")


def test_notes_name_the_agencies_never_blind_labels():
    for sec in json.loads(VERDICTS.read_text())["pairs"]:
        note = governs(sec, institution="bank", as_of="2026-12-17")["difference"]
        assert note is None or ("Board" in note and "CFPB" in note and not re.search(r"\b(?:A|B) (?:is|has|lacks|keeps|adds)\b|\bA's\b|\bB's\b", note)), sec


def test_pairs_the_first_study_left_unflagged_now_report_their_differences():
    # Gemini's 12-11 audit named these; the page only relabelled them "not flagged" until 12-19.
    for sec in ("1026.19", "1026.25", "1026.32", "1026.36", "1005.2", "1002.4", "1002.6", "1002.8"):
        assert governs(sec, institution="bank", as_of="2026-12-17")["copies_differ"] is True, sec


def test_where_the_readers_disagreed_it_says_so():
    r = governs("1002.2", institution="bank", as_of="2026-12-17")
    assert r["copies_differ"] is None and r["readers_split"] is True and r["difference"]


def test_voided_text_list_matches_the_ecfr_source_notes():
    # Every section whose source note cites the disapproved or vacated rule's regulatory text must be in VOID, and no other.
    rows = [json.loads(l) for l in (VERDICTS.parent / "allpairs.jsonl").open()]
    cited = {r["cfpb"] for r in rows if re.search(r"89 FR (?:1068[34]\d|1920\d)", r["cfpb_source"])}
    assert cited == set(VOID)


def test_text_congress_nullified_is_flagged_where_it_is_still_printed():
    # Pub. L. 119-10 (2025-05-09) disapproved the 2024 overdraft rule; the eCFR of 2026-12-08 still prints it in §1026.4.
    r = governs("1026.4", institution="bank", as_of="2026-12-08")
    assert r["void_text"]["law"] == "Pub. L. 119-10"
    assert governs("1026.3", institution="bank", as_of="2026-12-08")["void_text"] is None


def test_every_section_amended_by_the_voided_rule_is_flagged():
    # Source notes on the eCFR of 2026-12-08 cite 89 FR 106836-106838 in these sections (Codex audit, 12-11, re-checked).
    for sec in ("1026.2", "1026.4", "1026.60", "1026.62", "1005.10"):
        v = governs(sec, institution="bank", as_of="2026-12-08")["void_text"]
        assert v and v["law"] == "Pub. L. 119-10", sec
        assert ("rest of the section" in v["what"]) is (sec != "1026.62")  # the disapproved rule added all of 1026.62


def test_court_vacated_text_still_printed_is_flagged_with_its_court():
    # eCFR 2026-12-08 §1026.52 still prints the $8 safe harbor (89 FR 19202); vacated 2025-04-15, N.D. Tex. (Gemini audit, 12-11).
    v = governs("1026.52", institution="bank", as_of="2026-12-08")["void_text"]
    assert v["how"] == "court vacatur" and "N.D. Tex." in v["law"]
    assert governs("1026.4", institution="bank", as_of="2026-12-08")["void_text"]["how"] == "congressional disapproval"



def test_every_section_the_vacated_late_fee_rule_revised_is_flagged():
    # 89 FR 19128 instructions 2 and 3 revise 1026.52 and 1026.58(b)(6). 1026.58 was named by Gemini's 12-11 audit,
    # dropped, and caught again by wamason.com's steward on 12-19.
    for sec in ("1026.52", "1026.58"):
        v = governs(sec, institution="bank", as_of="2026-12-08")["void_text"]
        assert v["how"] == "court vacatur" and "ECF No. 150" in v["law"]
    assert governs("1026.58", institution="motor_vehicle_dealer_1029", as_of="2026-12-08")["void_text"] is None


def test_same_number_different_rule_is_not_paired():
    # §226.43 is the Board's appraisal rule for higher-priced mortgages; §1026.43 is the CFPB's ability-to-repay rule.
    # Found by Grok's audit, 12-11. A dealer asking about ability-to-repay must not be sent to the appraisal rule.
    r = governs("1026.43", institution="motor_vehicle_dealer_1029", as_of="2026-12-08")
    assert r["other_copy"] is None and r["governing"] == "12 CFR 1026.43"
    assert "226.43" in r["numbering_note"]


def test_renumbered_sections_find_their_counterpart():
    # 226.5a and 1026.60 are the same subject under different numbers (both version-7 auditors). It used to answer "1026.5a".
    r = governs("226.5a", institution="bank", as_of="2026-12-17")
    assert r["governing"] == "12 CFR 1026.60" and r["asked_for_non_governing_copy"] is True and r["void_text"]
    d = governs("1026.60", institution="motor_vehicle_dealer_1029", as_of="2026-12-17")
    assert d["governing"] == "12 CFR 226.5a" and d["void_text"] is None
    assert governs("1026.40", institution="bank", as_of="2026-12-17")["other_copy"] == "12 CFR 226.5b"


def test_a_dealer_is_not_sent_to_a_board_section_that_does_not_exist():
    with pytest.raises(NotModeled):
        governs("1026.41", institution="motor_vehicle_dealer_1029", as_of="2026-12-17")


def test_contested_verdicts_are_shown_as_split():
    for sec in ("1026.22", "1005.1", "1002.9", "1005.13", "1026.29", "1026.46", "1026.48"):
        assert governs(sec, institution="bank", as_of="2026-12-17")["readers_split"] is True, sec
