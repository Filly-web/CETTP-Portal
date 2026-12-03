# CETTP V3.11.7 – Gmail SMTP migration

- Replaces Yahoo SMTP defaults and UI wording with Gmail SMTP (`smtp.gmail.com`).
- Ignores legacy Yahoo SMTP host/from values and rejects a Yahoo username.
- Uses Gmail App Password authentication; strips spaces copied from Google's grouped App Password display.
- Uses `SMTP_USERNAME` as sender when `SMTP_FROM` is omitted.
- Preserves all existing notification triggers, recipients, templates and email logs.
- No database migration required.

## Render environment

Set `SMTP_HOST=smtp.gmail.com`, `SMTP_PORT=587`, `SMTP_USERNAME=<your Gmail address>`, `SMTP_PASSWORD=<Google App Password>`, and `SMTP_FROM=<same Gmail address>`. Keep existing recipient and base URL variables. Remove Yahoo credentials and replace them with the Gmail credentials.

Enable 2-Step Verification on the Gmail account and generate an App Password. Never use the normal Gmail password or commit credentials to source control.
