# CETTP V3.12.18 — Daily Tax Compliance Status Digest

## Digest contents
- Overdue return/manual deadlines and all open deadlines due within the next five calendar days, with owner, period and status.
- Open cancellation/endorsement cases with aging buckets (0–5, 6–10, 11–30 and over 30 days), oldest items first.
- Cancellation tracker items not yet approved.
- Pending EFD invoice requests with reference, supplier, initiator, status and age.
- Investment WHT items with upcoming/missed maturity or filing dates, expected/actual WHT and outstanding balance.
- A short action summary.

## Schedule
Create a Render Cron Job using the same repository, branch, build command and environment variables as the CETTP web service.
- Command: `python daily_status_digest.py`
- Schedule (UTC): `0 5,14 * * *`
- This sends at 08:00 and 17:00 East Africa Time (Africa/Dar_es_Salaam, UTC+3).

Render Cron schedules use UTC. Do not schedule the job on the web service process: a Render web instance can restart or sleep, while a Cron Job runs independently. Keep the existing `calendar_reminders.py` job if you still want its individual per-deadline emails; the digest is an additional consolidated message.

## Configuration
Use the existing central Gmail settings unchanged: `SMTP_USERNAME`, `SMTP_PASSWORD`, `SMTP_FROM`, `SMTP_PORT`. Set `CETTP_TAX_COMPLIANCE_EMAIL` to the Tax Compliance distribution list (comma- or semicolon-separated). The script sends through `_central_send_email`, so delivery is logged in the central portal email log.

## Database and deployment
No database schema change is introduced. The digest reads existing live records and sends a single consolidated email per scheduled run. It is idempotent for each date/time slot after a successful send.
