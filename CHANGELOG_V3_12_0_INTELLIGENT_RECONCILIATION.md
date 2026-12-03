# CETTP V3.12.0 – Intelligent Bank-to-Cashbook Reconciliation

## Improvements
- Intelligent candidate scoring uses mandatory equal-and-opposite signed amount/currency plus date, normalized reference, cheque number, narration similarity and counterparty similarity. Ambiguous or lower-confidence candidates remain pending review; no description-only matching.
- Exact cheque/reference evidence can bridge posting-date differences; date tolerance remains configurable. Matching method/reasons, confidence, creator and matching timestamp are retained on each match and in the reconciliation audit log.
- Matching now considers open unmatched transactions from all earlier periods for the same bank account as well as the current period. Confirmed matches update the original transaction status, removing it from carry-forward/outstanding schedules and placing it in the current period's Matched Transactions report.
- Prior-period unresolved transactions remain visible with original period, age and status. Users can resolve them as Corrected, Reversed or Settled with a mandatory evidence/reference note; the action is recorded against the period in which resolution occurs.
- Reconciliation statement and Excel export include opening outstanding items, prior-period items cleared, new unreconciled items, closing outstanding items, aging buckets, separate Bank Exceptions and Cashbook Exceptions, Matched Transactions and Matching Audit Trail.
- Bank transactions are shown first, followed by their corresponding GL/Cashbook counterpart in the matched report.
- Bank imports now retain cheque number and counterparty fields when present in source files.

## Data safety and migration
- Existing tables and records are preserved. No reset, drop, truncate or destructive migration.
- Startup performs a guarded additive migration adding nullable `cheque_number` and `counterparty` columns to `bank_recon_transactions` only when absent.
- Match history remains in the existing match and match-item tables; audit events remain in `bank_recon_audit_logs`.

## Important operating controls
- Only exact amount/currency with opposite debit-credit direction can be proposed for matching.
- Ambiguous candidates and group matches still require user confirmation.
- Corrected/reversed/settled resolution requires an explanation or evidence reference and is not a substitute for attaching source evidence under the organisation's control framework.
- Validate opening/closing balances and review all exceptions before submitting a period for approval.
