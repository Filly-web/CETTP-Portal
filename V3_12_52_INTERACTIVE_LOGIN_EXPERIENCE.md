# CETTP V3.12.52 — Interactive Login Experience

## Changes
- Replaced the existing login page presentation with a responsive dark navy / electric blue glass-effect experience inspired by the supplied reference.
- Added subtle animated background lighting and a password-field elastic visual response.
- Added accessible show/hide password control.
- Retained existing email, PIN/password, workspace selection, CSRF protection and POST authentication flow.
- Retained the existing login route, password hashing, role detection, session handling, redirects and account permissions.
- No registration, password reset, password-strength enforcement or credential changes introduced.
- No database changes or migrations.

## Deployment
Deploy the package using the existing Render service configuration. No environment variable or database migration is required.
