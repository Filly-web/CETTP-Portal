# CETTP V3.12.82 — Admin Controls and Investment WHT Maturity Years

- Restricted destructive delete endpoints to Administrator sessions; existing POST and CSRF protections remain.
- Hid destructive controls from Tax Compliance-facing templates.
- Restricted central email settings, test delivery and email logs to Administrators, and moved navigation into the Admin section.
- Added Investment WHT maturity-year filters derived from each record's maturity date, with year counts and filtered register totals.
- No database schema migration or destructive database operation introduced.
