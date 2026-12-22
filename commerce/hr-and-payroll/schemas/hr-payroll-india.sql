-- Reusable HRMS & India Payroll Core PostgreSQL Schema (PF, ESI, PT, TDS, Leave, Expense Claims)

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE hr_employees (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  employee_code TEXT UNIQUE NOT NULL,
  full_name TEXT NOT NULL,
  email TEXT UNIQUE NOT NULL,
  department TEXT,
  designation TEXT,
  date_of_joining DATE NOT NULL,
  pan_number TEXT,
  uan_number TEXT, -- India EPF Universal Account Number
  esic_number TEXT,
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'on_leave', 'terminated'))
);

CREATE TABLE hr_leave_requests (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  employee_id UUID NOT NULL REFERENCES hr_employees(id) ON DELETE CASCADE,
  leave_type TEXT NOT NULL CHECK (leave_type IN ('casual', 'sick', 'earned', 'unpaid')),
  start_date DATE NOT NULL,
  end_date DATE NOT NULL,
  days NUMERIC(5, 2) NOT NULL CHECK (days > 0),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'rejected', 'canceled')),
  approver_id UUID REFERENCES hr_employees(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE hr_salary_structures (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  employee_id UUID NOT NULL REFERENCES hr_employees(id) ON DELETE CASCADE,
  effective_from DATE NOT NULL,
  basic_paise BIGINT NOT NULL,
  hra_paise BIGINT NOT NULL DEFAULT 0,
  special_allowance_paise BIGINT NOT NULL DEFAULT 0,
  epf_applicable BOOLEAN NOT NULL DEFAULT true,
  esi_applicable BOOLEAN NOT NULL DEFAULT false
);

CREATE TABLE hr_payslips (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  employee_id UUID NOT NULL REFERENCES hr_employees(id),
  pay_period_month CHAR(7) NOT NULL, -- YYYY-MM
  gross_paise BIGINT NOT NULL,
  epf_employee_paise BIGINT NOT NULL DEFAULT 0,
  esi_employee_paise BIGINT NOT NULL DEFAULT 0,
  professional_tax_paise BIGINT NOT NULL DEFAULT 0,
  tds_paise BIGINT NOT NULL DEFAULT 0,
  net_pay_paise BIGINT NOT NULL,
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'finalized', 'paid')),
  UNIQUE (employee_id, pay_period_month)
);
