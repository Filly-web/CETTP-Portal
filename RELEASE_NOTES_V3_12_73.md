# CETTP V3.12.73 – Separate Delete Controls and Credit Note Deletion

## Changes
- EFD Tax Compliance workplace now displays the View/Open control in its own first column and the Delete Invoice control in its own final column. Delete is no longer grouped beside View in the first cell.
- Credit Note Register now includes a separate Delete control in the final column of each row.
- Credit note deletion is deliberately a soft-delete: the record is marked `Deleted` and excluded from the active register and active summary counts. Its generated Word document and audit history remain retained for traceability.
- Both delete actions remain POST-only and CSRF-protected. EFD deletion retains the existing Tax Compliance/Admin server-side authorization and confirmation prompt. Credit note deletion uses the existing Tax Compliance/Admin authorization and an explicit confirmation prompt.
- No database schema changes or migrations are required. No existing records are physically removed by the new credit-note deletion action.

## Validation
- Python compilation and ZIP integrity checked for this release.
- Live Render/PostgreSQL authorization and browser layout tests remain to be performed after deployment.
