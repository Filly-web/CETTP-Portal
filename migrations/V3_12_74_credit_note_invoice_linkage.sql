-- CETTP V3.12.74: additive invoice linkage for credit notes.
-- NULL values preserve all existing standalone/manual credit notes.
ALTER TABLE tax_credit_notes
    ADD COLUMN IF NOT EXISTS source_efd_request_id INTEGER NULL;

ALTER TABLE tax_credit_notes
    ADD COLUMN IF NOT EXISTS source_invoice_reference VARCHAR(120) NULL;

CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_source_efd_request_id
    ON tax_credit_notes (source_efd_request_id);

CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_source_invoice_reference
    ON tax_credit_notes (source_invoice_reference);
