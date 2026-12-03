# CETTP V3.11.3 – Bank Reconciliation Match Method Length Fix

## Issue fixed
Intelligent matching could fail with PostgreSQL `StringDataRightTruncation` because `bank_recon_matches.method` was limited to 80 characters while the scoring explanation was longer.

## Changes
- Increased the SQLAlchemy model length for `BankReconMatch.method` from 80 to 255 characters.
- Added an idempotent PostgreSQL startup schema adjustment that widens the existing column only when its current length is below 255.
- Added the equivalent SQL migration under `migrations/`.
- Existing rows are preserved; no reconciliation transactions, matches, imports, users, or other modules are deleted.

## Deployment
Deploy the ZIP normally. On application startup, the additive schema adjustment widens the column on PostgreSQL. No manual data reset is required.
