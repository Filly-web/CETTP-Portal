# V3.11.0 Testing Report

## Completed in this build environment
- Python syntax compilation of `app.py`.
- ZIP integrity verification.
- Source review: no database schema changes or destructive database operations introduced.

## Not completed
- Flask test suite and route/client tests: Flask dependencies are not installed in this build environment.
- PostgreSQL integration or Render deployment smoke test.
- Live sample import tests using the user's actual bank and GL exports.
- OCR/PDF tests (not supported by this release).

## Required before production rollout
- Install `requirements.txt` in a test environment and run `pytest`.
- Test each bank's original XLSX/CSV export and the ERP GL export.
- Confirm the correct worksheet and header row are selected where the file has report titles or introductory rows.
- Confirm amount sign conventions and Dr/Cr indicators against the source statements.
- Verify existing CETTP VAT, WHT, EFD, tax calendar, login and notification workflows remain operational.
