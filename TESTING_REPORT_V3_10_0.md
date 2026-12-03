# V3.10.0 Testing Report

## Passed
- `python -m py_compile app.py` – passed.
- ZIP integrity check – to be performed on final archive.
- Source review confirmed that the release reuses the existing V3.9.0 bank reconciliation tables and does not add destructive database operations.

## Not completed in this build environment
- Pytest collection: blocked because Flask and other application dependencies are not installed in the container (`ModuleNotFoundError: flask`).
- Flask route/client tests.
- PostgreSQL migration and live database tests.
- Render deployment smoke test.
- Full regression testing of existing VAT, WHT, EFD, tax calendar and authentication modules.

## Required before production use
- Install dependencies from `requirements.txt` in the deployment/test environment.
- Run the existing test suite and the new bank reconciliation logic tests.
- Test a small bank statement and GL sample, including bank credit/GL debit and bank debit/GL credit pairs.
- Confirm that ambiguous matches remain pending and that confirming/rejecting proposals updates transaction statuses correctly.
- Verify adjusted balances against a manually prepared reconciliation for a closed period.
