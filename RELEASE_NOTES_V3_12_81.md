# CETTP V3.12.81 – Fix Smart To-Do management digest email-log event type

- Fixes the cron-job.org HTTP 500 caused by the Smart To-Do management digest reservation insert omitting the required `portal_email_logs.event_type` value.
- Writes `event_type='management_digest'` for both the pre-send reservation and the central email audit record.
- Adds `event_type` to the `PortalEmailLog` model and supplies a backward-compatible default for other central email callers.
- Maps the already-existing production `event_type` column in the ORM; no database schema migration is introduced.
- Keeps the existing PostgreSQL advisory-lock duplicate-prevention flow, digest schedule, recipients, and notification behavior.
- Keeps the unified cron endpoint's independent module error handling so one notification module does not prevent the others from running.
- Preserves the original Britam Word credit note template and all existing CETTP workflows and files.

Validation performed: Python syntax compilation and ZIP integrity/file-count checks. No live Render, PostgreSQL, or SMTP test was performed.
