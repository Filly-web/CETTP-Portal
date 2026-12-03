# CETTP V3.11.5 – Bank-to-GL Transactional Reconciliation Report

## Changes
- Adds a `Bank vs GL Matching` Excel worksheet. Each matched group displays the bank statement line first and the linked GL/Cashbook line alongside it, with dates, references, descriptions, debit/credit amounts, match method and confidence.
- Unmatched bank and GL/Cashbook transactions are explicitly listed as bank-only or GL-only lines in the same worksheet.
- Adds an `Included Recon Items` worksheet for exceptions explicitly marked `Included in Reconciliation`.
- Adds the `Included in Reconciliation` status to exception review. This is available for bank charges, VAT on bank charges and other reconciling items.
- Enhances the VAT on Bank Charges worksheet to show whether a likely charge has been classified and marked for reconciliation.
- Reconciliation submission treats explicitly included items as reviewed/closed, while retaining their disclosure in the report.

## Important accounting control
Marking a line as included records its classification and disclosure; it does not automatically post a journal, create an input VAT claim, or change the bank/GL balances. Verify the bank charge and VAT tax invoice, confirm the corresponding GL treatment, and avoid double-counting any item already reflected in the GL closing balance. The report discloses included items separately so the preparer/reviewer can apply the correct reconciling treatment.

## Compatibility and tests
- Reuses the existing `BankReconException` table and existing status field; no schema migration is required.
- Existing imports, matches, approvals, audit history, authentication, environment variables and unrelated modules are retained.
