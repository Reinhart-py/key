# Multi-Tenant SaaS Starters & Reference Apps

> **Domain**: SaaS & Billing · **Path**: `saas-and-billing/saas/` · **Tags**: `saas`, `multi-tenant`, `nextjs`, `django`, `better-auth`, `prisma`, `calcom`

Complete MIT Next.js SaaS Starter Kit (Better Auth, Stripe, Prisma, Tailwind) plus Django/React & Cal.com references.

## What This Category Contains

- [`examples/nextjs-saas-starter-kit/`](./examples/nextjs-saas-starter-kit/) - Complete Next.js SaaS Starter Kit (`MIT`)

## When to Use What

| Starter / Reference | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Next.js SaaS Starter Kit** | Next.js, Better Auth, Stripe, Prisma, Tailwind | MIT | Launching a TypeScript SaaS on day one |
| **SaaS Boilerplate (Apptension)** | React, Django, AWS | MIT | Python/Django + React SaaS with teams & plans |
| **Cal.com** | Next.js, Prisma, tRPC | MIT (core) | Studying large-scale multi-tenant orgs & scheduling |

## How It Works (Architecture)

```mermaid
flowchart TB
  UI["Next.js App Router + Tailwind"] --> Auth["Better Auth (Users + Orgs)"]
  UI --> Billing["Stripe / Razorpay Checkout"]
  Auth & Billing --> ORM["Prisma / Drizzle -> PostgreSQL"]
```

## Dependencies & Prerequisites

- Node.js 20+
- PostgreSQL
- Stripe test keys

## Setup & Quickstart

```bash
cd saas-and-billing/saas/examples/nextjs-saas-starter-kit
npm install
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [openstarterkit/nextjs-saas-starter-kit](https://github.com/openstarterkit/nextjs-saas-starter-kit) | `MIT` | TypeScript | 30 | **Vendored** at [`examples/nextjs-saas-starter-kit/`](./examples/nextjs-saas-starter-kit/) - ⚙️ Open source Next.js SaaS boilerplate and starter kit: Better Auth, Stripe, Prisma, Tailwind, TypeSc... |
| [apptension/saas-boilerplate](https://github.com/apptension/saas-boilerplate) | `MIT` | TypeScript | 3.0k | SaaS Boilerplate - Open Source and free SaaS stack that lets you build SaaS products faster in React, ... |
| [calcom/cal.com](https://github.com/calcom/cal.diy) | `MIT` | TypeScript | 51.0k | Scheduling infrastructure for absolutely everyone. |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
