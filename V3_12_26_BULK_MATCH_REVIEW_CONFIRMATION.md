# V3.12.26 – Bulk Match Review Confirmation

## Changes
- Added multi-select checkboxes to Pending Match Review proposals.
- Added Select All and selected-proposal counter.
- Added bulk Confirm Selected and Reject Selected actions.
- Added an optional reviewer note applied to the selected proposals.
- Bulk processing validates the entire selection before changing any records. It refuses the operation if a proposal is missing, no longer pending, has missing transaction lines, belongs to another period, or overlaps another selected proposal.
- Successful confirmations mark all proposal transaction lines as Matched and set proposal confidence to User Confirmed.
- Bulk rejections return transaction lines to Unmatched and remove the rejected proposal and its proposal-item links.
- Each proposal action is recorded separately in the existing reconciliation audit history.

## Deployment
- No database migration or new environment variables required.
- Retains the existing manual one-to-one and grouped allocation workflows.
- Deploy by replacing the existing CETTP source ZIP and redeploying the current Render service.

## Validation
- Python syntax compilation and Jinja template parsing passed.
- ZIP integrity check passed.
- Live production workflow testing remains required.
