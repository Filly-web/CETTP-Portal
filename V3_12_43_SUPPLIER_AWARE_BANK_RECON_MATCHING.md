# V3.12.43 – Supplier-aware Bank Reconciliation Matching

## Root cause identified from the supplied November 2026 files

The specialised Oracle **BR Detailed Account Analysis** reader inverted the sign of the `Accounted Amount` field (`Amount = -accounted`). For this bank GL account report, positive Accounted Amount is a debit/increase in bank cash and negative is a credit/decrease. A bank withdrawal was therefore stored as negative while its corresponding GL credit was incorrectly flipped to positive, making a clear exact-amount match impossible under the cash-impact gate.

The bank statement also embeds payee names in the narration before pipe separators, while the GL provides the supplier in `Supplier/Customer Name`. The importer did not extract the bank payee into the counterparty field, so supplier-name evidence was not compared.

## Changes

- Preserve the signed `Accounted Amount` in the specialised BR GL import.
- Retain `Supplier/Customer Name` as the GL counterparty.
- Extract bank payee prefixes from narrations such as `3315253 EAGLE SURVEYORS LOSS ASSESSORS|DCB BANK|RTGS|...`.
- Normalise legal suffixes, punctuation, `AND`, and common singular/plural variations when comparing payees with GL supplier names.
- Add supplier/payee similarity to candidate evidence and ranking. Exact references remain the strongest ranking evidence; supplier similarity helps resolve repeated amounts, followed by candidate score and date proximity.
- Keep amount, currency, cash direction and date-window safeguards. Ambiguous equally ranked candidates remain in Pending Review.
- No database migration; existing transactions are not rewritten. Users must re-import the affected bank and GL batches in a test period/new reconciliation period to apply the corrected import sign and payee extraction.

## Validation

- Python syntax compilation passed.
- Jinja template parsing passed.
- Added regression tests for the BR GL sign, supplier name normalisation and bank narration payee extraction.
- Compared the two supplied November 2026 files: examples including MA SOLUTIONS / MA SOLUTION, EAGLE SURVEYORS, FLYING EAGLE AUTO GARAGE and FORTES AFRICA have exact signed amounts and close dates once the GL sign is preserved.
- Full Flask test suite and live Render/PostgreSQL execution were not run in this environment because Flask dependencies and production access were unavailable.
