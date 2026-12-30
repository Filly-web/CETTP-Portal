-- V3.12.70: additive storage for extracted figures from manual EFD invoices.
-- Existing invoice requests, attachments and digital invoice records are untouched.
CREATE TABLE IF NOT EXISTS efd_invoice_amount_extractions (
    id SERIAL PRIMARY KEY,
    request_id INTEGER NOT NULL UNIQUE REFERENCES efd_invoice_requests(id) ON DELETE CASCADE,
    amounts_json TEXT NOT NULL DEFAULT '{}',
    extraction_status VARCHAR(30) NOT NULL DEFAULT 'review_required',
    source_filename VARCHAR(255),
    extracted_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS ix_efd_invoice_amount_extractions_request_id
    ON efd_invoice_amount_extractions(request_id);
