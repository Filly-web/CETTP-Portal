# V3.12.29 – Bank Reconciliation Direction, Intelligent Allocation & Balance Agreement

## Changes
- Standardised transaction signs using cash impact: Bank credits are positive and Bank debits negative; GL/Cashbook debits are positive and GL/Cashbook credits negative.
- Matching now pairs the correct opposite accounting entries while comparing equal cash impact: GL debit ↔ Bank credit; GL credit ↔ Bank debit.
- Updated automatic one-to-one matching, manual one-to-one matching and manual grouped allocation to use the same cash-impact convention.
- Added automatic grouped match proposals in both directions: one bank line against multiple GL lines, and multiple bank lines against one GL line. Grouped proposals remain Pending Review and require user confirmation.
- Updated selected allocation totals, transaction worklists, matched reports and outstanding-note schedules to display the canonical cash-impact amount.
- Corrected the reconciliation statement: adjusted Bank = Bank closing balance + GL-only outstanding items; adjusted GL = GL closing balance + Bank-only outstanding items.
- Carried-forward unresolved items are included in the adjusted balance calculations and the Excel statement.
- The reconciliation statement now clearly reports BALANCED only when adjusted Bank and adjusted GL agree within TZS 0.01. Any remaining variance is shown as requiring investigation; the system does not create an unsupported balancing plug.
- Excel export retains the agreed eight-sheet structure and classifies the four notes using the corrected accounting direction.

## Compatibility and deployment
- No database schema migration or new environment variable is required.
- Existing PostgreSQL data, users, credentials, Gmail configuration, cron configuration and unrelated modules are retained.
- For legacy transaction rows with Debit/Credit columns, the reconciliation derives the canonical signed amount from those columns. Amount-only legacy imports without Debit/Credit indicators retain their stored signed amount; verify the source file's sign convention if those records are still open.
- New imports use Debit/Credit columns when available. Amount-only files should provide signed amounts in the canonical cash-impact convention or a Dr/Cr indicator.

## Validation
- Python compilation passed for application modules.
- Jinja parsing passed for the bank reconciliation period and statement templates.
- ZIP integrity check passed.
- Live Render/PostgreSQL execution, actual uploaded statement imports, generated workbook output and production data reconciliation have not been tested in this environment.
