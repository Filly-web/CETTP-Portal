CETTP V3.12.20 – Unified Daily Management Digest

- Extends the existing authenticated external scheduler endpoint; no second cron-job.org job is required.
- Keeps Smart To Do List morning prompt, two-hour pending reminders and evening task summary.
- Adds a per-user Tax Compliance / Administrator management digest at 8:00 AM and 5:00 PM EAT.
- Digest reads existing tax deadlines (including manually added calendar entries), open cancellation/endorsement cases, pending EFD requests, investment WHT maturities and certificate follow-ups, and unresolved bank reconciliation exceptions.
- Includes each recipient's Smart To Do progress.
- Uses the existing central Gmail sender and PortalEmailLog idempotency records.
- No database migration or new environment variable. Existing SMART_TODO_CRON_TOKEN and cron-job.org configuration remain in use.

Deployment: replace the current source with this ZIP, redeploy Render, then use the existing cron-job.org job (POST, every 15 minutes, Authorization: Bearer <same token>).
