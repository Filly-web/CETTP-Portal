# CETTP V3.12.34 – Intelligent Bank Matching and AI Review Improvement

## Matching engine changes
- Increased the weighting of exact cash-impact amount, currency and correct bank/GL cash direction.
- Date proximity now provides stronger supporting evidence. A two-day posting/value-date difference remains a strong candidate when the period tolerance is three days.
- Different narrations and references no longer suppress an otherwise valid exact-accounting candidate.
- A unique candidate scoring at least 70% can be automatically matched. Competing candidates remain pending review.
- The matching safeguards remain in place: bank and GL cash direction must correspond, amount must agree within TZS 0.01, currencies must agree, and a candidate must fall within the allowed date/reference window.

## CETTP internal AI
- AI analysis now considers unique exact-accounting candidates from 65% confidence, including cases where descriptions and references differ.
- The previous 80% suggestion threshold and 79% cap for weak textual identifiers have been removed.
- AI suggestions remain subject to human acceptance; AI does not post journals or silently confirm matches.

## Optional external AI
- External AI can review both ambiguous candidates and unique lower-confidence candidates.
- It receives anonymised narration keywords, dates, amounts and currencies. Numeric references and counterparty fields are not sent.
- External AI remains optional and requires the existing OPENAI_API_KEY configuration.

## Example verified against the supplied transaction
- Bank debit: TZS 38,626,125 on 28-Nov-2026.
- GL credit: TZS 38,626,125 on 30-Nov-2026.
- Canonical cash impact on both sides: -TZS 38,626,125.
- With a three-day date tolerance, the revised scorer returns approximately 81% confidence, making a unique candidate eligible for automatic matching.

## Deployment and safeguards
- No database migration is required.
- Preserve the existing PostgreSQL database, Render environment variables, users, access controls and other CETTP modules.
- Test using a copy of the reconciliation period first. Previously imported unmatched transactions can be reprocessed by running matching again; do not delete or re-import the database.
- Automatic matching is only for unique candidates. Ambiguous candidates remain for review.
