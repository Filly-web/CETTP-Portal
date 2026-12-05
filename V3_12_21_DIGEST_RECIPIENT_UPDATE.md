CETTP V3.12.21 – Daily Digest Recipient Update

- Routes all Smart To Do List emails, including the unified 8:00 AM and 5:00 PM management digests and recurring two-hour pending-task reminders, to faugusti@britam.co.tz.
- Uses the existing central Gmail sending service.
- Does not change other independent portal notification workflows or their configured recipients.
- No database migration, new environment variable, or cron-job.org change required.

Deployment: replace the existing CETTP source with this ZIP and redeploy the existing Render web service. Keep the current SMART_TODO_CRON_TOKEN and cron-job.org configuration.
