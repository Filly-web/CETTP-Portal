# CETTP V3.12.64 — Manual EFD DOCX Import Fix

## Fix
- Added the missing standard-library `zipfile` import used by stored DOCX validation.
- Added an explicit `python-docx` `Document` import used by the DOCX processing helper.
- Retained the V3.12.63 stored-file normalization, DOCX package integrity checks, TRA QR generation, and processed-invoice delivery workflow.

## Compatibility and data safety
- No database schema changes or migrations.
- No database reset or deletion of existing records.
- Existing submitted invoice attachment bytes are not modified by this patch.

## Validation
- Python syntax compilation and ZIP integrity checks are performed on this release package.
- Production PostgreSQL, live TRA verification, and SMTP delivery still require deployment-environment testing.
