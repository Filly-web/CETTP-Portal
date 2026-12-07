# CETTP V3.12.28 – Management Digest Duplicate-Send Protection

## Fix
- Added a PostgreSQL transaction-level advisory lock for each management digest date/time slot.
- The digest slot is reserved in `portal_email_logs` before the Gmail SMTP send is attempted.
- Overlapping 15-minute scheduler requests now serialize on the same slot and skip sending when a successful send or active reservation exists.
- Failed sends remain eligible for a later retry. Abandoned `processing` reservations are considered stale after 30 minutes and can then be retried.
- Retains the existing 8:00 AM and 5:00 PM East Africa Time digest schedule, 15-minute external cron endpoint, central Gmail delivery and recipient `faugusti@britam.co.tz`.
- No changes to task reminder cadence or other CETTP modules.

## Deployment
Replace the application source with this ZIP and deploy using the existing Render configuration. No new environment variables or database schema migration are required. Keep the existing `SMART_TODO_CRON_TOKEN` and external cron configuration unchanged.

## Validation and limitation
Python compilation and ZIP integrity checks are performed on this package. Live Render, PostgreSQL concurrency, and Gmail delivery tests have not been performed here. SMTP delivery and database logging cannot be made mathematically atomic across external Gmail and PostgreSQL; if a process crashes after Gmail accepts a message but before the success state is persisted, a retry after the 30-minute stale-reservation window could still produce a duplicate. Normal overlapping cron requests are protected by the database lock and pre-send reservation.
