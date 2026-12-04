# CETTP V3.12.17 – Tax Calendar Activity Length Fix

## Issue
Creating a Tax Calendar deadline with a descriptive activity longer than 20 characters failed on PostgreSQL with `value too long for type character varying(20)`. For example, `Response to audit findings` is 27 characters.

## Fix
- Increased the SQLAlchemy `TaxDeadline.activity` model length from 20 to 100 characters.
- Added an additive PostgreSQL startup migration that widens the existing `tax_deadline.activity` column to `VARCHAR(100)` when it is currently shorter.
- Existing deadline rows and other database columns are preserved.
- No manual SQL or database reset is required; deploy and allow the application startup migration to run.

## Validation
Python compilation and ZIP integrity checks performed. Live Render/PostgreSQL deployment testing remains outstanding.
