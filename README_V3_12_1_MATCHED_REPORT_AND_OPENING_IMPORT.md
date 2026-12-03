# CETTP V3.12.1 – Clear Matched Report and Opening Outstanding Import

- Redesigned the on-screen Matched Transactions report as a side-by-side view: Bank date/reference/cheque/debit/credit/narration/counterparty first, then GL/Cashbook equivalents.
- Redesigned the Excel Matched Transactions sheet with one row per paired leg, bank fields first and GL/Cashbook fields second, followed by match criteria, confidence, matching timestamp and status. Grouped one-to-many matches retain all legs.
- Added an explicit “Import as opening outstanding items” checkbox to the existing Bank / GL / Cashbook import. It accepts original transaction dates from earlier months, retains those dates, and marks the records as opening items.
- Imported opening items are included in opening outstanding, aging, carry-forward and intelligent matching, and excluded from the current-period newly identified unreconciled movement.
- Added an additive Boolean metadata column `is_opening_item`; startup migration checks column existence before adding it. Existing records default to FALSE. No records are deleted or rewritten.
- Existing unified login, EFD-to-Invoice option, Gmail SMTP setup and other CETTP modules retained.

## Import template
Use the normal bank or GL/Cashbook import columns. Keep the transaction's original date, reference, narration, debit and credit values. Select “Import as opening outstanding items” only for genuine unresolved items from prior periods that were not previously loaded.
