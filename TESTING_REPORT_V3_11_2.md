# V3.11.2 validation report

## Source-file inspection

Inspected the supplied `GL - SCB MAIN.xlsx` workbook and identified the `BR_General_Ledger_Report_New_03` worksheet. The report uses a multi-row report header, merged-column layout, separate opening/closing balance rows, and an additional secondary header row.

The report-specific extraction logic identified 260 non-zero transaction rows. Using the report-month rule, all 260 rows resolve to November 2026. The source Accounted Amount total is TZS -118,356,642.23; the extracted opening balance is TZS 13,817,050.80 and closing balance is TZS -104,539,591.00. The 260 rows are imported using the inverted signed Accounted Amount convention required by the existing bank-to-GL matcher.

## Checks performed

- `python -m py_compile app.py tests/test_bank_recon_logic.py` passed.
- Added a regression test for the BR Detailed Account Analysis layout, including date selection, signed amount conversion, and opening/closing balance extraction.
- Actual workbook structure and transaction totals were independently checked with `openpyxl`.
- ZIP integrity checked after packaging.

## Not performed

The Flask application and pytest suite could not be executed in this environment because Flask is not installed (`ModuleNotFoundError: No module named 'flask'`). No live PostgreSQL or Render deployment test was performed. Deploy and test against a non-production reconciliation period before using the new importer on live records.
