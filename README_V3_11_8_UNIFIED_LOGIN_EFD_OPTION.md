# CETTP V3.11.8 – Unified Login with EFD-to-Invoice Option

## Login changes
- Consolidates access into one sign-in page using the existing CETTP user accounts and password/PIN verification.
- Removes separate Initiator and Tax Compliance workspace choices from the sign-in experience; user role is resolved from the authenticated account.
- Adds a post-login workspace selector: CETTP Main Workspace or EFD-to-Invoice Portal.
- Keeps the EFD-to-Invoice portal, its routes, processing/history data and existing access guard intact.
- Preserves safe `next` redirects so a user following a protected EFD portal link returns to the requested page after signing in.
- Legacy `/enter/tax` and `/enter/initiator` URLs continue to redirect to the unified login for backward compatibility; they do not provide separate authentication paths.

## Deployment
Deploy this ZIP over the existing CETTP application using the same Render service, environment variables and PostgreSQL database. No database migration or data reset is included.

## Validation
Static Python compilation, template parsing and ZIP integrity checks are performed for this package. A live Render login test is not performed here. Test with an existing Initiator account and an existing Tax/Admin account, selecting both workspace destinations. Confirm protected EFD routes redirect to the unified login and return to the requested route after authentication.
