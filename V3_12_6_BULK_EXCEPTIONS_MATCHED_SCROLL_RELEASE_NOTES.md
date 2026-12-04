CETTP V3.12.6 – Matched Report Scroll and Bulk Exceptions

Changes
- Matched transactions report now sits in a fixed-height scroll viewport with sticky headings, showing roughly five records at a time and allowing the user to scroll to later matches and details.
- Transaction worklist now supports selecting multiple eligible unmatched bank/GL/Cashbook transactions.
- A single category, explanation, responsible officer and expected resolution date can be applied to the selected transactions in one save.
- Bulk exception creation skips transactions that already have an open exception, prevents matched/resolved lines from being reclassified, updates transaction status to Exception, sets the period to Pending Review, and records an audit entry.
- No database schema migration is required.

Validation
- Python syntax compilation and ZIP integrity checked.
- Live Render/database integration was not available for this build.
