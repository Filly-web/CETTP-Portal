# CETTP V3.8.5 Deployment

1. Back up the existing Render PostgreSQL database using the normal production backup procedure.
2. Replace the deployed application source with the contents of this release package.
3. Keep the existing Render environment variables, especially `DATABASE_URL` and `SECRET_KEY`.
4. Use the existing build and start commands. Install dependencies from `requirements.txt` as part of the normal Render build.
5. Do **not** run `drop_all`, truncate tables, switch database engines, or create a fresh production database. This release has no schema migration.
6. After deployment, sign in with an existing Tax Compliance or Admin account and open `/efd-compliance`.
7. Verify the reporting month, uploads, category totals, pagination and export against a known reporting period.

If the page still returns an error, retain the Render log entry and the selected reporting month for diagnosis. The package does not contain production database credentials or production data.
