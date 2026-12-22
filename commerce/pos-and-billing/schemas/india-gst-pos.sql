-- India GST POS & Retail Billing PostgreSQL Schema (HSN/SAC, CGST/SGST/IGST, Receipts)

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE pos_stores (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  gstin TEXT NOT NULL, -- 15-char Indian GSTIN
  state_code CHAR(2) NOT NULL -- e.g. '27' Maharashtra, '29' Karnataka
);

CREATE TABLE pos_products (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  sku TEXT UNIQUE NOT NULL,
  barcode TEXT,
  name TEXT NOT NULL,
  hsn_sac_code TEXT NOT NULL,
  gst_rate_bps INT NOT NULL CHECK (gst_rate_bps IN (0, 500, 1200, 1800, 2800)), -- basis points (1800 = 18%)
  mrp_paise BIGINT NOT NULL,
  selling_price_paise BIGINT NOT NULL
);

CREATE TABLE pos_invoices (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  store_id UUID NOT NULL REFERENCES pos_stores(id),
  invoice_number TEXT UNIQUE NOT NULL,
  customer_gstin TEXT,
  place_of_supply_state CHAR(2) NOT NULL,
  is_interstate BOOLEAN NOT NULL,
  taxable_paise BIGINT NOT NULL,
  cgst_paise BIGINT NOT NULL DEFAULT 0,
  sgst_paise BIGINT NOT NULL DEFAULT 0,
  igst_paise BIGINT NOT NULL DEFAULT 0,
  total_paise BIGINT NOT NULL,
  payment_mode TEXT NOT NULL CHECK (payment_mode IN ('cash', 'upi', 'card', 'split')),
  issued_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE pos_invoice_lines (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  invoice_id UUID NOT NULL REFERENCES pos_invoices(id) ON DELETE CASCADE,
  product_id UUID NOT NULL REFERENCES pos_products(id),
  hsn_sac_code TEXT NOT NULL,
  qty NUMERIC(12, 3) NOT NULL CHECK (qty > 0),
  unit_price_paise BIGINT NOT NULL,
  gst_rate_bps INT NOT NULL,
  tax_paise BIGINT NOT NULL,
  line_total_paise BIGINT NOT NULL
);
