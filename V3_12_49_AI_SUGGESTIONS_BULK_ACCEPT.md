# CETTP V3.12.49 – AI Suggestions Bulk Acceptance

## Changes
- Added per-suggestion selection checkboxes in Bank Reconciliation AI Suggestions.
- Added Select All / Clear Selection and selected-count feedback.
- Added Accept Selected and Accept All Suggestions actions with confirmation prompts.
- Bulk acceptance applies existing validation rules for unmatched transaction state, source types, currency, signed amount and existing match links.
- Invalid or stale suggestions are skipped and reported in a summary; stale items are marked where transaction records are missing or already used.
- Each successful acceptance creates the existing one-to-one reconciliation match, updates transaction statuses, records reviewer identity/time on the suggestion, and writes an audit event.
- Preserved the individually accepting/rejecting actions and the scrollable suggestions list.

## Data and deployment safety
- No database schema migration or reset is required.
- Existing tables, records, roles, and environment settings are unchanged.
- Bulk acceptance is disabled when the reconciliation period is Approved or Locked.

## Validation
- `app.py` passed Python syntax compilation.
- ZIP archive integrity checked after packaging.
- Not live-tested against Render production data.
