-- Multi-Warehouse Inventory & WMS Core PostgreSQL Schema

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE wms_warehouses (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  code TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  address TEXT
);

CREATE TABLE wms_locations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  warehouse_id UUID NOT NULL REFERENCES wms_warehouses(id) ON DELETE CASCADE,
  bin_code TEXT NOT NULL, -- e.g. A1-R02-S03
  location_type TEXT NOT NULL CHECK (location_type IN ('receiving', 'storage', 'picking', 'packing', 'damaged')),
  UNIQUE (warehouse_id, bin_code)
);

CREATE TABLE wms_skus (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  sku TEXT UNIQUE NOT NULL,
  barcode TEXT,
  name TEXT NOT NULL,
  reorder_point INT NOT NULL DEFAULT 0
);

CREATE TABLE wms_stock_quants (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  sku_id UUID NOT NULL REFERENCES wms_skus(id),
  location_id UUID NOT NULL REFERENCES wms_locations(id),
  lot_number TEXT NOT NULL DEFAULT '',
  qty_on_hand NUMERIC(14, 4) NOT NULL DEFAULT 0,
  qty_reserved NUMERIC(14, 4) NOT NULL DEFAULT 0,
  UNIQUE (sku_id, location_id, lot_number)
);

CREATE TABLE wms_stock_moves (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  sku_id UUID NOT NULL REFERENCES wms_skus(id),
  from_location_id UUID REFERENCES wms_locations(id),
  to_location_id UUID REFERENCES wms_locations(id),
  quantity NUMERIC(14, 4) NOT NULL CHECK (quantity > 0),
  reference_doc TEXT NOT NULL, -- PO / SO / AUDIT ID
  status TEXT NOT NULL DEFAULT 'done' CHECK (status IN ('draft', 'assigned', 'done', 'canceled')),
  moved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
