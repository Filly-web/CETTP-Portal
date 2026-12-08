# V3.12.36 – Unified Initiator Workspace

## Changes
- Consolidates owned EFD invoice requests and cancellation/endorsement cases in the Initiator Workspace statistics and recent-request table.
- Adds a unified `/initiator/requests` page with cross-category filters for all requests, drafts, awaiting review, returned to me, completed, overdue, EFD invoices and cases.
- Preserves the existing six dashboard card design and quick-action layout; each status card opens the consolidated list with its filter applied.
- Adds submission date, current status, last-updated time, policy number where held in the existing digital invoice data, request type and details link to the recent-request table.
- Refreshes the Initiator dashboard every 60 seconds; manual refresh also retrieves current database totals.
- Adds explicit EFD workflow transitions for Tax Compliance: Pending/Resubmitted → Under Review → Processing → Completed. Completion remains tied to the existing final processed invoice data, not review commencement.
- Marks amended and resubmitted EFD requests as `Resubmitted`; retains the original request record and reference.
- Retains existing final processed invoice download and ownership checks on the request detail and download routes.

## Data and deployment
- Reuses existing `Case`, `EFDInvoiceRequest`, `DigitalTaxInvoice` and `EFDRequestAudit` records. No new tables or database migration are required.
- No database URL, environment variable, SMTP/Gmail configuration, login, or unrelated module configuration is changed.
- Initiator queries are scoped to the signed-in initiator's email for both request types.
- Overdue classification uses the existing `CETTP_OVERDUE_DAYS` setting (default 5 days), excludes drafts and terminal completed/rejected/cancelled/archived statuses, and does not classify completed requests as overdue.
- EFD requests are considered completed only when status is Completed and the final processed invoice binary exists.

## Validation performed
- Python syntax compilation: passed for `app.py` and `efd_portal.py`.
- Jinja parsing: passed for all HTML templates.
- ZIP integrity and file-count validation: performed before delivery.
- Full Flask/pytest integration and live Render/PostgreSQL/Gmail testing were not run in this environment because Flask dependencies and production credentials/services are unavailable. Complete the deployment acceptance checks in the existing Render environment before relying on live behavior.
