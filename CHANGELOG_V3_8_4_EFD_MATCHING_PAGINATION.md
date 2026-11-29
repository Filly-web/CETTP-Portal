# CETTP V3.8.4 – EFD Matching and Pagination

## Changes
- Added reusable `normalise_efd_code()`; the matching key is the upper-case code before the first underscore. Original imported verification values are unchanged.
- AIMS/TRA reconciliation and Excel export now count only unique one-to-one verification-code matches as matched.
- Duplicate normalised codes are excluded from clean matched and missing classifications and shown separately for investigation.
- Added independent page state and SQLAlchemy database pagination for matched, missing-in-TRA, missing-in-AIMS, duplicate AIMS, duplicate TRA, cancelled AIMS, bankassurance missing-code, and no-code detail categories.
- Added 10/25/50 page-size selection and period-preserving search controls.

## Production safety
- No existing table, column, production credential, environment variable, or database record is dropped or rewritten.
- No database migration is required; original source values remain in `efd_recon_rows.verification_code`.

## Validation
- Python compilation and Jinja template parsing are run as part of packaging.
- Full Flask runtime/database integration tests require the project's installed dependencies and a configured test database; these were not available in the packaging environment.
