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

## V3.12.63 DOCX processing fix
- Deploy this release to the existing CETTP Render service and keep the existing production `DATABASE_URL`, `SECRET_KEY`, Gmail configuration, and other environment variables unchanged.
- No database migration is included or required.
- After deployment, open the previously submitted pending manual EFD request and process it without asking the Initiator to upload the invoice again.
- Confirm the processed download contains the original invoice content plus the TRA verification details and QR image. Confirm the Initiator receives the exact saved processed DOCX attachment.
- If processing still fails, check the Render application log for the detailed DOCX package/parser diagnostic. Do not delete or replace the original request; retain it for investigation.


## V3.12.78 credit note conversion and source amount extraction fix

This release fixes two independent Python import errors and makes the LibreOffice runtime dependency explicit.

- `subprocess` and `tempfile` are imported at application module scope. This fixes source invoice amount extraction failures that reported `name 'subprocess' is not defined` or `name 'tempfile' is not defined`.
- The original Britam DOCX template, including its existing layout, signature and stamp, remains the source document. The application still converts that populated original template to PDF; it does not generate a redesigned credit note fallback.
- A `Dockerfile` is included to provide a reproducible Render runtime with LibreOffice Writer installed.

### Recommended Render deployment for reliable LibreOffice availability

1. Back up the production database and deploy this ZIP's contents to the existing CETTP repository/service. Do not create a new database or change `DATABASE_URL`.
2. In Render, open the existing CETTP Web Service **Settings → Build & Deploy → Runtime** and change the runtime to **Docker** so Render builds from the included `Dockerfile`. Keep the same service, repository, branch, environment variables, and database attachment.
3. Deploy. The Docker image installs `libreoffice-writer` and the Python requirements. The start command is provided by the Dockerfile; do not override it with a different command.
4. Check deployment logs for successful image build and service startup. In the running service, verify `libreoffice` is available before testing credit note generation.
5. Test one credit note using a non-critical case first. Confirm the generated PDF retains the approved Britam template, signature and stamp. Also check Render logs to confirm source invoice amount extraction no longer reports missing `subprocess` or `tempfile`.

The existing `apt.txt` is retained for native-runtime deployments, but because LibreOffice was not available in the reported production runtime, the included Dockerfile is the deterministic option. Switching the existing service runtime preserves the service identity and configured environment, but requires a new Docker-based deployment. No database migration is included.


## V3.12.79 credit note runtime dependency completion

The production logs showed that the Python import errors were followed by a missing `antiword` executable for legacy `.doc` source invoices, while LibreOffice remained unavailable in the running web service. V3.12.79 adds `antiword` and makes the Docker image verify all required executables during image build.

**Important:** deploy the existing Render Web Service with its Runtime set to **Docker**. Merely uploading a Dockerfile while leaving the service on the Native Python runtime does not install packages from that Dockerfile. Keep the existing database attachment and all environment variables unchanged. The Docker build must pass checks for `libreoffice`, `soffice`, and `antiword`. If the service remains on Native Python, LibreOffice may still be unavailable even though `apt.txt` is present.

No database migration is included. The original Britam credit note template remains unchanged.


## V3.12.80 — Word-only credit note output

Credit notes are now generated and retained as the original Britam Word `.docx` document. The credit-note workflow no longer invokes LibreOffice or converts the document to PDF. Deploy this update to the existing CETTP service and keep its existing database attachment and environment variables. No database migration is required. New credit notes download as Word documents; historical PDF records remain available in their original format. Legacy `.doc` amount extraction is optional when antiword is unavailable, and the user can enter/verify amounts manually.
