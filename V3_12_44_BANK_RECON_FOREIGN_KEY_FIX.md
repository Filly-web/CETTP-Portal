# V3.12.44 – Bank Reconciliation match-review foreign-key fix

## Issue addressed

Rejecting a pending match proposal could fail with a PostgreSQL ForeignKeyViolation
when the application attempted to delete a row from `bank_recon_matches` while
rows in `bank_recon_match_items` still referenced it.

## Changes

- In bulk match rejection, explicitly flush linked `bank_recon_match_items`
  deletions before deleting the parent `bank_recon_matches` row.
- Apply the same safe deletion order to single-proposal rejection.
- Preserve the existing transaction status reset to `Unmatched`, audit logging,
  and review workflow.
- No schema change, cascade-delete rule, or data cleanup is introduced.
- Deployment does not delete existing match or transaction records.

## Deployment and verification

Deploy to the existing Render service using the established ZIP replacement
workflow. Keep the existing production database and environment variables
unchanged.

After deployment, test rejecting one non-critical pending proposal, then test
bulk rejection of selected pending proposals. Confirm linked transactions
return to `Unmatched` and the audit trail records the rejection. Test bulk
confirmation separately; confirmation does not delete match records.

Python syntax compilation, ZIP integrity, and source-order checks passed.
Live Render/PostgreSQL testing was not available in this build environment.
