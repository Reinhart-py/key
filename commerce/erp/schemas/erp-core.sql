-- Core ERP PostgreSQL Schema: Double-Entry Ledger, Inventory SKUs, Warehouses, and Invoices

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- 1. Chart of Accounts & Double-Entry General Ledger
CREATE TABLE erp_accounts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  code TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  account_type TEXT NOT NULL CHECK (account_type IN ('asset', 'liability', 'equity', 'revenue', 'expense')),
  currency CHAR(3) NOT NULL DEFAULT 'USD',
  is_active BOOLEAN NOT NULL DEFAULT true
);

CREATE TABLE erp_journal_entries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  entry_number TEXT UNIQUE NOT NULL,
  posted_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  memo TEXT,
  reference_type TEXT, -- e.g., 'sales_invoice', 'purchase_order', 'payment'
  reference_id UUID,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE erp_journal_lines (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  journal_entry_id UUID NOT NULL REFERENCES erp_journal_entries(id) ON DELETE CASCADE,
  account_id UUID NOT NULL REFERENCES erp_accounts(id),
  debit_cents BIGINT NOT NULL DEFAULT 0 CHECK (debit_cents >= 0),
  credit_cents BIGINT NOT NULL DEFAULT 0 CHECK (credit_cents >= 0),
  CHECK ((debit_cents > 0 AND credit_cents = 0) OR (credit_cents > 0 AND debit_cents = 0))
);

-- 2. Inventory Items, Warehouses & Immutable Stock Ledger
CREATE TABLE erp_warehouses (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  code TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  country_code CHAR(2) NOT NULL DEFAULT 'US'
);

CREATE TABLE erp_items (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  sku TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  unit_of_measure TEXT NOT NULL DEFAULT 'pcs',
  unit_cost_cents BIGINT NOT NULL DEFAULT 0,
  sale_price_cents BIGINT NOT NULL DEFAULT 0,
  is_stock_item BOOLEAN NOT NULL DEFAULT true,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE erp_stock_ledger (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  item_id UUID NOT NULL REFERENCES erp_items(id),
  warehouse_id UUID NOT NULL REFERENCES erp_warehouses(id),
  qty_delta NUMERIC(14, 4) NOT NULL,
  valuation_rate_cents BIGINT NOT NULL DEFAULT 0,
  voucher_type TEXT NOT NULL, -- 'purchase_receipt', 'delivery_note', 'stock_adjustment'
  voucher_id UUID NOT NULL,
  posted_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_erp_stock_item_wh ON erp_stock_ledger(item_id, warehouse_id);

-- 3. Invoices
CREATE TABLE erp_invoices (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  invoice_number TEXT UNIQUE NOT NULL,
  customer_name TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('draft', 'issued', 'partially_paid', 'paid', 'void')),
  currency CHAR(3) NOT NULL DEFAULT 'USD',
  subtotal_cents BIGINT NOT NULL DEFAULT 0,
  tax_cents BIGINT NOT NULL DEFAULT 0,
  total_cents BIGINT NOT NULL DEFAULT 0,
  due_date DATE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
