# V3.8.4 – Hotmail/Outlook notification configuration

- Replaced the previous email-provider SMTP host default with `smtp-mail.outlook.com`.
- Updated the Email Settings & Logs page to identify Microsoft Hotmail/Outlook SMTP.
- Sender defaults to `SMTP_USERNAME` if `SMTP_FROM` is not separately configured.
- Kept SMTP credentials outside source code; configure them in Render environment variables.
- Central delivery continues to serve all existing CETTP email notification workflows.
- No database schema, migration, or business workflow changes are included.

## Render environment variables

- `SMTP_HOST=smtp-mail.outlook.com`
- `SMTP_PORT=587`
- `SMTP_STARTTLS=true`
- `SMTP_USERNAME=<your full Hotmail/Outlook address>`
- `SMTP_PASSWORD=<your Microsoft password or App Password, if required>`
- `SMTP_FROM=<your full Hotmail/Outlook address>`
- `CETTP_TAX_COMPLIANCE_EMAIL=<notification recipient(s)>`

The actual sender address and password were not supplied with the ZIP request, so placeholders are not embedded as credentials. Set the actual account values securely in Render.
