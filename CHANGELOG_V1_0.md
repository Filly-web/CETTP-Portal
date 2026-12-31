# CETTP V1.0 — Official Baseline Release

This release establishes CETTP V1.0 as the official baseline for the current Tax Compliance & Cancellation Tracking Portal.

## Included functionality

- Tax Compliance dashboard and request-processing workflows.
- Administrator-only deletion controls and email-log administration.
- Investment WHT maturity-year categories based on the maturity date.
- Medical, General Insurance, Manual and Reinsurance invoice workspaces.
- Reinsurance digital invoice generation using the supplied Britam Word template.
- Selectable Reinsurance VAT rates of 0% and 18%.
- Reinsurance processed Word invoice filenames using the customer's first name, invoice cover type and “Processed”.
- Existing EFD submission, verification and QR-code workflows.

## Release notes

- General Insurance action button: “Create a GI invoice”.
- Reinsurance form customer and transaction fields are left blank for initiator entry, with examples retained in the relevant fields.
- Original Britam template branding and approval/signature layout are retained.
- No database schema migration or destructive database operation is included in this version-label change.
