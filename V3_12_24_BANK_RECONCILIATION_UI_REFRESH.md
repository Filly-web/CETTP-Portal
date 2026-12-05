# V3.12.24 – Bank Reconciliation UI Refresh

## Changes
- Redesigned the Bank Reconciliation landing page with a modern finance-workspace layout inspired by the supplied reference.
- Added live summary indicators for unmatched transaction lines, suggested matches awaiting review, matched-line percentage, and open exceptions.
- Added an account worklist with period status, responsible officer, and direct workspace access.
- Added a dynamic attention panel for accounts whose selected period is not yet reconciled, approved, or locked.
- Refreshed the account-period workspace styling, including heading, metric cards, panels, tables, and scrollable transaction lists.
- Retained existing account setup, imports, matching, exception handling, approvals, exports, reset controls, URLs, permissions, and database schema.

## Data definitions
- Unmatched: transaction lines with status `Unmatched` or `Exception`.
- Suggested matches: transaction lines with status `Pending Review`.
- Matched percentage: matched transaction lines divided by all imported transaction lines in the selected month.
- Open exceptions: exceptions not marked `Resolved` or `Included in Reconciliation`.

## Deployment
Replace the existing source with this package and redeploy the existing Render service. No database migration or environment-variable change is required.

## Validation
Python syntax compilation, Jinja template parsing (where available), and ZIP integrity checks are run on the package. Live Render/database validation is not included.
