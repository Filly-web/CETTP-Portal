# CETTP V3.12.15 – Admin-only EFD reprocessing and Gmail notifications

- Initiators may request a correction on a completed EFD invoice; they cannot reprocess it.
- Only Admin may process an invoice in `Correction Requested` status. Tax Compliance users receive a read-only awaiting-admin message. The server enforces this restriction.
- Successful reprocessing emails the initiator the revised processed Word invoice as an attachment and keeps the same request reference.
- Admin can retry a failed corrected-invoice notification; Tax Compliance cannot resend or reprocess a correction-requested invoice.
- All portal email delivery is routed through Gmail SMTP (`smtp.gmail.com`) using the existing Render Gmail credentials and central notification helper.
- Digital invoice detail/worklist wording shortened; redundant upload controls removed.

No database schema changes. Validate on Render with an Admin and Tax Compliance account before production use.
