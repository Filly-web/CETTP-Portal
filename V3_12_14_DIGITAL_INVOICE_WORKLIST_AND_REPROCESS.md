# CETTP V3.12.14 – Digital Invoice Worklist and EFD Reprocessing

## Changes
- Added customer-name search, submitted-date range filtering, and newest/oldest date sorting to both the initiator's My EFD Invoice Requests list and the Tax Compliance EFD Requests workplace.
- Converted both invoice lists to fixed-height, vertically scrollable tables sized to display approximately five rows at a time, with sticky table headings and visible filtered-record counts.
- Added an initiator-only correction request action for completed invoices. The original initiator must provide a correction reason; the same request is moved to `Correction Requested` and returned to the Tax Compliance worklist.
- Recorded the correction request in the existing EFD request audit table and sent a notification through the existing central email configuration.
- Tax Compliance can reopen the existing request, reprocess it, and replace the final processed invoice while retaining the same request reference and original invoice data.

## Database and deployment
- No database schema changes or migration are required.
- Existing login, request ownership checks, invoice documents, and central email configuration are retained.
- Deploy the ZIP over the existing application and retain the current Render environment variables and database.

## Validation
- `app.py` and `efd_portal.py` passed Python bytecode compilation.
- ZIP integrity and template/source checks passed.
- Live Render/database workflow testing was not available in this environment; verify by submitting a test invoice, completing it, requesting correction as the same initiator, and reprocessing it from Tax Compliance.
