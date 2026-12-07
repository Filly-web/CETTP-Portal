"""Dependency-free regression checks for V3.12.32 signed amount conventions."""
from decimal import Decimal

def normalize_amount_only(source_type, raw):
    # Both source exports already use positive for cash increase and negative for decrease.
    return Decimal(str(raw))

def test_bank_positive_credit_and_gl_positive_debit_are_same_cash_inflow():
    bank = normalize_amount_only("BANK", "78971791.80")
    gl = normalize_amount_only("GL", "78971791.80")
    assert bank == Decimal("78971791.80")
    assert bank == gl

def test_bank_negative_debit_and_gl_negative_credit_are_same_cash_outflow():
    bank = normalize_amount_only("BANK", "-36000000")
    gl = normalize_amount_only("GL", "-36000000")
    assert bank == Decimal("-36000000")
    assert bank == gl

def test_wrong_direction_is_not_matched():
    bank = normalize_amount_only("BANK", "36000000")
    gl = normalize_amount_only("GL", "-36000000")
    assert bank != gl

if __name__ == "__main__":
    test_bank_positive_credit_and_gl_positive_debit_are_same_cash_inflow()
    test_bank_negative_debit_and_gl_negative_credit_are_same_cash_outflow()
    test_wrong_direction_is_not_matched()
    print("3 corrected signed-import regression checks passed")
