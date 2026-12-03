from datetime import date
from types import SimpleNamespace

from app import _bank_recon_parse_date, _bank_recon_header_key, _bank_recon_candidate_score


def test_parse_common_bank_statement_dates():
    assert _bank_recon_parse_date("03-Nov-26") == date(2026, 11, 3)
    assert _bank_recon_parse_date("03/11/2026") == date(2026, 11, 3)
    assert _bank_recon_parse_date("2026-11-03") == date(2026, 11, 3)


def test_header_normalization_ignores_spaces_and_punctuation():
    assert _bank_recon_header_key("GL Date") == _bank_recon_header_key("gl_date")
    assert _bank_recon_header_key("Debit Amount (TZS)") == "debitamounttzs"


def test_match_requires_opposite_bank_gl_direction():
    bank = SimpleNamespace(amount=500000, currency="TZS", transaction_date=date(2026, 11, 3),
                           normalized_reference="BANKREF", description="premium collection")
    gl = SimpleNamespace(amount=-500000, currency="TZS", transaction_date=date(2026, 11, 4),
                         normalized_reference="ERPREF", description="insurance premium receipts")
    result = _bank_recon_candidate_score(bank, gl, 3)
    assert result is not None
    assert "Opposite debit/credit direction" in result[2]


def test_match_rejects_same_direction():
    bank = SimpleNamespace(amount=500000, currency="TZS", transaction_date=date(2026, 11, 3),
                           normalized_reference="REF", description="premium collection")
    gl = SimpleNamespace(amount=500000, currency="TZS", transaction_date=date(2026, 11, 3),
                         normalized_reference="REF", description="premium collection")
    assert _bank_recon_candidate_score(bank, gl, 3) is None


def test_header_row_detection_finds_transaction_table_headings():
    from app import _bank_recon_header_row_score
    assert _bank_recon_header_row_score(["Account Statement", "November 2026"]) == 0
    assert _bank_recon_header_row_score(["Transaction Date", "Narration", "Debit", "Credit", "Balance"]) >= 3


def test_header_row_detection_supports_erp_gl_headings():
    from app import _bank_recon_header_row_score
    assert _bank_recon_header_row_score(["GL Date", "Document Number", "Description", "Debit Amount", "Credit Amount"]) >= 3
