# CETTP V3.0.0 – Existing Render service deployment

This package is arranged with the application files at the ZIP root. In particular, `requirements.txt` contains **only pip package requirements**. Do not copy the text of this README or any changelog into `requirements.txt`.

## Deploy to the existing Render service

1. Back up the current production database before deploying.
2. Extract this ZIP. The files `app.py`, `requirements.txt`, `Procfile`, `runtime.txt`, `templates/` and `static/` should be directly inside the repository root (not inside another nested `CETTP_Integrated/` directory).
3. Replace the existing application source with the extracted package using your established ZIP deployment workflow. Do not create a new Render service or a new database.
4. Keep the current database attachment and all existing environment variables unchanged. In particular, do not change `DATABASE_URL`, `SECRET_KEY`, Gmail settings, or scheduler tokens.
5. Keep the existing application root and configured build/start commands. If the service requires a build command, use:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
6. Deploy the existing service through its current deployment process. Check `/health` and review Render Logs after deployment.
7. Sign in as an Initiator and run the release acceptance checks, including one EFD invoice request and one cancellation/endorsement case. Confirm each appears only under the submitting initiator.

## What this release addresses

- Initiator email is used as the Initiator username; no OTP or password is requested for Initiator entry.
- Initiator name is taken from the login email and is not required as an editable form field.
- Form validation errors are displayed and written to the application log rather than silently redisplaying the form.
- Case, attachment, audit entry and Tax Compliance in-app notification are committed in one database transaction. On a database error, the transaction is rolled back and the exception is logged.
- Tax Compliance login controls are unchanged.
- Existing `DATABASE_URL` configuration is unchanged. No database or Render service is defined in this package.

## Requirements file

`requirements.txt` is a plain UTF-8 list of Python dependencies, one per line. Keep explanatory notes, README text and changelogs out of this file.

## Important

The Initiator email-only login does not verify ownership of the email address. Use it only within a controlled pilot environment. A successful code build does not by itself prove that the production database is reachable; verify one test submission in the deployed service.

## V2.9.2 Premium Register batch deletion
- This release deletes only the selected upload history row and its tracker rows.
- Linked CETTP cases are retained to protect case workflow and audit history, including cases shared by more than one register batch.
- A failed operation is rolled back. Check Render Logs for `Premium Register batch deletion failed` and use the timestamp reference displayed in the portal.
- After deployment, confirm `/health` reports `3.0.0-vat-control`, then test deletion using a non-critical test upload before deleting a live batch.


## V2.9.3 foreign-key batch deletion fix
- Deletes only the selected batch tracker rows before deleting its upload-history row.
- Does not delete linked Case records.
- Includes an explicit flush after child-row deletion and rolls back on failure.


## V3.0.0 VAT Control Account
See `README_V3_0_0_VAT_CONTROL_ACCOUNT.md` for the VAT Control Account workflow and `CHANGELOG_V3_0_0_VAT_CONTROL_ACCOUNT.md` for its implementation details. The module adds new tables only; it does not change the existing database URL or Render service configuration.


## V3.12.60 – Credit Note EFD integration and schema repair

Before deploying this release, take a PostgreSQL backup and run the additive migration against the exact database used by the CETTP Render web service:

`migrations/V3_12_60_credit_note_schema_repair_and_efd_link.sql`

The migration is idempotent and only creates missing Credit Note tables or adds missing columns/indexes; it does not drop, truncate, or rewrite existing Credit Note records. After it completes successfully, deploy the ZIP and verify `/tax-credit-notes`. If the register still fails, inspect the Render application log for the underlying PostgreSQL SQLSTATE and do not reset the database.

The optional EFD-origin workflow is available only for completed requests with a processed invoice file and TRA verification code. It imports available structured details from digital EFD requests and the request metadata held for manual EFD requests. Missing particulars must be completed by the user. Credit-note net/VAT amounts remain editable to support partial credits.

## V3.12.61 Credit Note migration (required before deployment)

1. Take and verify a backup of the existing CETTP PostgreSQL database.
2. Open a SQL client connected to the same PostgreSQL database currently used by the CETTP Render web service.
3. Execute the complete file `migrations/V3_12_61_credit_note_generation_reliability.sql`. Do not run it against a newly-created or unrelated database.
4. Confirm that `tax_credit_notes` and `tax_credit_note_audit` exist and that the Credit Note columns are present before deploying the new application code.
5. Deploy this package to the existing Render web service without changing `DATABASE_URL` or resetting the database.
6. Test the Credit Note Register, standalone generation, and optional generation from a completed EFD. Confirm the generated DOCX downloads and the record appears in the register.

The migration is additive and repeatable. It does not drop, truncate or intentionally overwrite existing credit note data. If it stops with an error, do not continue deployment; retain the complete SQL error and investigate it first.

## V3.12.62 Credit Note Register repair
Back up the existing production PostgreSQL database first. Execute `migrations/V3_12_62_credit_note_register_query_repair.sql` against the same database referenced by the CETTP Render service, then deploy this package and restart the service. The migration is additive and data-preserving. It does not drop, truncate, delete, or renumber credit note records. If historical duplicate credit note numbers exist, it preserves them and emits a PostgreSQL NOTICE instead of failing while creating the optional unique index.

V3.12.63 CREDIT NOTE RESET WARNING
This release includes a destructive reset of ONLY public.tax_credit_notes and
public.tax_credit_note_audit. It permanently removes credit note records and audit
history. Back up and verify the full production database before running the SQL.
Do not run this migration if the credit note history must be retained.


## V3.12.64 — Credit Note definitive reset and verification

This release removes the unnecessary full ORM duplicate lookup before insert. The unique database constraint remains the duplicate safeguard. **The database reset is still a separate, mandatory SQL action.** Back up and verify the full production database, then run `migrations/V3_12_64_credit_note_clean_reset.sql` against the exact PostgreSQL database used by the existing CETTP Render service. Run `migrations/V3_12_64_credit_note_verify.sql` on that same connection. The expected row counts are zero and all model columns must be listed. Only then deploy V3.12.64 and test that the next-number endpoint returns `BITL/CRD/12/2026/1`. The SQL deletes only the credit note register and its audit history; all other CETTP data is preserved.


## V3.12.65 — Credit Note number lookup bypass

V3.12.65 changes the credit-note allocator to a literal single-column SQL query against `public.tax_credit_notes.credit_note_no`; it does not load a mapped ORM record to allocate a number. The create route retains the database UNIQUE constraint as the final duplicate safeguard and the PostgreSQL transaction advisory lock for sequential allocation. This release does not run a database reset and does not delete data. Do not rerun the V3.12.64 destructive reset migration if it has already been applied and new records have since been created. After deployment, verify the running version is 3.12.65 and test the next-number endpoint. If Render still logs a full-row `SELECT tax_credit_notes.id, ... WHERE credit_note_no = ...`, confirm the correct service, branch, commit, start command and deployed instance: that SQL shape is not present in the V3.12.65 credit-note allocator/generation code.
