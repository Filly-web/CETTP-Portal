# CETTP V3.11.2 – BR Detailed Account Analysis GL Import

- Added native recognition for the BR Detailed Account Analysis / Oracle-style GL report layout, including merged-column exports and report metadata above the transaction table.
- Detects the header row containing GL Date, Posting Date and Accounted Amount, then maps transaction references, batch name, counterparty, transaction description and Accounted Currency.
- Uses GL Date for entries in the report month; when the GL Date is outside the report month but Posting Date is within it, uses Posting Date so prior-period source entries posted in the reconciliation month are retained.
- Converts signed Accounted Amount to the bank-reconciliation convention (GL debit to bank asset is negative; GL credit is positive in the source report and is inverted for matching).
- Skips secondary header rows, report totals, opening/closing balance labels and other non-transaction rows.
- Extracts the report opening and closing balances and populates the GL opening/closing fields only when those fields have not already been entered manually.
- No database schema migration; existing accounts, transactions, other modules, login and environment configuration are preserved.
