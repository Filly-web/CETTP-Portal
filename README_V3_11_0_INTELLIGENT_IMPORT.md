# Britam CETTP V3.11.0 – Intelligent Bank Reconciliation Import

This release extends the existing CETTP V3.10.0 source. It does not create a new application or replace the existing database.

## Importing bank and GL files
1. Open Bank Reconciliation and select the bank account and reconciliation month.
2. Choose the correct source type: Bank Statement, GL or Cashbook.
3. Upload the original `.xlsx` or `.csv` export. Do not rearrange the columns or insert a new template.
4. CETTP scans the workbook sheets and the first 40 rows to identify the transaction table headings. It recognises common date, reference, narrative, debit, credit, amount and balance headings.
5. Review the imported transaction count and investigate any import error before continuing.

The importer supports native Excel dates and common text dates, including `YYYY-MM-DD`, `DD/MM/YYYY` and `03-Nov-26`. If a date is present but the error says it is required, check whether the date column heading is recognisable and whether the correct worksheet contains the transaction table.

## Supported files
- Excel `.xlsx`
- CSV `.csv` using comma, semicolon, tab or pipe delimiters

PDF and scanned statements are not enabled in this release. Unnamed generic columns still require a future manual mapping workflow. Separate files by bank account and currency.

## Deployment
- Deploy over the existing CETTP Render service.
- Preserve all existing environment variables, especially `DATABASE_URL` and `SECRET_KEY`.
- No new database migration is required for V3.11.0.
- Do not reset or recreate the production database.
- Back up production data and test sample bank and GL exports before full use.

See `CHANGELOG_V3_11_0_INTELLIGENT_IMPORT_RECOGNITION.md` and `TESTING_REPORT_V3_11_0.md`.
