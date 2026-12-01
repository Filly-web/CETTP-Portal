# CETTP V3.8.4 — Authenticated Home Routing Fix

## Issue
When an authenticated user visited the root URL (`/`) or clicked the Britam logo, the application rendered `home.html`. Because `home.html` extends `base.html`, the authenticated header and sidebar appeared around the public Welcome to CETTP workspace-selection content, creating a double-screen appearance.

## Fix
Updated the `/` route in `app.py`:
- Initiator sessions redirect to `initiator_dashboard`.
- Tax Compliance and administrator sessions redirect to `dashboard`.
- Signed-out visitors continue to see the existing public Welcome to CETTP page.

## Scope and safety
- Routing-only change.
- No database schema, migration, data, permissions, or business workflow changes.
- Existing templates and styling are retained.
