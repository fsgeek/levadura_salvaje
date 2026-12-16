"""governs(): which copy of Regulation Z, E or B governs a section, for whom, as of when."""

import pytest

from levadura_salvaje.governs import governs, NotModeled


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
    r = governs("1002.2", institution="credit_union", as_of="2026-12-08")
    assert r["governing"] == "12 CFR 1002.2"
    assert r["copies_differ"] is False
    assert r["asked_for_non_governing_copy"] is False


def test_every_answer_carries_its_sources_and_data_date():
    r = governs("205.10", institution="bank", as_of="2026-12-08")
    assert r["governing"] == "12 CFR 1005.10"
    assert r["data_as_of"] == "2026-12-08"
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


def test_the_readers_blind_labels_are_decoded_not_passed_through_bare():
    # The audit randomized which copy was "A". A note quoted without its key can name the wrong agency.
    r = governs("226.3", institution="bank", as_of="2026-12-08")
    assert r["difference_labels"] == {"A": "12 CFR 1026.3 (CFPB)", "B": "12 CFR 226.3 (Board)"}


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
        assert "rest of the section" in v["what"]


def test_court_vacated_text_still_printed_is_flagged_with_its_court():
    # eCFR 2026-12-08 §1026.52 still prints the $8 safe harbor (89 FR 19202); vacated 2025-04-15, N.D. Tex. (Gemini audit, 12-11).
    v = governs("1026.52", institution="bank", as_of="2026-12-08")["void_text"]
    assert v["how"] == "court vacatur" and "N.D. Tex." in v["law"]
    assert governs("1026.4", institution="bank", as_of="2026-12-08")["void_text"]["how"] == "congressional disapproval"


def test_same_number_different_rule_is_not_paired():
    # §226.43 is the Board's appraisal rule for higher-priced mortgages; §1026.43 is the CFPB's ability-to-repay rule.
    # Found by Grok's audit, 12-11. A dealer asking about ability-to-repay must not be sent to the appraisal rule.
    r = governs("1026.43", institution="motor_vehicle_dealer_1029", as_of="2026-12-08")
    assert r["other_copy"] is None and r["governing"] == "12 CFR 1026.43"
    assert "226.43" in r["numbering_note"]
