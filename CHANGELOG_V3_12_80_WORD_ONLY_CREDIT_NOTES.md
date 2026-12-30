# CETTP V3.12.80 — Word-only credit notes

- Credit note generation now populates and stores the original Britam DOCX template directly.
- Removed the LibreOffice/PDF conversion requirement from the credit-note creation and download paths.
- Final new credit notes download as `.docx`, retaining the original template, layout, branding, signature and stamp.
- Credit note register and creation form now identify the output as Word.
- Historical PDF credit-note records remain downloadable in their original PDF format; they are not silently converted.
- Legacy `.doc` amount extraction no longer fails merely because `antiword` is absent; users can verify/enter amounts manually. DOCX source extraction remains supported.
- No database schema changes or migrations. No existing records are modified.
