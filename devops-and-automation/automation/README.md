# Workflow Automation & Orchestration

> **Domain**: DevOps & Automation · **Path**: `devops-and-automation/automation/` · **Tags**: `automation`, `n8n`, `activepieces`, `windmill`, `huginn`, `workflows`, `webhooks`

Self-hosted workflow engines (n8n, Activepieces, Windmill, Huginn), Docker Compose stack, and webhook-to-CRM workflow blueprint.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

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
<!-- collection:start -->
## Collected Resources

36 resources from the source collection, 25 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Event-driven, serverless, and multi-tenant systems

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [temporalio/temporal](https://github.com/temporalio/temporal) | Durable workflow engine with Go, Java, TypeScript, Python, and .NET SDKs. Retries, timers, signals, and long-running processes. | `MIT` | 25.3k | [`vendored/temporal`](../../data-and-backend/architecture-patterns/vendored/temporal/) | **In this repo** |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | TypeScript workflow automation with hundreds of integrations, webhooks, queues, and a visual editor. | `Sustainable Use` | 215.4k | - | Link only (licence) |

### Real-time, API, and platform infrastructure

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [taskforcesh/bullmq](https://github.com/taskforcesh/bullmq) | Node.js and Redis job queue. Workers, retries, delayed and repeatable jobs, flows, rate limiting, and events. | `MIT` | 9.7k | [`vendored/bullmq`](../../data-and-backend/realtime-and-platform/vendored/bullmq/) | **In this repo** |

### Agent frameworks and orchestration

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [langgenius/dify](https://github.com/langgenius/dify) | Complete LLM application platform with visual workflows, agents, RAG, tools, observability, and API publishing. | `Apache-2.0 + extra conditions` | 163.7k | - | Link only (licence) |
| [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | Visual builder for agents and workflows with reusable components, APIs, and Python customization. | `MIT` | 157.5k | [`vendored/langflow`](../../ai-and-agents/ai-agents/vendored/langflow/) | **In this repo** |

### Browser and computer-use agents

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | LLM-driven browser automation with Playwright, structured actions, memory, and multi-step task execution. | `MIT` | 124.3k | [`vendored/browser-use`](../../ai-and-agents/browser-agents/vendored/browser-use/) | **In this repo** |
| [trycua/cua](https://github.com/trycua/cua) | Computer-use agents with cross-OS sandboxes, drivers, benchmarks, and training or evaluation infrastructure. | `MIT` | 37.0k | [`vendored/cua`](../../ai-and-agents/browser-agents/vendored/cua/) | **In this repo** |

### Protocols, permissions, and sandboxing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [humanlayer/humanlayer](https://github.com/humanlayer/humanlayer) | Platform for running coding agents with a daemon, API and web UI, where a person can approve tool calls. | `Apache-2.0` | 13.1k | [`vendored/humanlayer`](../../ai-and-agents/ai-agents/vendored/humanlayer/) | **In this repo** |

### Social media scheduling and publishing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [huginn/huginn](https://github.com/huginn/huginn) | Automation agents that monitor sites, send alerts, and connect APIs. | `MIT` | 50.9k | [`vendored/huginn`](../../business-operations/marketing-and-social/vendored/huginn/) | **In this repo** |

### Workflow automation platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [activepieces/activepieces](https://github.com/activepieces/activepieces) | No-code Zapier alternative with pieces (reusable nodes), AI steps and approvals. | `MIT` | 26.3k | [`vendored/activepieces`](vendored/activepieces/) | **In this repo** |
| [node-red/node-red](https://github.com/node-red/node-red) | Flow-based editor for event, IoT and API flows. | `Apache-2.0` | 24.0k | [`vendored/node-red`](vendored/node-red/) | **In this repo** |
| [windmill-labs/windmill](https://github.com/windmill-labs/windmill) | Scripts, workflows, internal apps and AI agents with a visual flow editor. | `AGPL-3.0 / Apache-2.0 / proprietary` | 19.2k | - | Link only (licence) |
| [kestra-io/kestra](https://github.com/kestra-io/kestra) | Declarative YAML orchestration for data, infrastructure and AI workflows, with event triggers. | `Apache-2.0` | 30.6k | [`vendored/kestra`](vendored/kestra/) | **In this repo** |
| [TracecatHQ/tracecat](https://github.com/TracecatHQ/tracecat) | Security and SOC automation workflows with AI agents. | `AGPL-3.0` | 4.0k | - | Link only (licence) |
| [camunda/camunda](https://github.com/camunda/camunda) | BPMN process engine with human tasks and approvals. | `No licence file` | 4.4k | - | Link only (licence) |
| [automatisch/automatisch](https://github.com/automatisch/automatisch) | Self-hosted Zapier alternative. | `AGPL-3.0 + Enterprise` | 14.1k | - | Link only (licence) |
| [triggerdotdev/trigger.dev](https://github.com/triggerdotdev/trigger.dev) | TypeScript background jobs and AI workflows, with managed cloud or self-hosting. | `Apache-2.0` | 17.0k | [`vendored/trigger.dev`](vendored/trigger.dev/) | **In this repo** |

### Durable execution and queues

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [inngest/inngest](https://github.com/inngest/inngest) | Event-driven durable functions with step retries, waitForEvent and sleep. TypeScript is the lead SDK; Python and Go are also available. | `SSPL-1.0` | 6.1k | - | Link only (licence) |
| [hatchet-dev/hatchet](https://github.com/hatchet-dev/hatchet) | Postgres-backed task queue with DAG workflows, a web UI and durable execution. | `MIT` | 8.5k | [`vendored/hatchet`](vendored/hatchet/) | **In this repo** |
| [restatedev/restate](https://github.com/restatedev/restate) | Durable execution runtime. | `BUSL-1.1` | 4.9k | - | Link only (licence) |
| [dbos-inc/dbos-transact-py](https://github.com/dbos-inc/dbos-transact-py) | Postgres-native durable workflows as a library. | `MIT` | 1.8k | [`vendored/dbos-transact-py`](vendored/dbos-transact-py/) | **In this repo** |
| [timgit/pg-boss](https://github.com/timgit/pg-boss) | Postgres job queue for Node.js. | `MIT` | 4.2k | [`vendored/pg-boss`](vendored/pg-boss/) | **In this repo** |
| [celery/celery](https://github.com/celery/celery) | Python distributed task queue with schedules and routing. | `BSD-3-Clause` | 29.4k | [`vendored/celery`](vendored/celery/) | **In this repo** |
| [rq/rq](https://github.com/rq/rq) | Simple Redis-backed Python job queue. | `BSD-2-Clause` | 10.7k | [`vendored/rq`](vendored/rq/) | **In this repo** |
| [hibiken/asynq](https://github.com/hibiken/asynq) | Go Redis task queue with a web UI. | `MIT` | 13.9k | [`vendored/asynq`](vendored/asynq/) | **In this repo** |
| [riverqueue/river](https://github.com/riverqueue/river) | Postgres job queue for Go with transactional enqueue. | `MPL-2.0` | 6.0k | - | Link only (licence) |
| [sidekiq/sidekiq](https://github.com/sidekiq/sidekiq) | Ruby background jobs on Redis. | `LGPL-3.0` | 13.6k | - | Link only (licence) |
| [Bogdanp/dramatiq](https://github.com/Bogdanp/dramatiq) | Python task processing, simpler than Celery. | `LGPL-3.0` | 5.3k | - | Link only (licence) |
| [temporalio/samples-python](https://github.com/temporalio/samples-python) | Reference workflows for sagas, schedules and human-in-the-loop. | `MIT` | 383 | [`vendored/samples-python`](vendored/samples-python/) | **In this repo** |

### Browser, desktop and computer-use automation

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [microsoft/playwright](https://github.com/microsoft/playwright) | Cross-browser automation with auto-wait, tracing and codegen. | `Apache-2.0` | 103.3k | [`vendored/playwright`](vendored/playwright/) | **In this repo** |
| [puppeteer/puppeteer](https://github.com/puppeteer/puppeteer) | Chrome and Firefox control. | `Apache-2.0` | 96.0k | [`vendored/puppeteer`](vendored/puppeteer/) | **In this repo** |
| [SeleniumHQ/selenium](https://github.com/SeleniumHQ/selenium) | WebDriver standard with multi-language bindings. | `Apache-2.0` | 34.7k | [`vendored/selenium`](vendored/selenium/) | **In this repo** |
| [robotframework/robotframework](https://github.com/robotframework/robotframework) | Keyword-driven RPA and test automation. | `Apache-2.0` | 12.0k | [`vendored/robotframework`](vendored/robotframework/) | **In this repo** |
| [OpenAdaptAI/OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt) | Records desktop workflows and replays them with AI. | `MIT` | 2.0k | [`vendored/OpenAdapt`](vendored/OpenAdapt/) | **In this repo** |

### Approvals and cron

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [go-co-op/gocron](https://github.com/go-co-op/gocron) | Go job scheduler. Also consider netflix/conductor for JSON-defined workflows. | `MIT` | 7.2k | [`vendored/gocron`](vendored/gocron/) | **In this repo** |
| [Netflix/conductor](https://github.com/Netflix/conductor) | Conductor is a microservices orchestration engine. | `Apache-2.0` | 12.7k | [`vendored/conductor`](vendored/conductor/) | **In this repo**; archived upstream |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
