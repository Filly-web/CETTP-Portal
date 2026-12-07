# V3.12.30 – Bank Reconciliation AI Assistant

## Scope
- Adds an internal CETTP matching intelligence layer to the existing Bank Reconciliation workspace.
- Keeps existing signed cash-impact, amount, currency, date, reference, cheque, counterparty and narration checks as the primary decision engine.
- Adds persistent AI analysis runs and AI suggestions. Suggestions are not matches until a user accepts them.
- Accept action rechecks source type, transaction status, currency and equal signed cash impact (within TZS 0.01), then creates a normal BankReconMatch and audit record.
- Rejected and accepted suggestions retain their decision status and actor/time.
- Ambiguous candidates are not force-matched. Existing grouped/manual allocation remains the controlled path for split/combined transactions.
- Optional external AI review is available only through a separate user action and only for ambiguous, amount-compatible candidates. It sends generic transaction-type tags derived from narration plus date, amount and currency; it does not send raw narrations, bank references, cheque numbers, counterparty names, email addresses or database row identifiers. Every returned pair is independently validated by CETTP and remains pending human confirmation.
- External AI requires `OPENAI_API_KEY`; optional model override is `OPENAI_RECON_MODEL` (default `gpt-4.1-mini`). No key is required for internal matching. External review sends synthetic candidate tokens, dates, amounts, currencies and generic transaction-type tags only; it does not send raw narrations, references, cheque numbers, counterparty names or database row IDs.

## Confidence handling
- 95%+: high-confidence suggestion, still requires human acceptance.
- 80–94.9%: medium-confidence suggestion, requires human acceptance.
- Below 80% or ambiguous competing candidates: retained for manual review; no automatic match.
- External AI suggestions are conservatively labelled 75% and require human acceptance.

## Database
Two additive tables are introduced: `bank_recon_ai_analyses` and `bank_recon_ai_suggestions`. The application startup schema check creates missing tables without dropping or rewriting existing tables. The accompanying SQL migration is provided for controlled manual deployment if required.

## Deployment
Replace the application source with this ZIP using the existing Render deployment method. Preserve the current `DATABASE_URL`, `SECRET_KEY`, SMTP settings, cron token and all other environment variables. Set `OPENAI_API_KEY` only if external complex-case review is wanted. No new API key is needed for CETTP's internal AI matching.

## Controls
- No automatic confirmation or journal posting.
- No automatic reconciliation adjustment or balancing entry.
- No changes to other CETTP modules or existing data.
