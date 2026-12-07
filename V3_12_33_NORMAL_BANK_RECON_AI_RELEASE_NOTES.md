# CETTP V3.12.33 – Normal Bank Reconciliation with AI Integration

## Bank reconciliation workflow
- Manual one-to-one matching no longer rejects a user-selected link because of amount, sign or currency differences.
- Manual allocation supports one-to-one, one-to-many, many-to-one and many-to-many transaction linking.
- Amount differences and mixed-currency allocations are recorded in the match method and audit trail. Mixed currencies are never netted together.
- The reconciliation screen describes the difference as informational for manual override rather than preventing submission.
- Automatic and AI-suggested matching continue to require compatible signed cash impact and currency, protecting routine matching from false positives.
- Existing duplicate-use, source-side, access-control and approved/locked-period safeguards remain.
- A manually linked item with a variance is not an accounting adjustment or journal. The variance must still be investigated/posted through the normal authorised accounting process, and the final reconciliation must balance before closure.

## Signed cash convention
- Bank positive = credit/deposit; bank negative = debit/withdrawal.
- GL/Cashbook positive = debit/increase in cash; GL/Cashbook negative = credit/decrease in cash.
- Equal same-direction cash movements are preferred for automatic matches. Manual override records the user's chosen relationship and discloses differences.

## AI
- Existing CETTP internal intelligent matching remains the primary matching engine.
- External AI remains optional and is used only for complex/ambiguous cases.
- AI does not post journals or silently override manual allocations.

## Deployment
- ZIP replacement deployment; retain the existing PostgreSQL database and Render environment variables.
- No destructive database migration is required for these changes.
- Test a copy of a reconciliation period before production sign-off.
