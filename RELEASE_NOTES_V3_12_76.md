# CETTP V3.12.76 – Preserve the approved Britam credit note master

- Restores the original Britam credit note document as the authoritative output template.
- Preserves the template's existing layout, branding, approver signature and stamp in the final PDF.
- Removes extra footer text that was being appended outside the approved template.
- Retains only the existing continuous trailing-section adjustment needed to keep the populated master on one A4 page; the template's original header/footer and page design remain intact.
- Generates the final PDF only by converting the populated original template with LibreOffice.
- Removes the generic ReportLab fallback because it omitted the approved signature and stamp. If LibreOffice is unavailable, generation fails safely and no redesigned credit note is issued.
- Adds `apt.txt` with the LibreOffice Writer package required by the hosting environment.
- Retains the V3.12.75 EFD workplace visibility fix and all invoice-linked credit note safeguards.
- No database schema changes or data migration are required.
