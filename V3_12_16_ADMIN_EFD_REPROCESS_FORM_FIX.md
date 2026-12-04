# V3.12.16 – Admin EFD Reprocessing Form Fix

## Issue fixed
Administrators authenticate into the established Tax workspace with `session['role'] == 'tax'` and a separate `session['is_admin'] == True` flag. The previous EFD correction screen and processing route checked only for the literal role `admin`, so an actual administrator could receive a correction request but would not see the verification-code and receipt-time fields and could not submit reprocessing.

## Changes
- Treat the authenticated `is_admin` session flag as the authoritative administrator permission while retaining the existing Tax workspace role.
- Show the correction reprocessing form to administrators, including the TRA verification code and receipt time fields.
- Keep the correction reprocessing form hidden from ordinary Tax Compliance users; they continue to see the awaiting-administrator message.
- Apply the same administrator check to retrying the corrected-invoice notification.
- Preserve normal new-invoice processing permissions and existing invoice references.

## Deployment
- No database migration required.
- Keep existing Render environment variables, PostgreSQL database, and Gmail notification configuration.
- Python syntax and template syntax checks passed. Live Render processing and email delivery still require deployment testing.
