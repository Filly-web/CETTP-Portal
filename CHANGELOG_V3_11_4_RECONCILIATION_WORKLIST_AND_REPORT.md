# CETTP V3.11.4 – Reconciliation Worklist, VAT Review and Full Excel Statement

- Added separate Unmatched / To Review, Matched and All Transactions views with live counts. The default worklist opens on unmatched items.
- Added VAT on Bank Charges to the exception categories.
- Expanded Excel export into a full workbook: formal reconciliation statement, matched transactions, unmatched/pending/exception transactions, exceptions, and a VAT-on-bank-charges review schedule.
- The VAT schedule identifies likely bank-charge debits from descriptions and calculates an indicative 18% estimate. This is a review aid only; input VAT must not be claimed without confirming the applicable VAT treatment and valid supporting tax invoice. The VAT rate and GL/tax-invoice VAT amount are editable in Excel.
- No database schema changes or migrations. Existing records, authentication, deployment settings and unrelated modules are preserved.
