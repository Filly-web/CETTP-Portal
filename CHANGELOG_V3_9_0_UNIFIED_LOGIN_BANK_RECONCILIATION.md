# CETTP V3.9.0 Changelog

## Unified login
- Common `/login` route remains the only credential entry point; role selection is not shown.
- Existing role/account records and credential hashes are preserved.
- Initiators route to their existing dashboard. Tax and Administrator accounts route to the tax workspace; the admin flag remains available for privileged functions.
- Root and logout routes lead to the unified login. Legacy role entry endpoints redirect to it.
- Existing role checks remain server-side. Bank Reconciliation independently enforces Tax Compliance/Administrator access and Administrator-only account management and approvals.

## Bank Reconciliation
- Added eight account records with distinct internal codes for the four external `007008` accounts.
- Added period, import batch, transaction, match, match-item, exception, approval and audit tables.
- Added CSV/XLSX import with standard header recognition, amount/date validation and row-level failure rollback.
- Added exact amount/reference and amount/date automatic matching with duplicate candidate review.
- Added exception classification/status tracking, period submission/approval/locking, statement view and Excel export.
- Added navigation in the Tax Compliance workspace.

## Data protection
- No existing tables are dropped, truncated or recreated.
- New bank reconciliation tables are additive. Existing environment variables and `DATABASE_URL` are not changed.
