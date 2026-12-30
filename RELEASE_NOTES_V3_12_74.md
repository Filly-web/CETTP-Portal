# CETTP V3.12.74 — Invoice-linked Credit Notes, PDF Final Output and EFD Queue Improvements

## 1. Credit notes linked to issued invoices
- Added a searchable invoice selector to the Tax Compliance Credit Note tool.
- The selector lists all completed EFD requests that have a processed/issued invoice document, including digital and manual EFD requests.
- Selecting an invoice automatically populates the customer identity, TIN, VRN, reference, debit-note/invoice reference, description and available amount details.
- The server re-reads and validates the selected completed invoice; browser-submitted customer/invoice identity is not trusted as the source of record.
- Linked credit notes retain the source EFD request ID and original invoice reference in the credit-note register and audit entry. The register links back to the original EFD request.
- Credit values may be partial, but may not exceed the remaining uncredited net or VAT balance on the original invoice where source values are available. Earlier linked credit notes, including soft-deleted notes, remain counted to prevent cumulative over-crediting.
- Permanent deletion of an EFD invoice is blocked while any credit note references it, preserving the source invoice and financial audit trail.
- Manual/standalone credit-note creation remains available and does not require an invoice link.

## 2. Final credit note PDF
- Credit notes are now retained and downloaded as PDF, not Word.
- The system first converts the completed retained Word master using LibreOffice when available.
- Where LibreOffice is not installed in the hosting environment, a native ReportLab PDF renderer creates a searchable A4 final document from the validated credit-note data.
- The PDF includes the credit note number/date, source invoice reference (or standalone label), customer details, description, reason, net/VAT/total credit, preparer and signature area.

## 3. Tax Compliance EFD queue
- Added a “Pending Requests Only” action to the EFD workplace.
- The pending queue contains submitted requests requiring or undergoing Tax Compliance action: Pending, Resubmitted, Under Review, Processing and Correction Requested.
- Added a “Show All Requests” action to return to the full workplace listing.
- Pending queue is ordered oldest first to make aged requests easier to process.

## 4. CETTP dashboard
- Added EFD request status summary counts for Pending/Resubmitted, Under Review, Processing, Completed, Correction Requested and Rejected.
- Added a direct link from the EFD summary to the pending EFD queue.
- Existing cancellation/endorsement dashboard summaries and charts remain intact.

## 5. Data safety and deployment
- Added only two nullable columns to `tax_credit_notes`: `source_efd_request_id` and `source_invoice_reference`.
- Existing credit notes remain standalone/manual because both new fields are NULL.
- Startup schema repair adds missing columns idempotently; the SQL migration is also supplied for controlled deployment.
- No table drops, renames, truncations, database resets or changes to existing EFD invoice records.
- Existing EFD processing, immediate notification delivery, role checks and audit trails are preserved.

## Validation
- Python syntax compilation and ZIP integrity checks are included in release validation.
- Live Render/PostgreSQL and real-user workflow tests must still be completed after deployment.
