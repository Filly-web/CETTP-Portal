# Britam CETTP V3.8.4 – Database Recovery Protection and EFD Financial Reconciliation

## Database safety and recovery
- Added an explicit startup schema check that uses SQLAlchemy `create_all()` check-first behaviour to create missing model tables only; it never drops, truncates, or resets existing tables.
- Startup now fails closed when a non-empty database has no CETTP anchor table (`cettp_users`, `case`, or `efd_recon_batches`), helping prevent CETTP from silently initialising its schema inside an unrelated application's database.
- Existing Admin bootstrap behaviour is retained: an active configured Admin password is not overwritten on ordinary restarts.
- Added additive migration for `efd_recon_rows.premium_ex_vat` and `efd_recon_rows.vat_amount`; existing EFD rows remain in place and their new fields remain NULL until a new source upload supplies the amounts.

## EFD verification matching
- AIMS verification codes retain their original value, including a time suffix such as `_233228`.
- Matching normalises whitespace/case and removes the suffix beginning at the first underscore, allowing `1NH61B2739_233228` to match TRA `1NH61B2739`.
- Duplicate normalised codes are not automatically paired; they remain exceptions for manual review.

## Policy-level financial reconciliation
- AIMS premium exclusive of VAT is read from column AW; AIMS VAT is read from column AY.
- TRA amount exclusive of VAT is read from column H; TRA VAT is read from column J.
- Explicit recognised headers are preferred where present; the specified source columns are used as fallback.
- On-screen report and Excel export now show source amounts, policy number, original and normalised verification codes, premium difference, VAT difference, and separate EFD/financial outcomes.
- Missing source amounts remain NULL / “Not Available”; they are not treated as zero.
- Excel export includes a policy reconciliation sheet, financial totals, and amounts on key exception sheets.

## Compatibility
- Existing EFD `amount` field retained for compatibility.
- Existing uploads, batch history, role permissions, and other CETTP modules retained.
