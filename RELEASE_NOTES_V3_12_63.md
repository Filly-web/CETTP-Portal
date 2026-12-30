# CETTP V3.12.63 – Stored DOCX Compatibility and Validation Fix

## Root-cause hardening
- Replaced the generic `python-docx` open failure with a dedicated stored-document loader.
- Normalises binary values returned as `bytes`, `bytearray`, `memoryview`, and seekable file-like streams before opening the document. This protects the manual EFD workflow against binary representation differences between database drivers and legacy stored rows.
- Handles legacy base64-encoded values only when decoding produces a valid ZIP package; normal binary DOCX values are left unchanged.
- Validates the DOCX ZIP container, CRC integrity, `[Content_Types].xml`, and `word/document.xml` before passing the stream to `python-docx`.
- Reports actionable validation/parsing details instead of masking every failure as “The original invoice is not a readable DOCX document.”

## Upload and previously submitted invoices
- Newly submitted `.docx` files are validated before saving, preventing malformed files from entering the queue as valid Word invoices.
- Existing pending/unprocessed requests are not rewritten, deleted, migrated, or required to be re-uploaded. The same normalising loader is used when Tax Compliance processes the original stored bytes.
- `.doc` remains accepted for legacy intake under the existing policy, but automatic QR embedding remains DOCX-only; the original upload is preserved when a format cannot be processed.

## Preservation and deployment safety
- Keeps the existing TRA verification URL format and QR embedding workflow.
- Preserves the original invoice content and original database attachment; the processed DOCX remains saved separately in the existing processed-file fields.
- No database migration, table alteration, reset, or environment-variable change is required.
- Existing PostgreSQL database, Gmail delivery framework, routes, roles, audit trail, and unrelated modules are unchanged.

## Validation performed
- `app.py` Python compilation passed.
- End-to-end helper test passed for `bytes`, `memoryview`, and `bytearray` input: original invoice paragraph retained, TRA verification details appended, QR image embedded, and exact URL generated (`https://verify.tra.go.tz/42OVGU122_122303`).
- Corrupt/non-DOCX payload test passed with a specific package validation diagnostic.
- Full live Flask/PostgreSQL/SMTP integration and the user's particular production invoice could not be exercised in this build environment. Confirm the deployed request using a copy of the affected invoice before relying on live email delivery.
