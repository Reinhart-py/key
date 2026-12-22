# Workflow Automation & Orchestration

> **Domain**: DevOps & Automation · **Path**: `devops-and-automation/automation/` · **Tags**: `automation`, `n8n`, `activepieces`, `windmill`, `huginn`, `workflows`, `webhooks`

Self-hosted workflow engines (n8n, Activepieces, Windmill, Huginn), Docker Compose stack, and webhook-to-CRM workflow blueprint.

## What This Category Contains

- [`configs/docker-compose.automation.yml`](./configs/docker-compose.automation.yml) - Self-hosted Activepieces + PostgreSQL + Valkey Compose stack
- [`workflows/webhook-to-crm-blueprint.json`](./workflows/webhook-to-crm-blueprint.json) - Webhook -> Deduplicate -> CRM Upsert -> WhatsApp Template blueprint

## When to Use What

| Platform | License | Best For |
| :--- | :--- | :--- |
| **Activepieces** | MIT (core) / EE | Extensible TypeScript SaaS/embedded workflow automation |
| **n8n** | Sustainable Use License | Rich visual integrations & AI nodes for internal automation |
| **Windmill** | AGPL-3.0 / Apache-2.0 | Code-first scripts turned into internal tools, webhooks & DAGs |
| **Huginn** | MIT | Lightweight personal event/scraper agents |

## How It Works (Architecture)

```mermaid
flowchart LR
  Trigger["Webhook / Cron / App Event"] --> Engine["Activepieces / n8n / Windmill"]
  Engine --> Transform["Validate & Enrich"]
  Transform --> CRM["Upsert CRM"]
  Transform --> Msg["Send WhatsApp / Email / Slack"]
```

## Dependencies & Prerequisites

- Docker & Docker Compose

## Setup & Quickstart

```bash
docker compose -f devops-and-automation/automation/configs/docker-compose.automation.yml up -d
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | `Sustainable Use License` | TypeScript | 214.9k | Fair-code workflow automation platform with native AI capabilities. Combine visual building with custo... |
| [activepieces/activepieces](https://github.com/activepieces/activepieces) | `MIT (Core) / EE License` | TypeScript | 26.2k | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI agents) • AI Automation / AI Agen... |
| [windmill-labs/windmill](https://github.com/windmill-labs/windmill) | `AGPL-3.0 / Apache-2.0` | Rust | 19.2k | Code-first platform for workflows, apps and AI agents, on the fastest self-hostable orchestrator (benc... |
| [huginn/huginn](https://github.com/huginn/huginn) | `MIT` | Ruby | 50.9k | Create agents that monitor and act on your behalf.  Your agents are standing by! |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
