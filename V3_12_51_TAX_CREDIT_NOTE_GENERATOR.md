# V3.12.51 – Tax Compliance Credit Note Generator

- Adds a Tax Compliance Credit Notes workspace and retained master DOCX template.
- Captures the yellow-highlighted customer, policy, cancellation, amount, preparer and date fields.
- Generates the completed Word credit note using the supplied template layout, branding, bank details and tables.
- Stores each generated DOCX and structured record in additive PostgreSQL tables.
- Adds a searchable Credit Note Register and per-record cancelled EFD verification code capture/update.
- Records generation and EFD verification-code changes in a dedicated audit table.
- Credit amounts are entered as positive magnitudes and printed/stored as negative credit values; gross is calculated as net plus VAT.
- No existing tables or data are dropped, reset or modified.

Deployment: normal ZIP deployment. Startup `db.create_all()` creates only the two new tables if missing. No manual database reset is required. Back up the Render database before deployment.
