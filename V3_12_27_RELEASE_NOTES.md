# V3.12.27 – Digest Deduplication, Manual Allocation & Final Reconciliation Workbook

## Changes
- Daily management digest now uses one global event key for the 8:00 AM and 5:00 PM EAT slots and sends one consolidated email to faugusti@britam.co.tz. The 15-minute external scheduler remains a checker.
- Manual allocation selection lists show transaction amounts; selected Bank and GL totals, counts and allocation difference update in the browser as selections change.
- Removed the active Send for Approval and approval action controls from the bank reconciliation period page. Historical approval data and backend history are retained.
- Final Excel export now contains exactly eight worksheets, in this order: Reconciliation Statement; Note 1 – Bank Credits not in GL; Note 2 – GL Credits not in Bank; Note 3 – Bank Debits not in GL; Note 4 – GL Debits not in Bank; Matched Transactions; Outstanding Items Movement; Reconciliation Audit Trail.
- Main statement includes hyperlinks to the four supporting note schedules. Note schedules include source transaction IDs, dates, references, descriptions, amounts and ageing.

## Important implementation notes
- No intentional database schema migration is included.
- Existing database, users, credentials, environment variables, Gmail SMTP configuration and cron-job.org schedule are retained.
- The export uses existing signed amount conventions: Bank credits positive/debits negative; GL/Cashbook debits positive/credits negative.
- Manual allocation server-side balance and eligibility validation remains authoritative; browser totals are informational only.
- The workbook's note schedules classify currently outstanding lines from current/prior periods using source type and signed amount.

## Validation
- Run Python compilation and ZIP integrity checks before deployment.
- Live Render, PostgreSQL and Gmail delivery tests have not been performed in this environment.
