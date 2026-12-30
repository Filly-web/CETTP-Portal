# CETTP V3.12.79 – Credit note runtime dependencies

## Fixes
- Adds `antiword` to the Docker image and Render `apt.txt` for extraction of legacy `.doc` source invoices.
- Adds Docker image build-time checks that `libreoffice`, `soffice`, and `antiword` are installed. The image build now fails early if these required executables are absent.
- Retains the V3.12.78 module-level `subprocess` and `tempfile` imports.
- Preserves the original Britam credit note DOCX template and the existing PDF conversion workflow. No redesigned credit note is generated.

## Deployment
- Deploy this package to the existing CETTP Render Web Service using the Docker runtime so Render builds the included Dockerfile.
- Keep the existing service, repository, branch, environment variables, persistent disk (if any), and production `DATABASE_URL` unchanged.
- Do not create a new database or run destructive migrations. This release contains no database migration.
- Confirm the Docker build log shows the three executable checks succeeding before testing credit-note generation.
