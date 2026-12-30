# CETTP V3.12.72 — Initiator Table Restoration and Manual Invoice Amount Extraction Fix

## Fixes
- Restored the Initiator **My Invoices** table to the original single-row column order from V3.12.68: Request, Customer, Invoice Description, Submitted, Status, EFD Verification Code, Receipt Time, TRA Verification URL, Invoice, Action.
- Corrected the table body cells to match the header order. The prior release had changed the header but left the first two body cells in the V3.12.69 order, causing the apparent failure to restore the layout.
- Retained the 9-row viewing area and vertical/horizontal scrolling, plus the existing customer/date filters and sorting.
- Improved manual DOCX amount extraction for common invoice labels including Subtotal, Taxable Amount/Value, Amount Before VAT, VAT Amount, VAT percentage labels, Invoice Total, Grand Total, and Amount Payable.
- Manual DOCX invoices are re-extracted when the Tax Compliance workplace or Excel report is generated, replacing stale earlier extraction results rather than continuing to use a previously saved failed result.
- Excel report status text now identifies missing/unverified figures specifically; extracted net, VAT, and gross amounts remain populated whenever reliably identified, even if another figure still requires review.

## Data and deployment safety
- No database reset, table deletion, destructive migration, or existing-record deletion is included.
- Existing V3.12.70 additive extraction migration remains included and unchanged.
- Original invoice files and processed invoice files remain preserved.
- Existing roles, permissions, CSRF protection, audit workflow, email workflow, and report access restrictions are retained.

## Validation performed
- Python compilation passed for `app.py` and `efd_portal.py`.
- Synthetic DOCX table test passed: Subtotal before VAT 100,000.00 + VAT 18% 18,000.00 = Grand Total 118,000.00; all three figures were extracted and the arithmetic consistency check passed.
- ZIP integrity test passed.
- Live Render/PostgreSQL/SMTP integration has not been run from this environment.
