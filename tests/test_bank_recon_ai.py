from datetime import date
from decimal import Decimal
from types import SimpleNamespace

from app import _bank_recon_ai_candidate_evidence


def transaction(source, *, debit=0, credit=0, reference="REF-100", description="Premium collection",
                counterparty="Britam", currency="TZS", transaction_date=date(2026, 12, 1)):
    return SimpleNamespace(
        source_type=source,
        debit=Decimal(str(debit)),
        credit=Decimal(str(credit)),
        amount=Decimal("0.00"),
        normalized_reference=reference,
        cheque_number=None,
        description=description,
        counterparty=counterparty,
        currency=currency,
        transaction_date=transaction_date,
    )


def test_ai_scores_correct_bank_credit_to_gl_debit_as_high_confidence():
    bank = transaction("BANK", credit=1000)
    gl = transaction("GL", debit=1000)
    score = _bank_recon_ai_candidate_evidence(bank, gl, 3)
    assert score is not None
    assert score[0] >= 95


def test_ai_rejects_wrong_cash_direction_even_when_other_fields_agree():
    bank = transaction("BANK", credit=1000)
    gl = transaction("GL", credit=1000)
    assert _bank_recon_ai_candidate_evidence(bank, gl, 3) is None


def test_ai_rejects_amount_or_currency_mismatch():
    bank = transaction("BANK", credit=1000)
    wrong_amount = transaction("GL", debit=999)
    wrong_currency = transaction("GL", debit=1000, currency="USD")
    assert _bank_recon_ai_candidate_evidence(bank, wrong_amount, 3) is None
    assert _bank_recon_ai_candidate_evidence(bank, wrong_currency, 3) is None


def test_weak_identifiers_are_not_high_confidence():
    bank = transaction("BANK", credit=1000, reference=None, description="Premium collection", counterparty=None)
    gl = transaction("GL", debit=1000, reference=None, description="Unrelated entry", counterparty=None)
    score = _bank_recon_ai_candidate_evidence(bank, gl, 3)
    assert score is not None
    assert score[0] < 80
