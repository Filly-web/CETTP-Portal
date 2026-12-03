# CETTP V3.11.2 – Importing BR Detailed Account Analysis as GL

1. Open **Bank Reconciliation** and select the bank account and reconciliation month.
2. Under **Import transactions**, select **ERP General Ledger** as the source.
3. Upload the original BR Detailed Account Analysis `.xlsx` report; no reformatting or template conversion is required.
4. CETTP recognises the report headings and imports the dated, non-zero Accounted Amount rows. It uses the report month to choose GL Date where applicable, and falls back to Posting Date for an older GL Date posted in the selected month.
5. The report's opening and closing balances are captured into the GL balance fields only if those fields are blank. Manually entered balances are not overwritten.

The parser ignores report titles, account parameter lines, secondary header rows, report totals, and opening/closing balance lines as transaction records. It uses Accounted Amount and Accounted Currency rather than Entered Amount/Currency. The signed GL amount is inverted for bank reconciliation matching so that the GL and bank sides use opposite debit/credit directions.

## Scope and limitations

- Supports this BR Detailed Account Analysis Excel layout (`.xlsx`) and the existing generic Excel/CSV import formats.
- Does not add PDF or scanned-report OCR.
- The imported rows remain subject to the selected reconciliation period validation and the existing matching/review workflow.
- No database migration is required. Keep the existing Render environment variables and database.
