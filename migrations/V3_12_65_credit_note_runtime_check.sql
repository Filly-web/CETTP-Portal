-- V3.12.65 read-only diagnostics. Safe to run on production.
SELECT current_database() AS database_name,
       current_schema() AS current_schema,
       current_user AS database_user,
       to_regclass('public.tax_credit_notes') AS credit_note_table,
       to_regclass('public.tax_credit_note_audit') AS credit_note_audit_table;

SELECT column_name, data_type, is_nullable, column_default
FROM information_schema.columns
WHERE table_schema = 'public'
  AND table_name = 'tax_credit_notes'
ORDER BY ordinal_position;

SELECT COUNT(*) AS credit_note_record_count
FROM public.tax_credit_notes;

SELECT COUNT(*) AS credit_note_audit_record_count
FROM public.tax_credit_note_audit;

SELECT conname, contype, pg_get_constraintdef(oid) AS definition
FROM pg_constraint
WHERE conrelid = 'public.tax_credit_notes'::regclass
ORDER BY conname;

-- Shows the highest existing suffix for each month/year represented.
SELECT split_part(credit_note_no, '/', 3) AS month,
       split_part(credit_note_no, '/', 4) AS year,
       MAX(NULLIF(split_part(credit_note_no, '/', 5), '')::integer) AS highest_number
FROM public.tax_credit_notes
WHERE credit_note_no LIKE 'BITL/CRD/%'
  AND split_part(credit_note_no, '/', 5) ~ '^[0-9]+$'
GROUP BY split_part(credit_note_no, '/', 3), split_part(credit_note_no, '/', 4)
ORDER BY year, month;
