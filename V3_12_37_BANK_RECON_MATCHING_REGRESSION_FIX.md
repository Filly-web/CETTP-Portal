# CETTP V3.12.37 – Bank Reconciliation Matching Regression Fix

## Changes
- Restored deterministic one-to-one matching as the primary bank reconciliation method.
- Exact cash-impact amount, currency (where supplied), and correct bank/GL cash direction are mandatory matching criteria.
- A unique exact accounting candidate is automatically matched even when a confidence score is reduced by a short posting-date lag or different narration.
- Exact reference/cheque agreement ranks first; otherwise the nearest transaction date ranks first.
- Equally ranked duplicate candidates remain Pending Review to prevent incorrect automatic matching.
- AI and narration similarity remain supporting evidence and cannot veto a unique exact accounting match.
- Grouped matches continue to be proposed for human review.
- No database schema change or migration is required.

## Validation limitations
- Python compilation and targeted source-level checks passed.
- Full pytest collection could not run in the build environment because Flask is not installed.
- No live Render/PostgreSQL reconciliation test was performed. Validate against a backed-up test period before production use.
