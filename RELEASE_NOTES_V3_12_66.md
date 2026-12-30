# CETTP V3.12.66 — EFD Workplace Listing Layout

## Changes
- Reordered the Tax/Admin EFD request workplace table to lead with Actions, Customer, Invoice Description, and Status.
- Added Amount VAT Exclusive (TZS) and VAT Amount (TZS) immediately after Status.
- Kept Reference, Requester, and Submitted after the new leading columns.
- Digital invoice taxable value and VAT are read from the existing digital invoice payload. Legacy/manual requests without a separately recorded VAT breakdown display an em dash; values are not guessed.
- Preserved existing filters, actions, request processing, and database schema.

## Data safety
No database migrations or schema changes. No existing records or stored invoices are modified.
