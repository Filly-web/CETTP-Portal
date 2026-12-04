# CETTP V3.12.19 – External Smart To Do Scheduler

- Adds a token-protected POST endpoint at `/smart-to-do/scheduled-check` for cron-job.org or another external scheduler.
- No Render Cron Job, GitHub repository, extra worker, or continuously running process is required.
- Set `SMART_TODO_CRON_TOKEN` in the Render web service environment. Use a long random secret (at least 32 characters).
- Configure cron-job.org to POST to `https://YOUR-CETTP-DOMAIN/smart-to-do/scheduled-check` every 15 minutes, with header `Authorization: Bearer YOUR_TOKEN`.
- CETTP reads tasks from its existing PostgreSQL database and sends mail through the existing central Gmail configuration.
- Morning reminder is sent once per user on the local day when the scheduler runs during 08:00–08:59 Africa/Dar_es_Salaam. Evening summary is sent once per user during 17:00–17:59. Successful sends are deduplicated using the existing central portal email log.
- Pending task reminders begin after two hours and repeat at two-hour intervals; the task reminder timestamp is advanced only after successful email delivery. Completed tasks are excluded.
- Existing Smart To Do access restrictions remain: Tax Compliance and Administrators only.

## Deployment
1. Deploy this ZIP to the existing CETTP Render web service. No database migration is required for this scheduler change.
2. In Render Environment, add `SMART_TODO_CRON_TOKEN` with a strong random value. Keep it private.
3. In cron-job.org create a job with method POST, URL `https://YOUR-CETTP-DOMAIN/smart-to-do/scheduled-check`, schedule every 15 minutes, and header `Authorization: Bearer <same token>`.
4. Save and run the job manually once. HTTP 200 with JSON `ok: true` confirms the endpoint ran. A successful HTTP response confirms processing, not necessarily Gmail delivery; inspect CETTP Email Logs for delivery status.
5. Keep existing `DATABASE_URL`, `SMTP_USERNAME`, `SMTP_PASSWORD`, and `SMTP_FROM` environment variables unchanged.

## Security
The endpoint is excluded from browser CSRF checks because it is machine-to-machine, but requires the secret bearer token. Do not expose the token in screenshots or share it in chat. Rotate it in Render and cron-job.org if exposed.
