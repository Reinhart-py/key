# HRMS & India Payroll (PF, ESI, TDS, Leave)

> **Domain**: Commerce & Business Apps · **Path**: `commerce/hr-and-payroll/` · **Tags**: `hrms`, `payroll`, `india-payroll`, `pf`, `esi`, `tds`, `leave`, `frappe-hr`, `horilla`

HR & Payroll PostgreSQL schema (PF/ESI/PT/TDS/Leave) plus Frappe HR, Horilla, and JantaHR references.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/hr-payroll-india.sql`](./schemas/hr-payroll-india.sql) - Employees, Leave, Salary Structures, and India PF/ESI/PT/TDS Payslips schema

## When to Use What

| System | Stack | License | Notes |
| :--- | :--- | :--- | :--- |
| **Frappe HR** | Python / Frappe | GPL-3.0 | 13+ modules: leave, expense claims, salary structures, tax slabs |
| **JantaHR** | Web + Android + Supabase | AGPL-3.0 | India PF, ESI, TDS, PT & labour codes (verify math—new repo) |
| **Horilla** | Python / Django | LGPL-2.1 | General open-source HRMS |

## How It Works (Architecture)

```mermaid
erDiagram
  HR_EMPLOYEES ||--o{ HR_LEAVE_REQUESTS : submits
  HR_EMPLOYEES ||--o{ HR_SALARY_STRUCTURES : assigned
  HR_EMPLOYEES ||--o{ HR_PAYSLIPS : receives
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/hr-payroll-india.sql`)

## Setup & Quickstart

```bash
psql "$DATABASE_URL" -f commerce/hr-and-payroll/schemas/hr-payroll-india.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [frappe/hrms](https://github.com/frappe/hrms) | `GPL-3.0` | Python | 9.3k | Open Source HR and Payroll Software |
| [devag7/jantahr](https://github.com/devag7/jantahr) | `AGPL-3.0` | TypeScript | 1 | Open-source HR and payroll for India: PF, ESI, TDS, professional tax, labour codes and DPDP tools. Web... |
| [horilla-opensource/horilla](https://github.com/horilla/horilla-hr) | `LGPL-2.1` | Python | 1.6k | Horilla is a free and open source HR software. |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
