-- Run AFTER V3_12_64_credit_note_clean_reset.sql on the same connection.
SELECT current_database() AS database_name,
       current_schema() AS schema_name,
       current_setting('search_path') AS search_path,
       (SELECT COUNT(*) FROM public.tax_credit_notes) AS credit_note_rows,
       (SELECT COUNT(*) FROM public.tax_credit_note_audit) AS audit_rows;

-- Expected: credit_note_rows = 0 and audit_rows = 0.
-- Confirm the model columns exist:
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema='public' AND table_name='tax_credit_notes'
ORDER BY ordinal_position;
