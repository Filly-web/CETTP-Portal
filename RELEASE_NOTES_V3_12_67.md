# CETTP V3.12.67 — EFD Excel Reports

- Added an Excel report download to My Invoices for Initiators. The server filters rows to the authenticated Initiator email only.
- Added an Excel report download to the EFD Tax Compliance Workplace. Tax Compliance/Admin receives all requests with status `Completed` (processed invoices) across the portal.
- Workbook includes request reference, customer, invoice description, status, VAT-exclusive amount, VAT amount, gross amount, VAT rate, initiator details, dates, EFD verification details, TRA verification URL, and source/processed filenames.
- VAT amounts are sourced from saved digital invoice data; manual requests without a recorded VAT breakdown remain blank rather than being estimated.
- Role checks and row scoping are enforced on the export endpoint, not merely by hiding UI controls.
- No database schema changes, migrations, or data modifications. Existing login, workflow, invoice processing, and attachments remain intact.
