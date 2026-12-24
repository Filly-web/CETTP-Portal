-- V3.12.59: retain original invoice issue date for automatic credit-note numbering.
-- Additive/backward-compatible: existing records remain unchanged and NULL is allowed for legacy rows.
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS original_invoice_date DATE;
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_original_invoice_date ON tax_credit_notes (original_invoice_date);
