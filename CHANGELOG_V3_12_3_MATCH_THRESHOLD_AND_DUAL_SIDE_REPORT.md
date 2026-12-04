# CETTP V3.12.3 – Matching Threshold and Dual-Side Excel Report

- Unique one-to-one matches with confidence of at least 60% are automatically marked Matched and are not sent to Needs Review.
- Ambiguous candidate selections remain Pending Review regardless of score; one transaction cannot be matched twice.
- Matched Transactions and Bank vs GL Matching Excel sheets now explicitly show Bank Amount, Debit, Credit, Description/Narration and the corresponding GL/Cashbook Amount, Debit, Credit, Description/Narration.
- Where imported debit/credit columns are blank but a signed amount exists, report debit/credit values are derived using the bank versus GL sign convention.
- Grouped matches repeat the Bank side against each corresponding GL/Cashbook leg so every amount remains visible.
- No database schema change or data reset.
