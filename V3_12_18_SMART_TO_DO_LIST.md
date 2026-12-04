# CETTP V3.12.18 – Smart to Do List

- Adds Smart to Do List for Tax Compliance users and Administrators only. Initiators and other roles are denied access at both navigation and route level.
- Users can add daily tasks, set priority and optional due time, mark tasks complete, and carry forward pending items.
- Pending tasks receive recurring email reminders every two hours, beginning two hours after task creation. The reminder timestamp is advanced only after successful Gmail delivery; completed tasks are excluded.
- Sends a daily 8:00 AM EAT prompt to update the day's plan and a 5:00 PM EAT personal progress summary.
- Administrators can configure the seven daily nicknames. Defaults include Monday – Mapambano and Tuesday – Canuth.
- Uses the existing central Gmail SMTP settings and creates only new additive database tables. No existing tables or records are dropped or rewritten.

## Render Cron Job
Create a separate Render Cron Job using the same repository, branch, build command, environment variables and DATABASE_URL as the CETTP web service.

Command: `python smart_todo_reminders.py`

Schedule (UTC): `*/15 * * * *`

The worker checks every 15 minutes so the first reminder is sent shortly after a task reaches two hours, then no more frequently than every two hours. Morning and evening messages are sent only on the 08:00 and 17:00 EAT runs.

Required existing environment: `DATABASE_URL`, `SECRET_KEY`, `SMTP_USERNAME`, `SMTP_PASSWORD`, and optionally `SMTP_FROM` / `SMTP_PORT`. No separate Smart To Do email settings are required.

## Notes
- Database tables are created by the application's existing safe `db.create_all()` startup process; this is additive only.
- Live Render database and Gmail delivery tests have not been performed in this build environment. Configure and test the Cron Job after deployment.
