# CETTP V3.10.0 – Enterprise Bank Reconciliation Improvements

## Included in this release

- Reworked transaction matching so bank and GL references are supporting evidence, not a mandatory matching key.
- Matching now requires equal amounts, matching currency and opposite debit/credit direction (bank credit against GL debit; bank debit against GL credit).
- Added confidence scoring using amount, date proximity, direction, description similarity and optional reference agreement.
- Ambiguous and medium-confidence candidates are held for human confirmation; no ambiguous candidate is silently auto-confirmed.
- Added bounded one-bank-to-many-GL exact-total group proposals, always requiring human confirmation.
- Added a manual one-to-one matching workspace with server-side amount, currency and direction validation.
- Added confirmation/rejection of proposed matches and audit log entries.
- Expanded date parsing to include native Excel dates, Excel serials, ISO dates, `03-Nov-26`, `03-Nov-2026`, `03/11/2026`, and other common formats.
- Normalised import column headings so spacing, punctuation and case differences are tolerated; expanded common ERP and bank statement aliases.
- Added opening/closing balance entry and a formal preliminary adjusted-balance calculation showing bank-only and GL-only transaction effects.
- Preserved the existing additive V3.9.0 schema and production database structure; no existing table is dropped or recreated.

## Important accounting convention

The reconciliation importer stores transaction amount as `credit - debit` for both sources. Consequently, a bank credit is positive while the corresponding GL bank-account debit is negative. A valid match must therefore have equal and opposite signed amounts, in the same currency. Manual matching enforces this rule.

## Deployment

1. Back up the production database before deployment, as standard operational practice.
2. Deploy this source over the existing CETTP service; retain all existing Render environment variables, especially `DATABASE_URL` and `SECRET_KEY`.
3. Do not create a new database. The V3.9.0 additive migration remains part of this source and should be applied using the existing migration/startup procedure if it has not already been applied.
4. Log in with an authorised Tax Compliance or Administrator account and open Bank Reconciliation.
5. Check the seeded account master and import a small sample statement and GL export before processing a full month.

## Known limitations / next development phase

- The import interface currently uses recognised header aliases; a full user-configurable column-mapping profile manager is not yet included.
- Grouped automatic proposals currently cover one bank transaction against two to four GL/Cashbook transactions. Reverse many-to-one and many-to-many group proposal generation is not yet included.
- Monthly outstanding-item carry-forward and automated clearance linking are not yet implemented.
- Internal bank-transfer pairing, anomaly detection, transaction classification learning, and cash forecasting are not yet implemented.
- Proposed adjustment journal workflow/export and a full multi-role preparer/reviewer/approver matrix need further development. Existing administrator approval/locking is retained.
- The formal adjusted-balance calculation is a preliminary arithmetic bridge using unmatched source-side movements. It does not replace item-by-item classification, supporting evidence or review; no period should be approved solely because the arithmetic difference is zero.
- This environment did not have the Flask application dependencies installed, so full Flask/PostgreSQL integration and regression tests could not be executed here. Python syntax compilation succeeded. Run the full test suite in the deployment environment before production rollout.
