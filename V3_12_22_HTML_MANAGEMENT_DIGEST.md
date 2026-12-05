# CETTP V3.12.22 – Compact HTML Management Digest

## Changes
- Replaced the long plain-text management digest with a compact, responsive HTML email dashboard and a plain-text fallback.
- Added four headline indicators: overdue tax items, open cases, EFD requests awaiting action, and matured investment WHT follow-ups.
- Converted operational sections into concise tables showing a maximum of five priority records per section, with a note directing users to CETTP for the full register.
- Added clear status labels, ageing, and owner visibility for tax deadlines, cases, EFD requests, WHT follow-ups, and reconciliation exceptions.
- Corrected tax deadline display to derive overdue/due-soon status from the actual due date rather than relying on a stale stored status label.
- Excluded deleted, rejected, cancelled, completed, and processed EFD requests from the pending count.
- Focused investment WHT follow-ups on matured investments with outstanding WHT and/or missing certificates.
- Added optional HTML alternative support to the central email sender; existing email callers and plain-text notifications remain compatible.
- Preserved the existing 8:00 AM and 5:00 PM EAT digest checkpoints, two-hour pending-task reminders, Gmail delivery, recipient `faugusti@britam.co.tz`, and external scheduler endpoint/token configuration.

## Deployment
- Replace the deployed CETTP source with this release and redeploy the existing Render web service.
- No database migration or new environment variable is required.
- Keep the existing cron-job.org POST schedule, endpoint, Authorization header, and `SMART_TODO_CRON_TOKEN` unchanged.

## Validation
- Python compilation passed for `app.py`, `smart_todo_reminders.py`, and `calendar_reminders.py`.
- ZIP integrity check passed.
- Live Render database and Gmail delivery were not tested as part of packaging.
