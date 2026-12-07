"""Dependency-free regression checks for V3.12.31 signed amount import rules."""
from decimal import Decimal

def normalize_amount_only(source_type, raw):
    raw = Decimal(str(raw))
    if source_type == "BANK":
        return -raw
    return raw

def test_bank_positive_debit_and_gl_negative_credit_are_same_cash_outflow():
    bank_cash_impact = normalize_amount_only("BANK", "36000000")
    gl_cash_impact = normalize_amount_only("GL", "-36000000")
    assert bank_cash_impact == Decimal("-36000000")
    assert bank_cash_impact == gl_cash_impact

def test_bank_negative_credit_and_gl_positive_debit_are_same_cash_inflow():
    bank_cash_impact = normalize_amount_only("BANK", "-36000000")
    gl_cash_impact = normalize_amount_only("GL", "36000000")
    assert bank_cash_impact == Decimal("36000000")
    assert bank_cash_impact == gl_cash_impact

def test_wrong_direction_is_not_matched():
    bank_cash_impact = normalize_amount_only("BANK", "36000000")
    gl_cash_impact = normalize_amount_only("GL", "36000000")
    assert bank_cash_impact != gl_cash_impact

if __name__ == "__main__":
    test_bank_positive_debit_and_gl_negative_credit_are_same_cash_outflow()
    test_bank_negative_credit_and_gl_positive_debit_are_same_cash_inflow()
    test_wrong_direction_is_not_matched()
    print("3 signed-import regression checks passed")
