# Multi-Tenant SaaS Starters & Reference Apps

> **Domain**: SaaS & Billing · **Path**: `saas-and-billing/saas/` · **Tags**: `saas`, `multi-tenant`, `nextjs`, `django`, `better-auth`, `prisma`, `calcom`

Complete MIT Next.js SaaS Starter Kit (Better Auth, Stripe, Prisma, Tailwind) plus Django/React & Cal.com references.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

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
<!-- collection:start -->
## Collected Resources

19 resources from the source collection, 13 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Full-stack and SaaS foundations

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [wasp-lang/open-saas](https://github.com/wasp-lang/open-saas) | Wasp, React, Node.js, Prisma, PostgreSQL. Stripe billing, admin dashboard, analytics, background jobs, file uploads, email, OpenAI integration, and deployment configs. | `MIT` | 16.6k | [`vendored/open-saas`](vendored/open-saas/) | **In this repo** |
| [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template) | FastAPI, React, SQLModel, PostgreSQL, Vite, Tailwind, shadcn/ui, Docker Compose. Excellent typed API/client generation and authentication example. | `MIT` | 46.5k | [`vendored/full-stack-fastapi-template`](vendored/full-stack-fastapi-template/) | **In this repo** |
| [t3-oss/create-t3-app](https://github.com/t3-oss/create-t3-app) | Next.js, TypeScript, tRPC, Tailwind, Prisma, NextAuth. The canonical end-to-end typed Next.js architecture. | `MIT` | 29.3k | [`vendored/create-t3-app`](vendored/create-t3-app/) | **In this repo** |
| [epicweb-dev/epic-stack](https://github.com/epicweb-dev/epic-stack) | Remix, React, Prisma, SQLite by default. Authentication, permissions, caching, background jobs, testing, error handling, and deployment guidance. | `MIT` | 5.6k | [`vendored/epic-stack`](vendored/epic-stack/) | **In this repo** |
| [vercel/next-forge](https://github.com/vercel/next-forge) | Turborepo and Next.js monorepo with authentication, payments, documentation, blog, email, analytics, and observability. | `MIT` | 7.8k | [`vendored/next-forge`](vendored/next-forge/) | **In this repo** |
| [ixartz/SaaS-Boilerplate](https://github.com/ixartz/SaaS-Boilerplate) | Next.js, Auth.js, Stripe, Drizzle ORM, Tailwind, internationalization, multi-tenancy, blog, logging, and testing. | `MIT` | 7.5k | [`vendored/SaaS-Boilerplate`](vendored/SaaS-Boilerplate/) | **In this repo** |
| [ixartz/Next-js-Boilerplate](https://github.com/ixartz/Next-js-Boilerplate) | Next.js, TypeScript, Tailwind, Auth.js, i18n, Storybook, Sentry, Vitest, Playwright, and strict linting. | `MIT` | 13.1k | [`vendored/Next-js-Boilerplate`](vendored/Next-js-Boilerplate/) | **In this repo** |
| [Kiranism/next-shadcn-dashboard-starter](https://github.com/Kiranism/next-shadcn-dashboard-starter) | Next.js 16, React 19, shadcn/ui, Tailwind v4. Production-ready tables, forms, authentication, and billing screens. | `MIT` | 7.4k | [`vendored/next-shadcn-dashboard-starter`](vendored/next-shadcn-dashboard-starter/) | **In this repo** |
| [calcom/cal.diy](https://github.com/calcom/cal.diy) | Next.js, tRPC, Prisma, PostgreSQL. Scheduling, bookings, teams, payments, public APIs, and webhooks at production scale. | `MIT` | 51.1k | [`vendored/cal.diy`](vendored/cal.diy/) | **In this repo**; listed as `calcom/cal.com` |
| [midday-ai/midday](https://github.com/midday-ai/midday) | Next.js, Supabase, Drizzle, background jobs, AI features. A real commercial finance product rather than a demo template. | `AGPL-3.0` | 15.2k | - | Link only (licence) |

### Production applications worth studying

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [medusajs/medusa](https://github.com/medusajs/medusa) | Node.js and TypeScript headless commerce. Modular commerce modules, workflows, admin API, store API, events, and plugin architecture. | `MIT + Enterprise` | 37.9k | - | Link only (licence) |
| [saleor/saleor](https://github.com/saleor/saleor) | Python, Django, GraphQL. Multi-channel commerce, checkout, promotions, permissions, dashboard, and webhooks. | `BSD-3-Clause` | 23.7k | [`vendored/saleor`](vendored/saleor/) | **In this repo** |
| [bagisto/bagisto](https://github.com/bagisto/bagisto) | Laravel shop with multi-store, inventory, taxes, REST and GraphQL APIs. The multi-vendor marketplace is a separate product. | `MIT` | 28.6k | [`vendored/bagisto`](vendored/bagisto/) | **In this repo** |
| [directus/directus](https://github.com/directus/directus) | Node.js and TypeScript data platform over SQL databases. REST and GraphQL APIs, granular permissions, Flows automation, and a Vue admin app. | `MSCL-1.0-GPL` | 39.4k | - | Link only (licence) |
| [payloadcms/payload](https://github.com/payloadcms/payload) | TypeScript headless CMS with native Next.js support. REST and GraphQL, authentication, uploads, localization, access control, and hooks. | `MIT` | 46.4k | [`vendored/payload`](vendored/payload/) | **In this repo** |
| [outline/outline](https://github.com/outline/outline) | Node.js, React, PostgreSQL, Redis. Team wiki with real-time collaboration, search, SSO, permissions, and API access. | `BUSL-1.1` | 41.7k | - | Link only (licence) |
| [makeplane/plane](https://github.com/makeplane/plane) | Django, Python, React. Project tracking, cycles, modules, issues, REST API, webhooks, and self-hosting. | `AGPL-3.0` | 64.7k | - | Link only (licence) |
| [documenso/documenso](https://github.com/documenso/documenso) | Next.js, Prisma, PostgreSQL. E-signatures, teams, templates, API, webhooks, and self-hosting. | `AGPL-3.0` | 16.2k | - | Link only (licence) |
| [refinedev/refine](https://github.com/refinedev/refine) | React meta-framework for admin and internal tools. Connectors for REST, GraphQL, Supabase, Strapi, and more; authentication, access control, and i18n. | `MIT` | 36.2k | [`vendored/refine`](vendored/refine/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
