# Deploying CETTP V3.11.5

Replace the source with this ZIP and deploy through the existing Render service. No manual database migration is required. In the bank reconciliation period, flag a bank charge or VAT line using the exception category, verify the item and evidence, then change its status to `Included in Reconciliation`. Export the Excel report and review `Bank vs GL Matching`, `Included Recon Items`, `VAT on Bank Charges`, and the formal `Reconciliation Statement`.

The inclusion status is a review/disclosure control only. It does not automatically post journals or claim input VAT. The preparer must ensure that amounts are not double-counted in the formal reconciliation.
