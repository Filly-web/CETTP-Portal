# CETTP V3.12.32 – Bank Sign Convention Correction

## Correct source conventions
- Bank statement: positive = credit/deposit; negative = debit/withdrawal.
- GL/Cashbook: positive = debit/increase in cash; negative = credit/decrease in cash.
- Both source formats already express the same cash-impact sign, so amount-only values are preserved, not inverted.

## Changes
- Corrected amount-only bank import normalization to preserve the supplied sign.
- Corrected generated Debit/Credit fields for amount-only bank rows.
- Updated the manual allocation rejection guidance to state the actual bank convention.
- Automatic matching, AI suggestions, manual matching and grouped allocations continue to use the shared signed-cash-impact helper.
- Explicit bank Debit/Credit columns continue to calculate Credit minus Debit.

## Existing data
V3.12.31 amount-only bank batches may have been imported with the opposite sign. This release does not silently rewrite existing production transactions. Reverse/remove the affected old bank batch through the supported CETTP workflow and re-import it under V3.12.32. Do not change GL data or manually edit production database rows. Batches imported with separate Debit and Credit columns are not affected by this amount-only sign inversion.

## Validation
Dependency-free regression checks cover bank credit vs GL debit, bank debit vs GL credit, and rejection of opposite-direction entries.
