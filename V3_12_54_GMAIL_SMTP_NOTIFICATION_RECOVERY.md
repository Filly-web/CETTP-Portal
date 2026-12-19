# CETTP V3.12.54 – Gmail SMTP and scheduled notification recovery

- Retains the central Gmail SMTP sender (`smtp.gmail.com`, port 587, STARTTLS).
- Makes Tax Compliance Calendar reminder recipients configurable through `CETTP_TAX_COMPLIANCE_EMAIL`; removes the hardcoded recipient.
- Uses the Africa/Dar_es_Salaam timezone for calendar reminder dates.
- Adds `run_scheduled_notifications.py` as one daily Cron Job entry point for Calendar and Investment WHT reminders.
- WHT reminder recipients use `CETTP_INVESTMENT_WHT_EMAIL`, falling back to `CETTP_TAX_COMPLIANCE_EMAIL` even when the optional variable is blank.
- Failed reminders remain retryable; successful sends remain de-duplicated.
- No database schema changes, destructive operations, or changes to production DATABASE_URL are included.

Render Cron Job: `python run_scheduled_notifications.py`, schedule `0 3 * * *` UTC (06:00 Tanzania time). Use the same DATABASE_URL and Gmail environment variables as the existing web service, and set the same `INVESTMENT_WHT_CRON_TOKEN` on both services.
