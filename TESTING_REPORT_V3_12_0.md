# V3.12.0 Testing Report

## Passed
- `app.py` Python syntax compilation.
- Jinja parsing of all 39 HTML templates.
- Isolated execution of the actual reconciliation scoring functions: equal amount/opposite direction with matching reference/cheque/narration produced a high-confidence candidate; same-direction amounts were rejected.
- Static review of additive schema migration, prior-period matching queries, resolution audit workflow, report worksheets and route/template wiring.

## Not completed in this build environment
- Full pytest suite could not be collected because Flask is not installed in the build container (`ModuleNotFoundError: flask`).
- No live Render/PostgreSQL deployment or production database test was performed.
- End-to-end testing with actual bank and cashbook files remains necessary after deployment.

## Production validation recommended
1. Take a database backup before deployment.
2. Deploy without changing `DATABASE_URL` or resetting any period.
3. Confirm startup logs show successful additive columns migration.
4. Use a test period with a prior-month outstanding cashbook cheque and the corresponding current-month bank debit; run intelligent matching and confirm both lines move to Matched Transactions.
5. Test ambiguous candidates remain Pending Review.
6. Test Corrected, Reversed and Settled resolution with an evidence reference; confirm it appears in the current-period audit trail and no longer appears in closing outstanding items.
7. Reconcile opening/closing balances and inspect the Excel report before submitting the period for approval.
