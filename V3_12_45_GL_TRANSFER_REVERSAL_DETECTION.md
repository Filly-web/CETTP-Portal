# V3.12.45 – GL Transfer & Reversal Detection

Adds a review-oriented screening section inside Bank Reconciliation for related GL/Cashbook entries:
- equal absolute amount and currency checks;
- original reference embedded in related narration;
- reversal/failed-transfer/return wording;
- opposite or repeated debit/credit direction;
- date proximity scoring, including later reversals;
- review classifications and reviewer comments recorded in bank reconciliation audit log;
- bank statement verification explicitly remains pending until evidence is reviewed.

No automatic journal posting, deletion, offsetting, or final reconciliation. Existing modules/data are retained. Additive SQL migration included.

Regression case supplied by the user: GL 7377 and GL 7383, November 2026, TZS 41,000,000. This release adds the generic detector; live fixture detection requires the two records to exist in the imported period dataset.

Deployment: take a PostgreSQL backup first, deploy ZIP, run migration if deployment does not auto-create tables, then test on a non-production or copied period before use. Live production testing has not been performed.
