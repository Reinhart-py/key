-- Multi-tenant SaaS Subscription, Usage Metering, and Webhook Idempotency Schema

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE billing_plans (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  code TEXT UNIQUE NOT NULL, -- e.g. 'pro_monthly', 'enterprise_annual'
  name TEXT NOT NULL,
  currency CHAR(3) NOT NULL DEFAULT 'USD',
  unit_amount_cents BIGINT NOT NULL,
  billing_interval TEXT NOT NULL CHECK (billing_interval IN ('month', 'year')),
  usage_metric_code TEXT, -- NULL for flat-rate plans; e.g. 'api_calls'
  included_units BIGINT NOT NULL DEFAULT 0,
  overage_unit_cents BIGINT NOT NULL DEFAULT 0,
  is_active BOOLEAN NOT NULL DEFAULT true
);

CREATE TABLE billing_subscriptions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL,
  plan_id UUID NOT NULL REFERENCES billing_plans(id),
  provider TEXT NOT NULL CHECK (provider IN ('stripe', 'razorpay', 'paypal', 'manual')),
  provider_customer_id TEXT,
  provider_subscription_id TEXT UNIQUE,
  status TEXT NOT NULL CHECK (status IN ('trialing', 'active', 'past_due', 'canceled', 'paused')),
  current_period_start TIMESTAMPTZ NOT NULL,
  current_period_end TIMESTAMPTZ NOT NULL,
  cancel_at_period_end BOOLEAN NOT NULL DEFAULT false,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_billing_sub_tenant ON billing_subscriptions(tenant_id);

CREATE TABLE billing_usage_events (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL,
  metric_code TEXT NOT NULL,
  quantity NUMERIC(18, 6) NOT NULL CHECK (quantity >= 0),
  idempotency_key TEXT NOT NULL,
  recorded_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, idempotency_key)
);
CREATE INDEX idx_billing_usage_window ON billing_usage_events(tenant_id, metric_code, recorded_at);

CREATE TABLE billing_webhook_events (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  provider TEXT NOT NULL,
  provider_event_id TEXT NOT NULL,
  event_type TEXT NOT NULL,
  payload JSONB NOT NULL,
  processed_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (provider, provider_event_id)
);
