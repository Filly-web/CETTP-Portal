# CETTP V3.12.71 – Restore Initiator Table Layout and Expand Visible Rows

## Changes
- Reverted the Initiator **My Invoices** table to the previous single-row column arrangement used in V3.12.68.
- Restored the original sequence: Request, Customer, Invoice Description, Submitted, Status, EFD Verification Code, Receipt Time, TRA Verification URL, Invoice, Action.
- Removed the two-tier `MY EFD REQUEST OPTION` heading and the forced placement of TRA Verification URL and Invoice as the first two columns.
- Increased the Initiator invoice table viewport to approximately nine rows (510px) and retained vertical scrolling (`overflow-y:auto`) plus horizontal scrolling for smaller screens.
- Updated the on-screen guidance to say “9 rows visible · scroll down for more”.
- Preserved V3.12.70 manual invoice amount extraction, OCR support, reports, existing EFD workflows, and all other functionality.

## Data and deployment safety
- No database schema changes or migrations in this release.
- No existing records, invoice files, or financial data are modified or deleted by this layout-only update.
- Deploy by replacing the application files with this package and restarting the existing service. Keep existing database and environment settings unchanged.
