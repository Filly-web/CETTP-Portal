# V3.12.25 – Bank Reconciliation Match Review & Allocation

## Purpose
Improve the resolution workflow for transactions placed in `Pending Review` after intelligent matching.

## Changes
- Added a dedicated Pending Match Review queue showing bank-side and GL/Cashbook-side proposal members.
- Displays the system reason for review, including similarly ranked candidate matches, confidence scores below 60%, and grouped exact-total candidates.
- Reviewers can confirm or reject a proposal and record an optional reviewer note. Decisions are written to the existing bank reconciliation audit log.
- Added manual allocation supporting one-to-one, one-bank-to-many-GL, and many-bank-to-one-GL allocations.
- Manual allocation accepts eligible `Unmatched` and `Pending Review` transactions, allowing a reviewer to replace an unsuitable machine proposal.
- Server validates account ownership, period, source side, status, common currency, opposite signed totals and a maximum 0.01 difference before confirming.
- Confirmed allocations are stored in the existing `bank_recon_matches` and `bank_recon_match_items` tables and included in the existing matched report.
- Replaced proposals are retained in the audit log; unselected lines from those proposals return to `Unmatched` for further review.

## Database / deployment
- No schema migration or new environment variable required.
- Uses existing match, match-item and audit-log tables.
- Existing imports, matching, exception handling, carry-forward, approvals and exports are retained.

## Validation
- Python compilation passed for `app.py`, `smart_todo_reminders.py`, and `calendar_reminders.py`.
- Jinja parsing passed for `templates/bank_recon_period.html`.
- ZIP integrity checked after packaging.
- Existing pytest module could not be run in this container because Flask is not installed in the validation environment; no live Render database test was performed.
