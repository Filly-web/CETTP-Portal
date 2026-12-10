from datetime import date
from types import SimpleNamespace

from app import _bank_recon_parse_date, _bank_recon_header_key, _bank_recon_candidate_score, _bank_recon_select_exact_candidate


def test_parse_common_bank_statement_dates():
    assert _bank_recon_parse_date("03-Nov-26") == date(2026, 11, 3)
    assert _bank_recon_parse_date("03/11/2026") == date(2026, 11, 3)
    assert _bank_recon_parse_date("2026-11-03") == date(2026, 11, 3)


def test_header_normalization_ignores_spaces_and_punctuation():
    assert _bank_recon_header_key("GL Date") == _bank_recon_header_key("gl_date")
    assert _bank_recon_header_key("Debit Amount (TZS)") == "debitamounttzs"


def test_match_requires_opposite_bank_gl_direction():
    bank = SimpleNamespace(source_type="BANK", amount=-500000, debit=0, credit=0, currency="TZS",
                           transaction_date=date(2026, 11, 3), normalized_reference="BANKREF",
                           description="consolidated debit")
    gl = SimpleNamespace(source_type="GL", amount=-500000, debit=0, credit=0, currency="TZS",
                         transaction_date=date(2026, 11, 4), normalized_reference="ERPREF",
                         description="staff loan deduction")
    result = _bank_recon_candidate_score(bank, gl, 3)
    assert result is not None
    assert "Correct correspondence" in result[2]
    assert result[0] >= 70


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


def test_br_detailed_account_analysis_gl_report_is_recognised():
    from io import BytesIO
    from datetime import datetime
    from openpyxl import Workbook
    from werkzeug.datastructures import FileStorage
    from app import _bank_recon_read_file

    wb = Workbook()
    ws = wb.active
    ws.title = "BR_General_Ledger_Report_New_03"
    ws.cell(1, 1, "BR Detailed Account Analysis Report")
    ws.cell(13, 1, "Period:")
    ws.cell(13, 2, datetime(2026, 11, 1))
    ws.cell(14, 1, "Opening Balance for Account 250103:")
    ws.cell(15, 44, 1000)
    headers = {
        1: "GL Date", 3: "Natural Account Description", 6: "Transaction Number",
        8: "Transaction Date", 13: "Posting Date", 15: "Document Number",
        23: "Batch Name", 27: "Supplier/Customer Name", 30: "Transaction Source",
        33: "Transaction", 36: "Transaction Description", 44: "Accounted Amount",
        47: "Accounted Currency",
    }
    for col, value in headers.items():
        ws.cell(16, col, value)
    ws.cell(17, 33, "Category")
    # Old source GL date, but posted in November: Posting Date must be used.
    ws.cell(18, 1, datetime(2023, 6, 16))
    ws.cell(18, 13, datetime(2026, 11, 30))
    ws.cell(18, 6, 12345)
    ws.cell(18, 36, "Bank transfer")
    ws.cell(18, 44, 50)
    ws.cell(18, 47, "TZS")
    # GL Date is in November; use it even though Posting Date is in December.
    ws.cell(19, 1, datetime(2026, 11, 5))
    ws.cell(19, 13, datetime(2026, 12, 1))
    ws.cell(19, 15, 987)
    ws.cell(19, 36, "Bank charge")
    ws.cell(19, 44, -30)
    ws.cell(19, 47, "TZS")
    ws.cell(20, 1, "Report Total")
    ws.cell(20, 44, 20)
    ws.cell(21, 1, "Closing Balance for Account 250103:")
    ws.cell(21, 44, 1020)
    stream = BytesIO()
    wb.save(stream)
    wb.close()
    stream.seek(0)

    rows = _bank_recon_read_file(FileStorage(stream=stream, filename="GL - SCB MAIN.xlsx"))
    assert len(rows) == 2
    assert rows[0]["GL Date"].strftime("%Y-%m-%d") == "2026-11-30"
    assert rows[1]["GL Date"].strftime("%Y-%m-%d") == "2026-11-05"
    assert rows[0]["Amount"] == -50
    assert rows[1]["Amount"] == 30
    assert rows.opening_balance == 1000
    assert rows.closing_balance == 1020


def test_exact_amount_candidate_is_not_rejected_by_low_ai_confidence():
    # A two-day posting lag with a one-day configured tolerance gives a low
    # legacy confidence score, but remains an exact accounting candidate.
    bank = SimpleNamespace(source_type="BANK", amount=-38626125, debit=0, credit=0, currency="TZS",
                           transaction_date=date(2026, 11, 28), normalized_reference=None,
                           description="PAY BT CONSOLIDATED DEBIT")
    gl = SimpleNamespace(source_type="GL", amount=-38626125, debit=0, credit=0, currency="TZS",
                         transaction_date=date(2026, 11, 30), normalized_reference=None,
                         description="STAFF LOAN DEDUCTION NOVEMBER")
    scored = _bank_recon_candidate_score(bank, gl, 1)
    assert scored is not None
    candidate = (scored[0], scored[1], gl, scored[2], scored[3])
    selected, ambiguous = _bank_recon_select_exact_candidate([candidate])
    assert selected is not None
    assert ambiguous is False
    assert selected[2] is gl


def test_exact_amount_duplicate_candidates_with_same_date_require_review():
    first = (80.0, 2, SimpleNamespace(id=1), "exact amount", False)
    second = (80.0, 2, SimpleNamespace(id=2), "exact amount", False)
    selected, ambiguous = _bank_recon_select_exact_candidate([first, second])
    assert selected is first
    assert ambiguous is True


def test_exact_reference_can_disambiguate_same_amount_candidates():
    nearest_without_ref = (95.0, 0, SimpleNamespace(id=1), "same amount", False)
    later_with_ref = (75.0, 2, SimpleNamespace(id=2), "same amount and reference", True)
    selected, ambiguous = _bank_recon_select_exact_candidate([nearest_without_ref, later_with_ref])
    assert selected is later_with_ref
    assert ambiguous is False


def test_oper_date_and_value_date_bank_statement_headers_are_detected():
    from io import BytesIO
    from datetime import datetime, date
    from openpyxl import Workbook
    from werkzeug.datastructures import FileStorage
    from app import _bank_recon_read_file, _bank_recon_pick, _bank_recon_parse_date

    wb = Workbook()
    ws = wb.active
    ws.append(["Oper. Date", "Value date", "Description", "Reference", "Debit", "Credit", "Balance"])
    ws.append([datetime(2026, 11, 2), datetime(2026, 11, 2), "Transfer received", "S743974", None, 1321600, 88115336.43])
    ws.append([datetime(2026, 11, 18), datetime(2026, 10, 19), "Cash deposit reversal", "S678960", 236000, None, 88461076.43])
    ws.append([None, None, "Total of entries", None, 236000, 3441460, None])
    ws.append(["Closing Balance as at 30.11.2026", None, None, None, None, None, 89999196.43])
    stream = BytesIO()
    wb.save(stream)
    wb.close()
    stream.seek(0)

    rows = _bank_recon_read_file(FileStorage(stream=stream, filename="30.11.2026.xlsx"))
    assert len(rows) == 2  # Summary and closing-balance rows are excluded.
    date_aliases = ["Operation Date", "Oper. Date", "Oper Date", "Transaction Date", "Date", "Value Date"]
    # Operational date takes precedence over a different value date.
    assert _bank_recon_parse_date(_bank_recon_pick(rows[0], date_aliases)) == date(2026, 11, 2)
    assert _bank_recon_parse_date(_bank_recon_pick(rows[1], date_aliases)) == date(2026, 11, 18)


def test_value_date_is_used_when_operational_date_is_blank():
    from datetime import date
    from app import _bank_recon_pick, _bank_recon_parse_date
    row = {"Oper. Date": None, "Value date": "30.11.2026"}
    value = _bank_recon_pick(row, ["Operation Date", "Oper. Date", "Transaction Date"])
    if value in (None, ""):
        value = _bank_recon_pick(row, ["Value Date", "Value date"])
    assert _bank_recon_parse_date(value) == date(2026, 11, 30)


def test_bank_payee_prefix_is_extracted_from_statement_narration():
    from app import _bank_recon_extract_payee
    assert _bank_recon_extract_payee("3315253  EAGLE SURVEYORS LOSS ASSESSORS|DCB COMMERCIAL BANK|RTGS|INV 11006000063") == "EAGLE SURVEYORS LOSS ASSESSORS"


def test_supplier_name_matching_handles_minor_legal_and_plural_differences():
    from app import _bank_recon_party_similarity
    assert _bank_recon_party_similarity("EAGLE SURVEYORS LOSS ASSESSORS", "EAGLE SURVEYORS AND LOSS ASSESSORS") >= 0.78
    assert _bank_recon_party_similarity("MA SOLUTIONS LIMITED", "MA SOLUTION LIMITED") >= 0.78


def test_br_gl_bank_account_amount_sign_is_preserved_for_cash_impact():
    from io import BytesIO
    from datetime import datetime
    from openpyxl import Workbook
    from werkzeug.datastructures import FileStorage
    from app import _bank_recon_read_file
    wb=Workbook(); ws=wb.active
    headers={1:"GL Date",13:"Posting Date",15:"Document Number",23:"Batch Name",27:"Supplier/Customer Name",30:"Transaction Source",33:"Transaction",36:"Transaction Description",44:"Accounted Amount",47:"Accounted Currency"}
    ws.cell(1,1,"BR Detailed Account Analysis Report")
    for col,value in headers.items(): ws.cell(2,col,value)
    ws.cell(3,1,datetime(2026,11,6)); ws.cell(3,15,192469); ws.cell(3,27,"EAGLE SURVEYORS AND LOSS ASSESSORS")
    ws.cell(3,44,-2452500); ws.cell(3,47,"TZS")
    stream=BytesIO(); wb.save(stream); wb.close(); stream.seek(0)
    rows=_bank_recon_read_file(FileStorage(stream=stream,filename="MAIN GL.xlsx"))
    assert rows[0]["Amount"] == -2452500
    assert rows[0]["Counterparty"] == "EAGLE SURVEYORS AND LOSS ASSESSORS"
