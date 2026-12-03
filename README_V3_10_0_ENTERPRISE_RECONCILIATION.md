# Britam CETTP V3.10.0 – Enterprise Bank Reconciliation

This release builds on the existing CETTP V3.9.0 source. It improves the Bank Reconciliation module without replacing the application or changing its database connection.

## Key change

Bank and GL references are no longer treated as the main matching key. The engine compares equal amounts, opposite debit/credit direction, date proximity, description similarity and optional reference agreement. Uncertain matches require user confirmation.

## Import date format

The importer accepts native Excel dates and common strings including `YYYY-MM-DD`, `DD/MM/YYYY`, `DD-MMM-YY` and `DD-MMM-YYYY`. Use a clear transaction date heading such as `Transaction Date`, `GL Date`, `Posting Date` or `Document Date`.

## GL / Bank accounting direction

- Bank statement credit = positive cash movement.
- Bank statement debit = negative cash movement.
- GL bank-account debit = negative under the importer's `credit - debit` storage convention.
- GL bank-account credit = positive under that convention.
- Therefore, matching bank and GL lines should have equal and opposite signed amounts.

## Deployment safety

Keep the existing Render service, PostgreSQL database and environment variables. Do not reset or recreate the database. Preserve `DATABASE_URL`, `SECRET_KEY`, mail configuration and current authentication settings. Back up the database before deployment.

See `CHANGELOG_V3_10_0_ENTERPRISE_BANK_RECONCILIATION.md` and `TESTING_REPORT_V3_10_0.md` for included functionality and limitations.
