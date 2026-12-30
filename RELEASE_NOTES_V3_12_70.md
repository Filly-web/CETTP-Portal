# CETTP V3.12.70 – Manual EFD Invoice Amount Extraction

## Changes
- Added conservative automatic extraction of VAT-exclusive amount, VAT amount, gross amount and VAT rate from uploaded DOCX invoices.
- Reads document paragraphs, Word tables, headers and footers; preserves the original uploaded invoice unchanged.
- Stores extraction output in a new isolated `efd_invoice_amount_extractions` table. Existing EFD requests and digital invoice data are not rewritten.
- Displays detected values and an explicit reconciliation/review status on the EFD request detail/preview screen.
- Excel reports now include extracted manual invoice figures and an extraction review-status column, while retaining digital invoice values from their existing source.
- Attempts extraction for older manual DOCX requests when opened or exported, so historic requests can benefit without resubmission.
- The existing `efd_invoice_requests.amount` field is populated with gross amount only when a gross value was identified or safely derived.

## Extraction safeguards and limitations
- Extraction relies on explicit financial labels and nearby figures; it does not treat arbitrary numbers as invoice amounts.
- VAT calculations are derived only when the source provides sufficient labelled values and/or an explicit VAT rate.
- Incomplete, ambiguous or unreconciled values are marked `Review required`; they are not presented as verified amounts.
- DOCX paragraphs, tables, headers and footers are supported. Embedded DOCX images are also passed through optional local Tesseract OCR when that executable is available. Legacy `.doc` files are read through optional `antiword` when installed. If these optional system tools are unavailable, extraction falls back to supported native DOCX text or flags the request for review.
- Tax Compliance must compare extracted values with the original invoice before relying on them for financial or tax reporting.

## Database and deployment safety
- Additive table only: `efd_invoice_amount_extractions`.
- No existing tables, columns, records, attachments, permissions, or workflows are dropped, renamed, truncated, or reset.
- The application uses SQLAlchemy `db.create_all()` with check-first behavior to create missing tables; the included SQL migration is also provided for controlled manual migration if required.
- No changes to shared/non-CETTP records.
