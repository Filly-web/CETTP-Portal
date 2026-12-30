# V3.12.78 - Credit note generation and extraction fix

- Added module-level `subprocess` and `tempfile` imports used by invoice amount extraction.
- Added a Docker runtime with LibreOffice Writer installed for faithful DOCX-to-PDF conversion of the original Britam credit note template.
- Preserved the original Britam template and existing approval signature/stamp; no redesigned fallback is introduced.
- No database schema or data changes.
