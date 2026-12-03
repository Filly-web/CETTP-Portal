# CETTP V3.11.1 – Bank Reconciliation Reset Controls

- Added administrator-only **Clear Matching Only** action for a single account/month. It removes match headers and match items, and returns the period's imported transaction lines to `Unmatched` while retaining uploads, transactions and exceptions.
- Added administrator-only **Reset Entire Reconciliation** action for a single account/month. It removes that period's match records, exceptions, transactions, import batches and approval records; clears opening/closing balances and preparer/reviewer/approver fields; and returns the period to `Not Started`.
- Both actions require an exact confirmation phrase and a browser confirmation. They run in one database transaction and roll back on error.
- Both actions preserve the bank account master, other periods, all unrelated CETTP modules and the period's audit history. A reset audit event is appended after successful completion.
- Clearing matching is blocked while the period is Pending Approval, Approved or Locked. Full reset is administrator-only and can reopen the selected period, including an approved/locked period, after explicit confirmation.
- No database schema migration is required.
