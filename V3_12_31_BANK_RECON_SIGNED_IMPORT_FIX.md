# CETTP V3.12.31 – Bank Reconciliation Signed Amount Import Fix

## Purpose
Correct amount-only bank statement imports where the source presents positive values as bank debits/withdrawals and negative values as bank credits/deposits, while GL/Cashbook signed values use positive debit (cash increase) and negative credit (cash decrease).

## Canonical cash-impact convention
- Positive: increase in cash.
- Negative: decrease in cash.
- Bank statement amount-only import: invert the source sign (positive bank debit becomes negative cash impact; negative bank credit becomes positive cash impact).
- GL/Cashbook amount-only import: preserve the source sign (positive debit remains positive; negative credit remains negative).
- Explicit Debit and Credit columns continue to be normalized using the source-specific accounting direction.

## Controls retained
Manual one-to-one and grouped allocations still require matching currencies and equal net cash impact within TZS 0.01. No absolute-value-only matching and no balancing plug are introduced. Automatic and AI matching continue to use the same canonical cash-impact helper.

## Important deployment note
Previously imported amount-only bank batches are not silently rewritten. Re-import those bank batches using V3.12.31 (remove/reverse the old batch through the existing supported workflow first) so their signs are normalized correctly. Do not delete production tables or manually alter PostgreSQL records.
