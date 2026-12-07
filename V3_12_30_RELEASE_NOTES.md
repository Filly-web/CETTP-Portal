# CETTP V3.12.30 – Bank Reconciliation AI Assistant

## Added
- Internal CETTP reconciliation intelligence for unmatched bank and GL/Cashbook transactions, using signed cash-impact direction, exact amount and currency gates, date proximity, reference/cheque agreement, counterparty similarity and narration similarity.
- Persistent analysis-run and suggestion records, including confidence, rationale, source, status, decision maker and decision timestamp.
- Review panel on the existing Bank Reconciliation period page with Accept and Reject actions.
- Optional external AI review for ambiguous candidates only. External requests use synthetic row tokens and generic narration tags with date, amount and currency; raw narrations, references, cheque numbers, counterparty names and database row IDs are not sent.
- Revalidation at acceptance, including unmatched status, source types, currency, signed cash impact and existing match-item linkage.

## Controls
- Internal CETTP matching is the primary engine and does not require an API key.
- External AI is a separate, optional action and requires `OPENAI_API_KEY`; `OPENAI_RECON_MODEL` can override the default model.
- No AI suggestion is automatically confirmed. Every accepted suggestion requires a human action and is recorded in the existing reconciliation audit trail.
- Grouped transactions and unresolved ambiguous cases remain in the existing manual allocation/review workflow.
- No journal is posted, no balancing entry is created, and no other CETTP module is intentionally changed.

## Database and deployment
- Adds only `bank_recon_ai_analyses` and `bank_recon_ai_suggestions` tables through SQLAlchemy's create-missing-tables behavior; an additive SQL migration is included in `migrations/`.
- Existing production records and environment settings are to be retained. Do not replace `DATABASE_URL`, `SECRET_KEY`, SMTP/Gmail settings, cron token or any existing Render environment variables.
- Full Flask integration tests could not be executed in the build environment because Flask dependencies were not installed and package download access was unavailable. Python syntax compilation succeeded; run the full test suite and verify a staging deployment before production use.
