# V3.12.0 – Intelligent Reconciliation Deployment

Deploy this ZIP to the existing CETTP Render service using the current database and environment variables. Do not create a new database and do not reset reconciliation periods.

On startup, the app checks the existing `bank_recon_transactions` table and adds only the missing nullable `cheque_number` and `counterparty` columns. Existing bank accounts, periods, imports, matches, exceptions, audit history and unrelated portal modules are retained.

For matching, import the bank statement and the corresponding GL/Cashbook data into their correct account and month, then run Intelligent Matching. The engine also searches unresolved transactions from earlier periods for that same account. High-confidence unique candidates are automatically confirmed; ambiguous/lower-confidence candidates and grouped totals remain for review.

Use the prior-period outstanding schedule to investigate aged items. Corrected, Reversed or Settled items can be closed with an explanation/reference; the action is audited in the current reconciliation period. Review the Matched Transactions report and the separate Bank/Cashbook exception schedules. Export the full workbook for the movement summary, aging, match details and audit trail.

## Matching controls
- Exact equal amount, same currency and opposite bank-vs-book direction are mandatory.
- Date, reference, cheque number, narration and counterparty contribute to confidence.
- No automatic selection where candidates are ambiguous.
- Matching timestamp, criteria and confidence are retained.

## Validation performed
Python syntax compilation, Jinja template parsing and ZIP integrity checks are performed before release. Live Render/PostgreSQL deployment and end-to-end reconciliation must be tested in the production-like environment before relying on the generated results.
