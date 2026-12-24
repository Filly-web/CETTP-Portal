-- V3.12.60: Repair/complete the Credit Note schema and support optional EFD-originated credit notes.
-- Idempotent and additive. Does not drop, truncate, rename or overwrite existing records.
-- Run once against the CETTP PostgreSQL database before deploying V3.12.60.

CREATE TABLE IF NOT EXISTS tax_credit_notes (
    id SERIAL PRIMARY KEY,
    credit_note_no VARCHAR(100) NOT NULL UNIQUE,
    insured_name VARCHAR(200) NOT NULL DEFAULT '',
    mobile_number VARCHAR(60) NOT NULL DEFAULT '',
    country VARCHAR(100) NOT NULL DEFAULT 'Tanzania',
    customer_tin VARCHAR(40) NOT NULL DEFAULT '',
    vrn VARCHAR(40), reference VARCHAR(120),
    agent VARCHAR(160) NOT NULL DEFAULT '',
    cover_type VARCHAR(120) NOT NULL DEFAULT '',
    debit_note_no VARCHAR(100) NOT NULL DEFAULT '',
    premium_description VARCHAR(500) NOT NULL DEFAULT '',
    cancellation_reason TEXT NOT NULL DEFAULT '',
    net_amount NUMERIC(18,2) NOT NULL DEFAULT 0,
    vat_amount NUMERIC(18,2) NOT NULL DEFAULT 0,
    gross_amount NUMERIC(18,2) NOT NULL DEFAULT 0,
    exchange_rate NUMERIC(18,6) NOT NULL DEFAULT 0,
    prepared_by VARCHAR(120) NOT NULL DEFAULT '',
    credit_note_date DATE NOT NULL DEFAULT CURRENT_DATE,
    original_invoice_date DATE,
    source_efd_request_id INTEGER,
    source_efd_reference VARCHAR(32),
    source_invoice_snapshot TEXT,
    cancelled_efd_verification_code VARCHAR(180),
    efd_code_updated_by VARCHAR(120), efd_code_updated_at TIMESTAMP WITHOUT TIME ZONE,
    document_filename VARCHAR(180) NOT NULL DEFAULT '',
    document_data BYTEA NOT NULL DEFAULT '\x'::bytea,
    status VARCHAR(20) NOT NULL DEFAULT 'Processed',
    created_by VARCHAR(120) NOT NULL DEFAULT '',
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Complete partially-created/older versions of this table without changing existing values.
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS credit_note_no VARCHAR(100);
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS insured_name VARCHAR(200) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS mobile_number VARCHAR(60) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS country VARCHAR(100) NOT NULL DEFAULT 'Tanzania';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS customer_tin VARCHAR(40) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS vrn VARCHAR(40);
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS reference VARCHAR(120);
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS agent VARCHAR(160) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS cover_type VARCHAR(120) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS debit_note_no VARCHAR(100) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS premium_description VARCHAR(500) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS cancellation_reason TEXT NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS net_amount NUMERIC(18,2) NOT NULL DEFAULT 0;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS vat_amount NUMERIC(18,2) NOT NULL DEFAULT 0;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS gross_amount NUMERIC(18,2) NOT NULL DEFAULT 0;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS exchange_rate NUMERIC(18,6) NOT NULL DEFAULT 0;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS prepared_by VARCHAR(120) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS credit_note_date DATE NOT NULL DEFAULT CURRENT_DATE;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS original_invoice_date DATE;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS source_efd_request_id INTEGER;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS source_efd_reference VARCHAR(32);
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS source_invoice_snapshot TEXT;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS cancelled_efd_verification_code VARCHAR(180);
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS efd_code_updated_by VARCHAR(120);
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS efd_code_updated_at TIMESTAMP WITHOUT TIME ZONE;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS document_filename VARCHAR(180) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS document_data BYTEA NOT NULL DEFAULT '\x'::bytea;
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS status VARCHAR(20) NOT NULL DEFAULT 'Processed';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS created_by VARCHAR(120) NOT NULL DEFAULT '';
ALTER TABLE tax_credit_notes ADD COLUMN IF NOT EXISTS created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP;

-- Ensure a usable unique number constraint exists even if the table pre-dated the original migration.
CREATE UNIQUE INDEX IF NOT EXISTS uq_tax_credit_notes_credit_note_no ON tax_credit_notes (credit_note_no);
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_credit_note_no ON tax_credit_notes (credit_note_no);
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_insured_name ON tax_credit_notes (insured_name);
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_cancelled_efd_verification_code ON tax_credit_notes (cancelled_efd_verification_code);
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_status ON tax_credit_notes (status);
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_created_at ON tax_credit_notes (created_at);
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_original_invoice_date ON tax_credit_notes (original_invoice_date);
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_source_efd_request_id ON tax_credit_notes (source_efd_request_id);
CREATE INDEX IF NOT EXISTS ix_tax_credit_notes_source_efd_reference ON tax_credit_notes (source_efd_reference);

DO $$ BEGIN
    IF to_regclass('public.efd_invoice_requests') IS NOT NULL
       AND NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'fk_tax_credit_notes_source_efd_request') THEN
        ALTER TABLE tax_credit_notes ADD CONSTRAINT fk_tax_credit_notes_source_efd_request
            FOREIGN KEY (source_efd_request_id) REFERENCES efd_invoice_requests(id) ON DELETE SET NULL;
    END IF;
END $$;

CREATE TABLE IF NOT EXISTS tax_credit_note_audit (
    id SERIAL PRIMARY KEY,
    credit_note_id INTEGER NOT NULL REFERENCES tax_credit_notes(id),
    actor VARCHAR(120) NOT NULL DEFAULT 'System',
    action VARCHAR(80) NOT NULL DEFAULT 'Record retained',
    details TEXT,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);
ALTER TABLE tax_credit_note_audit ADD COLUMN IF NOT EXISTS credit_note_id INTEGER;
ALTER TABLE tax_credit_note_audit ADD COLUMN IF NOT EXISTS actor VARCHAR(120) NOT NULL DEFAULT 'System';
ALTER TABLE tax_credit_note_audit ADD COLUMN IF NOT EXISTS action VARCHAR(80) NOT NULL DEFAULT 'Record retained';
ALTER TABLE tax_credit_note_audit ADD COLUMN IF NOT EXISTS details TEXT;
ALTER TABLE tax_credit_note_audit ADD COLUMN IF NOT EXISTS created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP;
CREATE INDEX IF NOT EXISTS ix_tax_credit_note_audit_credit_note_id ON tax_credit_note_audit (credit_note_id);
CREATE INDEX IF NOT EXISTS ix_tax_credit_note_audit_created_at ON tax_credit_note_audit (created_at);
