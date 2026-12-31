# CETTP V1.0 and V1.1 — Release History

## V1.0 — Official Baseline Release

Established CETTP V1.0 as the official baseline for the Tax Compliance & Cancellation Tracking Portal, including the Reinsurance digital invoice workflow, administrator-only sensitive controls, and Investment WHT maturity-year categorisation.

## V1.1 — Management Dashboards and Financial Reporting

- Added a year-filtered invoice management dashboard with monthly invoice counts and gross values.
- Added invoice category comparisons for Medical, GI, Manual and Reinsurance, including net, VAT and gross amounts.
- Added year-filtered workflow statistics for pending, approved, rejected, processed and in-progress requests.
- Added annual invoice volume and gross-value summaries.
- Added Investment WHT maturity-year summaries for investment counts, expected WHT, actual WHT, matured outstanding WHT and outstanding case counts.
- Added an overall matured outstanding WHT total.
- Reporting is read-only and uses existing records; no database schema migration or destructive data operation is included.

## Reporting definitions

- Invoice period is based on the EFD request creation date.
- Digital invoice type is read from the saved invoice payload; requests without a digital invoice record are classified as Manual.
- Processed invoices are requests with Completed status.
- Pending includes Pending, Resubmitted, Correction Requested and Returned for Amendment.
- Approved counts only explicit approved status labels; Under Review and Processing are shown separately as In progress.
- Investment WHT year is based on maturity date. Outstanding WHT follows the existing Investment WHT maturity and reconciliation calculation.
- Manual invoice value is included when the existing request amount is available; records without a reliable amount remain counted but contribute zero to value totals.
