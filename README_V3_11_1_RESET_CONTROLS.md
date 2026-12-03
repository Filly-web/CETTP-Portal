# CETTP V3.11.1 – Resetting a Bank Reconciliation

Open **Bank Reconciliation → select account → select month**. At the bottom of the period page, use the **Reset reconciliation** panel.

## Clear Matching Only
Use this when the imported bank and GL data are correct but you want to rerun or redo matching.

- Retains imported bank/GL/Cashbook transactions, import batches and exceptions.
- Deletes match proposals and confirmed match records.
- Returns all period transactions to `Unmatched`.
- Available only before submission/approval/locking.
- Type `CLEAR MATCHES` exactly and confirm.

## Reset Entire Reconciliation
Use this when you want to start the selected account/month from zero and upload fresh source files.

- Deletes that period's bank/GL/Cashbook transactions, import batches, matches, exceptions and approval records.
- Clears bank and GL opening/closing balances and preparer/reviewer/approver fields.
- Sets the period status to `Not Started`.
- Preserves the bank account setup, all other periods, other CETTP modules and the audit history. A reset event is written to the audit history.
- Type `RESET PERIOD` exactly and confirm. This action is irreversible once committed.

Both actions are restricted to users with the existing administrator flag (`is_admin`). The entire reset is scoped to the selected period; it does not truncate or recreate any database table.

## Deployment
Deploy this ZIP to the existing Render service. Keep the existing `DATABASE_URL`, `SECRET_KEY`, mail settings and other environment variables. No database migration is required. Back up production before deployment and test the two reset options in a non-production period first.
