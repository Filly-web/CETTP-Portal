# V3.12.39 – Management Digest Scheduler Recovery

## Changes
- Restores reliable 08:00 and 17:00 East Africa Time management digest processing when the external scheduler polls CETTP.
- Adds catch-up handling: a delayed poll during the day can still send the morning digest; a poll after 17:00 can send any missed morning digest followed by the evening digest.
- Retains one-per-date/per-slot duplicate protection and retries failed deliveries on subsequent scheduler polls.
- Adds the local check timestamp and per-slot delivery counts to the scheduler endpoint response/log.
- Keeps the existing `/smart-to-do/scheduled-check` endpoint, Bearer token authentication, central Gmail delivery and recipient `faugusti@britam.co.tz`.

## Important deployment checks
1. Keep the existing external Cron-job.org job enabled and polling `POST https://cettp-portal.onrender.com/smart-to-do/scheduled-check` every 15 minutes.
2. Keep the existing `Authorization: Bearer <SMART_TODO_CRON_TOKEN>` header and ensure the value matches the Render environment variable.
3. Keep the current Gmail SMTP environment variables unchanged.
4. After deployment, inspect the scheduler job history for HTTP 200 responses and inspect Render logs for `Smart To Do external scheduled check completed`.
5. Check CETTP Email Settings & Logs for the `management_digest_YYYY-MM-DD_0800` and `management_digest_YYYY-MM-DD_1700` event keys.

This source change cannot restart a disabled external Cron-job.org job or correct a mismatched secret in Render. Those settings must be checked in the existing scheduler and Render dashboards. No database migration is required.
