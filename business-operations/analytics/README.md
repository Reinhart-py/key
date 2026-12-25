# Privacy-First Web & Product Analytics

> **Domain**: Business Operations · **Path**: `business-operations/analytics/` · **Tags**: `analytics`, `umami`, `plausible`, `matomo`, `privacy`, `telemetry`

Self-hosted Google Analytics alternatives (Umami MIT vendored schema, Plausible, Matomo) with Docker Compose.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`configs/docker-compose.umami.yml`](./configs/docker-compose.umami.yml) - Self-hosted Umami + PostgreSQL Compose config (`MIT`)
- [`examples/umami-schema/`](./examples/umami-schema/) - Vendored Umami PostgreSQL/ClickHouse/Prisma schemas (`MIT`)

## When to Use What

| Platform | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Umami** | Next.js / PostgreSQL / ClickHouse | MIT | Lightweight, permissive privacy-first analytics |
| **Plausible** | Elixir / ClickHouse / PostgreSQL | AGPL-3.0 | High-throughput SaaS analytics |
| **Matomo** | PHP / MySQL | GPL-3.0 | Full-featured GA replacement with heatmaps & funnels |

## How It Works (Architecture)

```mermaid
flowchart LR
  Browser["Site Script (<2KB)"] -->|POST /api/send| Collector["Umami / Plausible"]
  Collector --> DB[("PostgreSQL / ClickHouse")]
```

## Dependencies & Prerequisites

- Docker & Docker Compose

## Setup & Quickstart

```bash
docker compose -f business-operations/analytics/configs/docker-compose.umami.yml up -d
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [umami-software/umami](https://github.com/umami-software/umami) | `MIT` | TypeScript | 41.0k | **Vendored** at [`examples/umami-schema/`](./examples/umami-schema/) - Umami is a privacy-first web and product analytics platform. Traffic, campaigns, behavior, conversions... |
| [plausible/analytics](https://github.com/plausible/analytics) | `AGPL-3.0` | Elixir | 30.2k | Open source, privacy-first web analytics. Lightweight, cookie-free Google Analytics alternative. Self-... |
| [matomo-org/matomo](https://github.com/matomo-org/matomo) | `GPL-3.0` | PHP | 22.1k | Empowering People Ethically 🚀 — Matomo is hiring! Join us → https://matomo.org/jobs Matomo is the lead... |
<!-- collection:start -->
## Collected Resources

5 resources from the source collection, 2 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Commerce analytics

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [PostHog/posthog](https://github.com/PostHog/posthog) | Product analytics, funnels, sessions, feature flags, experiments, and warehouse. | `MIT` | 41.8k | [`vendored/posthog`](vendored/posthog/) | **In this repo** |
| [metabase/metabase](https://github.com/metabase/metabase) | BI dashboards and SQL questions over commerce databases. | `AGPL-3.0 + Commercial` | 51.1k | - | Link only (licence) |
| [umami-software/umami](https://github.com/umami-software/umami) | Privacy-focused web analytics with funnels, events, and campaigns. | `MIT` | 41.0k | [`vendored/umami`](vendored/umami/) | **In this repo** |
| [matomo-org/matomo](https://github.com/matomo-org/matomo) | Full web analytics with ecommerce tracking, goals, and segmentation. | `GPL-3.0` | 22.1k | - | Link only (licence) |
| [plausible/analytics](https://github.com/plausible/analytics) | Privacy-friendly analytics with goals and ecommerce revenue tracking. | `AGPL-3.0` | 30.2k | - | Link only (licence) |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
