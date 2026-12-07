# Deploying CETTP V3.12.30 – AI Reconciliation Assistant

1. Download and extract the ZIP.
2. Replace the deployed CETTP application source using the same ZIP deployment procedure currently used for Render.
3. Keep the existing Render service, PostgreSQL database and every existing environment variable unchanged. In particular, retain `DATABASE_URL`, `SECRET_KEY`, Gmail SMTP settings, `SMART_TODO_CRON_TOKEN` and existing scheduler configuration.
4. Deploy and review Render logs. The application creates only missing AI assistant tables; it does not drop or recreate existing business tables.
5. Open Bank Reconciliation, select a period and run **CETTP AI Analysis** after importing the bank and GL/Cashbook data. Review each suggestion and select Accept or Reject.
6. External AI is optional. To enable it, add `OPENAI_API_KEY` as a Render environment variable. Optionally set `OPENAI_RECON_MODEL`. Restart/redeploy the service after changing environment variables. Without the key, all internal matching functions remain available.

## Important
- No match is automatically confirmed by AI.
- External AI is only invoked when a user deliberately selects **External AI – Complex Cases**. Only generic transaction-description tags, synthetic row tokens, dates, amounts and currencies are sent; raw narrations and identifiers are not included.
- External AI suggestions are still proposals and must be accepted by an authorised user.
- First deploy to a staging service or test period and verify the reconciliation balances before production processing.
