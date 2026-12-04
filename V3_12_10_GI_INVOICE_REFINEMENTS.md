# V3.12.10 – General Insurance invoice refinements

- Customer VRN is optional on the General Insurance form and in server-side validation. If no VRN is supplied, the VRN line is omitted from the generated invoice.
- General Insurance Prepared By uses first initial + surname (e.g. Filibert Augusti → Faugusti).
- The signatory/system date area prints the date only (e.g. 04 December 2026), without the words “System Date Captured”.
- The internally generated final processed digital invoice downloads using the customer/insured name, e.g. “Mansoor Daya processed invoice.docx”.
- No database schema changes.
