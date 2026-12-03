# V3.9.0 Render Deployment

1. Take a normal Render PostgreSQL backup before deploying.
2. Replace the application source with this release while retaining the existing Render service, `DATABASE_URL`, secrets and start command.
3. Keep the existing build/start commands; `requirements.txt` has not been changed.
4. On startup, CETTP's existing safe `db.create_all()` check creates only missing tables. V3.9.0 adds `bank_recon_*` tables and does not drop or truncate existing records.
5. Confirm `/health` reports `3.9.0-unified-login-bank-reconciliation`.
6. Sign in with existing registered credentials. Initiators should reach Initiator Dashboard; Tax Compliance and Administrator accounts reach the Tax Compliance dashboard. Administrator privileges remain indicated by the existing administrator session flag.
7. An Administrator can use Bank Reconciliation. The eight standard accounts are seeded only when the new account master is empty.
8. Upload a test CSV/XLSX into a test month first. Confirm dates and debit/credit sign conventions against the source bank/GL exports before using operational data.

## Important current limitations
- Import column detection supports common header names but the interactive reusable column-mapping profile workflow is not yet implemented.
- Automatic matching currently covers one-to-one pairs. Grouped one-to-many / many-to-one matching is not yet implemented.
- The reconciliation statement currently reports supplied closing balances and unmatched items; configurable signed adjustment treatment, full adjusted-balance calculation and proposed journal schedules remain to be completed.
- PDF output, aging/carry-forward clearance automation, account editing/deactivation UI, read-only permission granularity and a comprehensive reviewer/segregation-of-duties workflow remain outstanding.
- Regression tests against a live Render PostgreSQL database and the production user's real statement files cannot be run in this local build environment. Validate in a staging deployment before production rollout.
