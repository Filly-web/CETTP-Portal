-- V3.12.63: CLEAN RESET OF THE CREDIT NOTE MODULE ONLY.
-- DESTRUCTIVE: permanently removes all rows and the existing structure in
-- public.tax_credit_note_audit and public.tax_credit_notes, then recreates
-- both tables to match the V3.12.63 ORM model.
-- Does NOT drop/reset any other CETTP table, EFD request, user, or module.
-- Take and verify a full PostgreSQL backup before running.

BEGIN;

-- Drop child table first so its FK does not block removal of the parent.
DROP TABLE IF EXISTS public.tax_credit_note_audit;
DROP TABLE IF EXISTS public.tax_credit_notes;

CREATE TABLE public.tax_credit_notes (
    id SERIAL PRIMARY KEY,
    credit_note_no VARCHAR(100) NOT NULL UNIQUE,
    insured_name VARCHAR(200) NOT NULL,
    mobile_number VARCHAR(60) NOT NULL,
    country VARCHAR(100) NOT NULL DEFAULT 'Tanzania',
    customer_tin VARCHAR(40) NOT NULL,
    vrn VARCHAR(40),
    reference VARCHAR(120),
    agent VARCHAR(160) NOT NULL,
    cover_type VARCHAR(120) NOT NULL,
    debit_note_no VARCHAR(100) NOT NULL,
    premium_description VARCHAR(500) NOT NULL,
    cancellation_reason TEXT NOT NULL,
    net_amount NUMERIC(18,2) NOT NULL,
    vat_amount NUMERIC(18,2) NOT NULL DEFAULT 0,
    gross_amount NUMERIC(18,2) NOT NULL,
    exchange_rate NUMERIC(18,6) NOT NULL DEFAULT 0,
    prepared_by VARCHAR(120) NOT NULL,
    credit_note_date DATE NOT NULL,
    original_invoice_date DATE,
    source_efd_request_id INTEGER,
    source_efd_reference VARCHAR(32),
    source_invoice_snapshot TEXT,
    cancelled_efd_verification_code VARCHAR(180),
    efd_code_updated_by VARCHAR(120),
    efd_code_updated_at TIMESTAMP WITHOUT TIME ZONE,
    document_filename VARCHAR(180) NOT NULL,
    document_data BYTEA NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'Processed',
    created_by VARCHAR(120) NOT NULL,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX ix_tax_credit_notes_insured_name ON public.tax_credit_notes (insured_name);
CREATE INDEX ix_tax_credit_notes_original_invoice_date ON public.tax_credit_notes (original_invoice_date);
CREATE INDEX ix_tax_credit_notes_source_efd_request_id ON public.tax_credit_notes (source_efd_request_id);
CREATE INDEX ix_tax_credit_notes_source_efd_reference ON public.tax_credit_notes (source_efd_reference);
CREATE INDEX ix_tax_credit_notes_cancelled_efd_verification_code ON public.tax_credit_notes (cancelled_efd_verification_code);
CREATE INDEX ix_tax_credit_notes_status ON public.tax_credit_notes (status);
CREATE INDEX ix_tax_credit_notes_created_at ON public.tax_credit_notes (created_at);

CREATE TABLE public.tax_credit_note_audit (
    id SERIAL PRIMARY KEY,
    credit_note_id INTEGER NOT NULL REFERENCES public.tax_credit_notes(id),
    actor VARCHAR(120) NOT NULL,
    action VARCHAR(80) NOT NULL,
    details TEXT,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX ix_tax_credit_note_audit_credit_note_id ON public.tax_credit_note_audit (credit_note_id);
CREATE INDEX ix_tax_credit_note_audit_created_at ON public.tax_credit_note_audit (created_at);

COMMIT;
