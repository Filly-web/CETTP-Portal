# CETTP V3.12.68 — EFD Excel Reports and Compliance List View

- Added Excel report downloads for Initiators and Tax Compliance.
- Initiator export is filtered on the server to the authenticated user's own EFD requests only.
- Tax Compliance/Admin export is limited to all processed (`Completed`) EFD invoices across the portal.
- Workbook includes request reference, customer, invoice description, status, VAT-exclusive amount, VAT amount, gross amount, VAT rate, initiator details, dates, EFD verification details, TRA verification URL, and invoice filenames.
- Digital invoice VAT figures are read from stored invoice data; no VAT figures are fabricated for legacy/manual requests where a breakdown is not recorded.
- Tax Compliance workplace now displays approximately eight request rows in its scrollable table viewport; vertical scrolling remains enabled for additional requests.
- No database schema changes, migrations, or existing data modifications.
