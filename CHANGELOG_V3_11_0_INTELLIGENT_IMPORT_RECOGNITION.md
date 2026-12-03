# CETTP V3.11.0 – Intelligent Bank / GL Import Recognition

## Included
- CSV delimiter detection for comma, semicolon, tab and pipe-delimited exports.
- Excel workbook scanning across worksheets to select the sheet with the strongest transaction-table header signal.
- Header-row discovery within the first 40 rows, allowing report titles, account metadata and blank rows before the transaction table.
- Skips blank rows and repeated page/table headings after the header.
- Expanded common bank and ERP column aliases for transaction date, reference, narrative, debit, credit, amount and balance.
- Supports single signed amount columns accompanied by common Dr/Cr indicators, in addition to separate debit and credit columns.
- Clear error when a transaction header cannot be recognised; imports remain atomic, so a failed batch is rolled back.
- Existing native Excel date and common text-date parsing retained, including `03-Nov-26`.
- Existing bank/GL matching, approvals, reconciliation accounts and database schema retained.

## Important limits
- This is automatic structural recognition for CSV and XLSX. It does not yet perform semantic AI inference for arbitrary unnamed columns, PDF extraction, OCR of scanned statements, or a user-facing assisted column-mapping preview.
- The header row must contain recognisable terms for at least two transaction-table fields. A file with generic headings such as `Column A`, `Column B` requires a future assisted/manual mapping screen.
- When an export uses a signed amount without a Dr/Cr indicator, its sign must already correctly represent the transaction direction. The importer will not guess the sign.
- A statement containing multiple accounts or currencies should be split by account/currency before import; automatic account assignment from statement contents is not included.

## Deployment safety
- No database schema migration is introduced in V3.11.0.
- Do not reset, recreate, truncate or replace the production database.
- Keep the existing Render service, `DATABASE_URL`, `SECRET_KEY`, mail settings and authentication configuration.
- Back up the production database before deployment and test with sample files before processing a full period.
