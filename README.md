# key - Universal Developer Resource Library

I got tired of hunting through old bookmarks, dead repos, and random blog posts every time
I needed to build something new - a WhatsApp bot, a payment webhook, an admin dashboard,
an auth setup, a Docker file, or a database schema.

So I put the best open-source building blocks in **one clean folder**.
Working code where the license lets us copy it. Clear guides, SQL schemas, and Docker
setups where it doesn't. Every repo is checked for its real license before anything gets added.

If you're **building an app**: pick a folder, grab the working example, and start shipping.
If you're using an **AI coding agent**: point it at [`AGENTS.md`](./AGENTS.md) and
[`BEST-PARTS.md`](./BEST-PARTS.md) so it reuses real code instead of writing it from scratch.

---

> **Building something? Start with [BEST-PARTS.md](./BEST-PARTS.md).** It names the exact file and function to reuse for each task, based on reading the code of each project. AI agents: read [AGENTS.md](./AGENTS.md).

## What you get

- **59 organized categories** across 10 everyday domains - messaging, payments, CRM/ERP, auth, databases, SaaS, UI, DevOps, AI, and business ops
- **955 checked GitHub repos** - every repo audited for its real license, language, stars, and status ([`CATALOG.md`](./CATALOG.md))
- **668 local packages** copied with their original `LICENSE` and `ATTRIBUTION.md` ([`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md))
- **5,739+ searchable self-hosted apps** offline via `python awesome-indexes/scripts/search_apps.py <word>`
- **Drop-in database schemas** for CRM, ERP, HR & India payroll, WMS, India GST POS, billing, project management, LMS, helpdesk, and booking
- **Ready Docker Compose & config files** - Mailpit, PostgreSQL + Valkey + ClickHouse, SeaweedFS, Paperless-ngx, Umami, Ollama, Caddyfile, multi-stage Dockerfiles, and GitHub Actions workflows
- **Working payment & webhook verifiers** - tested TypeScript HMAC helpers for Meta/WhatsApp, Razorpay, and Stripe
- **1,290+ MIT SVG icons** (Heroicons) and **8 admin dashboard templates** ready to drop into your frontend
- **Strict license rules** - copyleft (`GPL`, `AGPL`, `LGPL`), source-available (`BSL`, `SSPL`, `FSL`), and unlicensed repos are **linked only**, never copied
- **AI agent friendly** - clean paths, Mermaid diagrams, and a machine-readable [`CATALOG.json`](./CATALOG.json)

---

## Quick start

You don't need to install anything just to browse. For the helper scripts, you only need Python 3.10+.

```bash
# Find the exact file and function to reuse for a task
python scripts/find.py --code verify razorpay webhook

# Search 5,739+ self-hosted apps offline
python awesome-indexes/scripts/search_apps.py invoice --license MIT

# Check that all links, licenses, and catalog entries are healthy
python scripts/validate_repo.py
```

> **Using an AI coding agent?** Tell it to read [`AGENTS.md`](./AGENTS.md) and [`BEST-PARTS.md`](./BEST-PARTS.md) first.
> It will reuse proven code from this warehouse instead of writing boilerplate from scratch.

---
<!-- collection:start -->
## Department index

| Department | Categories | Repos with local code |
| :-- | :-- | --: |
| **[Messaging & Social Platforms](./messaging/README.md)** | [discord](./messaging/discord/README.md), [email](./messaging/email/README.md), [facebook](./messaging/facebook/README.md), [instagram](./messaging/instagram/README.md), [meta](./messaging/meta/README.md), [sms-telephony](./messaging/sms-telephony/README.md), [telegram](./messaging/telegram/README.md), [whatsapp](./messaging/whatsapp/README.md) | 37 |
| **[Commerce & Business Apps](./commerce/README.md)** | [crm](./commerce/crm/README.md), [ecommerce](./commerce/ecommerce/README.md), [erp](./commerce/erp/README.md), [hr-and-payroll](./commerce/hr-and-payroll/README.md), [inventory-and-wms](./commerce/inventory-and-wms/README.md), [payment-gateways](./commerce/payment-gateways/README.md), [pos-and-billing](./commerce/pos-and-billing/README.md) | 47 |
| **[Business Operations](./business-operations/README.md)** | [analytics](./business-operations/analytics/README.md), [booking](./business-operations/booking/README.md), [document-management](./business-operations/document-management/README.md), [helpdesk](./business-operations/helpdesk/README.md), [lms](./business-operations/lms/README.md), [marketing-and-social](./business-operations/marketing-and-social/README.md), [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md), [project-management](./business-operations/project-management/README.md) | 11 |
| **[Identity & Security](./identity-and-security/README.md)** | [authentication](./identity-and-security/authentication/README.md), [security](./identity-and-security/security/README.md) | 41 |
| **[Data & Backend](./data-and-backend/README.md)** | [apis](./data-and-backend/apis/README.md), [architecture-patterns](./data-and-backend/architecture-patterns/README.md), [backend](./data-and-backend/backend/README.md), [data-pipelines](./data-and-backend/data-pipelines/README.md), [databases](./data-and-backend/databases/README.md), [documentation](./data-and-backend/documentation/README.md), [integrations](./data-and-backend/integrations/README.md), [realtime-and-platform](./data-and-backend/realtime-and-platform/README.md), [search-and-vector](./data-and-backend/search-and-vector/README.md), [webhooks](./data-and-backend/webhooks/README.md) | 140 |
| **[SaaS & Billing](./saas-and-billing/README.md)** | [billing](./saas-and-billing/billing/README.md), [ledgers-and-accounting](./saas-and-billing/ledgers-and-accounting/README.md), [saas](./saas-and-billing/saas/README.md) | 22 |
| **[Frontend & Mobile](./frontend-and-mobile/README.md)** | [admin-dashboards](./frontend-and-mobile/admin-dashboards/README.md), [desktop-apps](./frontend-and-mobile/desktop-apps/README.md), [frontend](./frontend-and-mobile/frontend/README.md), [mobile-apps](./frontend-and-mobile/mobile-apps/README.md), [motion-and-visuals](./frontend-and-mobile/motion-and-visuals/README.md), [svg-icons](./frontend-and-mobile/svg-icons/README.md), [ui-components](./frontend-and-mobile/ui-components/README.md) | 124 |
| **[DevOps & Automation](./devops-and-automation/README.md)** | [automation](./devops-and-automation/automation/README.md), [code-quality](./devops-and-automation/code-quality/README.md), [deployment](./devops-and-automation/deployment/README.md), [monitoring](./devops-and-automation/monitoring/README.md), [testing](./devops-and-automation/testing/README.md) | 93 |
| **[AI, Voice & Chatbots](./ai-and-agents/README.md)** | [ai-agents](./ai-and-agents/ai-agents/README.md), [browser-agents](./ai-and-agents/browser-agents/README.md), [chatbots](./ai-and-agents/chatbots/README.md), [coding-agents](./ai-and-agents/coding-agents/README.md), [mcp](./ai-and-agents/mcp/README.md), [memory-and-evals](./ai-and-agents/memory-and-evals/README.md), [speech-models](./ai-and-agents/speech-models/README.md), [voice-agents](./ai-and-agents/voice-agents/README.md) | 114 |
| **[Awesome Indexes](./awesome-indexes/README.md)** | Offline search over 5,739+ self-hosted apps | 2 |

## Folder structure

```text
<department>/README.md                    department index
<department>/<category>/README.md         selection guide, diagram, resource tables
<department>/<category>/examples|vendored upstream code, each with LICENSE and ATTRIBUTION.md
<department>/<category>/configs|schemas   ready-made configs and database schemas
collection/                               what was collected, what was not, and why
CATALOG.json / CATALOG.md                 master index for machines / for people
scripts/                                  audit, fetch, build and validation tools
```

## Integration guides

| Task | Guide |
| :-- | :-- |
| Connect SaaS APIs with OAuth and per-tenant tokens | [integrations](./data-and-backend/integrations/README.md) |
| Receive and verify webhooks | [webhooks](./data-and-backend/webhooks/README.md) |
| Take payments | [payment-gateways](./commerce/payment-gateways/README.md) |
| Send WhatsApp messages | [whatsapp](./messaging/whatsapp/README.md) |
| Give an AI agent tools through MCP | [mcp](./ai-and-agents/mcp/README.md) |
| Build a voice agent | [voice-agents](./ai-and-agents/voice-agents/README.md) |
| Add login and access control | [authentication](./identity-and-security/authentication/README.md) |
| Add search or RAG | [search-and-vector](./data-and-backend/search-and-vector/README.md) |

## Find and reuse code

```bash
# Search the master index: words, then optional filters
python scripts/find.py queue postgres --local
python scripts/find.py --category ai-and-agents/mcp --license MIT

# On Windows, allow long paths when you clone
git clone -c core.longpaths=true https://github.com/Reinhart-py/key.git
```

1. Find a package, then open its `README.md` and `ATTRIBUTION.md`.
2. Copy what you need, and keep its `LICENSE` file with it.
3. For the full project, clone upstream at the pinned commit.

Local copies are selections of upstream code. They have not been built or security-reviewed here. See [collection status](./collection/README.md).
<!-- collection:end -->


## Browse by domain

| Domain | Folders | Good for |
| :-- | :-- | :-- |
| **Awesome Indexes** | [`awesome-indexes/`](./awesome-indexes/README.md) | Finding open-source tools across 5,739+ apps |
| **Messaging & Social** | [`messaging/`](./messaging/whatsapp/README.md) | WhatsApp, Meta, Facebook, Instagram, Telegram, Discord, Email, SMS |
| **Commerce & Business** | [`commerce/`](./commerce/payment-gateways/README.md) | Stripe, Razorpay, E-commerce, CRM, ERP, HR & Payroll, WMS, India GST POS |
| **Business Operations** | [`business-operations/`](./business-operations/project-management/README.md) | Project management, LMS, docs, PDF & e-sign, helpdesk, marketing, analytics, booking |
| **Identity & Security** | [`identity-and-security/`](./identity-and-security/authentication/README.md) | Auth, SSO, RBAC/ReBAC, secret scanning, security checks |
| **Data & Backend** | [`data-and-backend/`](./data-and-backend/databases/README.md) | Databases, FastAPI, Hono, REST/GraphQL, webhooks, OpenAPI docs |
| **SaaS & Billing** | [`saas-and-billing/`](./saas-and-billing/saas/README.md) | Multi-tenant SaaS starters, subscriptions, usage metering |
| **Frontend & Mobile** | [`frontend-and-mobile/`](./frontend-and-mobile/frontend/README.md) | Next.js, Tailwind, UI tables, 8 admin dashboards, Heroicons, PWA/S3 |
| **DevOps & Automation** | [`devops-and-automation/`](./devops-and-automation/deployment/README.md) | Docker, Caddy, GitHub Actions, testing, load tests, workflows |
| **AI, Voice & Chatbots** | [`ai-and-agents/`](./ai-and-agents/ai-agents/README.md) | AI agents, MCP servers, Ollama, LiveKit/Pipecat voice agents, Rasa |

---

## All categories

### Discovery

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **Awesome Indexes & Machine-Readable Discovery** | `scripts/search_apps.py`, `vendored/awesome/`, `vendored/awesome-self-hosted-apps/` | [awesome-indexes](./awesome-indexes/README.md) |

### Messaging & Social Platforms

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **WhatsApp Business & Cloud API** | `examples/jaspers-market/`, `examples/pywa-examples/`, `examples/whatsapp-api-js/` | [messaging/whatsapp](./messaging/whatsapp/README.md) |
| **Meta Platform & Graph Webhooks** | `examples/facebook-go-sdk/` | [messaging/meta](./messaging/meta/README.md) |
| **Facebook Graph API & Page Integrations** | `examples/facebook-sdk-python/`, `examples/lead-ads-webhook-sample/`, `examples/meta-lead-ads-sync/` | [messaging/facebook](./messaging/facebook/README.md) |
| **Instagram Platform & Messaging** | `examples/instagram-php-sdk/` | [messaging/instagram](./messaging/instagram/README.md) |
| **Telegram Bots & Mini Apps** | `examples/aiogram-examples/`, `examples/telegraf-examples/` | [messaging/telegram](./messaging/telegram/README.md) |
| **Discord Bots & Slash Commands** | `examples/discord-py-examples/`, `examples/discordgo-examples/` | [messaging/discord](./messaging/discord/README.md) |
| **Transactional Email, Templates & Local Testing** | `configs/docker-compose.mailpit.yml`, `examples/react-email-templates/`, `examples/nodemailer-examples/` | [messaging/email](./messaging/email/README.md) |
| **SMS & Voice Telephony** | `examples/twilio-examples/` | [messaging/sms-telephony](./messaging/sms-telephony/README.md) |

### Commerce & Business Apps

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **Payment Gateways & Webhook Verification** | `examples/webhook-verification.ts`, `examples/razorpay-node/`, `examples/razorpay-python/` | [commerce/payment-gateways](./commerce/payment-gateways/README.md) |
| **Headless Commerce & Storefronts** | `examples/nextjs-commerce/` | [commerce/ecommerce](./commerce/ecommerce/README.md) |
| **Customer Relationship Management (CRM)** | `examples/atomic-crm/`, `schemas/crm-core.sql` | [commerce/crm](./commerce/crm/README.md) |
| **Enterprise Resource Planning (ERP) & Accounting Engines** | `schemas/erp-core.sql`, `examples/aureuserp/` | [commerce/erp](./commerce/erp/README.md) |
| **HRMS & India Payroll (PF, ESI, TDS, Leave)** | `schemas/hr-payroll-india.sql` | [commerce/hr-and-payroll](./commerce/hr-and-payroll/README.md) |
| **Inventory Control & Warehouse Management (WMS)** | `schemas/wms-core.sql` | [commerce/inventory-and-wms](./commerce/inventory-and-wms/README.md) |
| **Point of Sale (POS) & India GST Billing** | `schemas/india-gst-pos.sql` | [commerce/pos-and-billing](./commerce/pos-and-billing/README.md) |

### Identity & Security

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **Authentication, SSO & Fine-Grained Authorization** | `examples/casbin-models/`, `examples/ory-kratos-quickstart/`, `examples/openfga-models/` | [identity-and-security/authentication](./identity-and-security/authentication/README.md) |
| **Application & Supply-Chain Security** | `configs/gitleaks-default/` | [identity-and-security/security](./identity-and-security/security/README.md) |

### Data & Backend

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **Databases, ORMs & Backend-as-a-Service** | `configs/docker-compose.data-stack.yml`, `configs/supabase-docker/` | [data-and-backend/databases](./data-and-backend/databases/README.md) |
| **REST & Web Backend Frameworks** | `examples/fastapi-starter/main.py`, `examples/hono-examples/` | [data-and-backend/backend](./data-and-backend/backend/README.md) |
| **REST & GraphQL API Design** | `schemas/rest-api-standards.openapi.yaml` | [data-and-backend/apis](./data-and-backend/apis/README.md) |
| **Reliable Webhooks & Event Delivery** | `examples/standard-webhooks/` | [data-and-backend/webhooks](./data-and-backend/webhooks/README.md) |
| **API Specifications & Developer Documentation** | `examples/openapi-3.1/` | [data-and-backend/documentation](./data-and-backend/documentation/README.md) |
| **Architecture Patterns** | 11 packages in `vendored/` | [data-and-backend/architecture-patterns](./data-and-backend/architecture-patterns/README.md) |
| **Realtime & Platform Infrastructure** | 6 packages in `vendored/` | [data-and-backend/realtime-and-platform](./data-and-backend/realtime-and-platform/README.md) |
| **SaaS Integrations & Connectors** | 16 packages in `vendored/` | [data-and-backend/integrations](./data-and-backend/integrations/README.md) |
| **Data Pipelines & ETL** | 10 packages in `vendored/` | [data-and-backend/data-pipelines](./data-and-backend/data-pipelines/README.md) |
| **Search Engines & Vector Databases** | 7 packages in `vendored/` | [data-and-backend/search-and-vector](./data-and-backend/search-and-vector/README.md) |

### SaaS & Billing

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **Multi-Tenant SaaS Starters & Reference Apps** | `examples/nextjs-saas-starter-kit/` | [saas-and-billing/saas](./saas-and-billing/saas/README.md) |
| **Subscription & Usage-Based Billing** | `schemas/subscription-metering.sql` | [saas-and-billing/billing](./saas-and-billing/billing/README.md) |
| **Ledgers & Accounting** | 3 packages in `vendored/` | [saas-and-billing/ledgers-and-accounting](./saas-and-billing/ledgers-and-accounting/README.md) |

### Frontend & Mobile

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **Frontend Frameworks, Animations & Templates** | `configs/nextjs-tailwind-layout.tsx` | [frontend-and-mobile/frontend](./frontend-and-mobile/frontend/README.md) |
| **UI Component Systems, Charts & Data Tables** | `examples/tanstack-table-examples/` | [frontend-and-mobile/ui-components](./frontend-and-mobile/ui-components/README.md) |
| **Admin Dashboards & Back-Office Templates** | `examples/coreui-react-admin/`, `examples/shadcn-dashboard/`, `examples/tremor-dashboard/` | [frontend-and-mobile/admin-dashboards](./frontend-and-mobile/admin-dashboards/README.md) |
| **SVG Icons & Icon Libraries** | `vendored/heroicons/` | [frontend-and-mobile/svg-icons](./frontend-and-mobile/svg-icons/README.md) |
| **Mobile Apps, PWA, File Uploads & Object Storage** | `configs/docker-compose.seaweedfs.yml`, `examples/pwa-service-worker.js` | [frontend-and-mobile/mobile-apps](./frontend-and-mobile/mobile-apps/README.md) |
| **Desktop Applications** | 13 packages in `vendored/` | [frontend-and-mobile/desktop-apps](./frontend-and-mobile/desktop-apps/README.md) |
| **Animation, Diagrams & Visual Assets** | 26 packages in `vendored/` | [frontend-and-mobile/motion-and-visuals](./frontend-and-mobile/motion-and-visuals/README.md) |

### DevOps & Automation

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **Deployment, Containers, CI/CD & Reverse Proxies** | `workflows/github-starter-workflows/`, `configs/Caddyfile`, `configs/Dockerfile.node-multistage` | [devops-and-automation/deployment](./devops-and-automation/deployment/README.md) |
| **Unit, Integration, E2E & Load Testing** | `examples/vitest-examples/`, `examples/locust-examples/` | [devops-and-automation/testing](./devops-and-automation/testing/README.md) |
| **Workflow Automation & Orchestration** | `configs/docker-compose.automation.yml`, `workflows/webhook-to-crm-blueprint.json` | [devops-and-automation/automation](./devops-and-automation/automation/README.md) |
| **Monitoring, Incidents & Backups** | 8 packages in `vendored/` | [devops-and-automation/monitoring](./devops-and-automation/monitoring/README.md) |
| **Code Quality & Review** | 7 packages in `vendored/` | [devops-and-automation/code-quality](./devops-and-automation/code-quality/README.md) |

### AI, Voice & Chatbots

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **AI Agents, LLM Frameworks, MCP & Local Serving** | `examples/mcp-reference-servers/`, `examples/vercel-ai-tool-agent.ts`, `configs/docker-compose.ollama.yml` | [ai-and-agents/ai-agents](./ai-and-agents/ai-agents/README.md) |
| **Real-Time Voice Agents** | `examples/livekit-agents-examples/`, `examples/pipecat-quickstart/` | [ai-and-agents/voice-agents](./ai-and-agents/voice-agents/README.md) |
| **Chatbots & Customer Support Platforms** | `examples/rasa-examples/` | [ai-and-agents/chatbots](./ai-and-agents/chatbots/README.md) |
| **Coding Agents** | 9 packages in `vendored/` | [ai-and-agents/coding-agents](./ai-and-agents/coding-agents/README.md) |
| **Browser & Computer-Use Agents** | 4 packages in `vendored/` | [ai-and-agents/browser-agents](./ai-and-agents/browser-agents/README.md) |
| **Agent Memory, Evaluation & Tracing** | 8 packages in `vendored/` | [ai-and-agents/memory-and-evals](./ai-and-agents/memory-and-evals/README.md) |
| **Speech Models (ASR, TTS, S2S)** | 13 packages in `vendored/` | [ai-and-agents/speech-models](./ai-and-agents/speech-models/README.md) |
| **MCP Servers, SDKs & Gateways** | 39 packages in `vendored/` | [ai-and-agents/mcp](./ai-and-agents/mcp/README.md) |

### Business Operations

| Category | Included locally | Guide |
| :-- | :-- | :-- |
| **Project & Agile Task Management** | `schemas/pm-core.sql` | [business-operations/project-management](./business-operations/project-management/README.md) |
| **Learning Management Systems (LMS)** | `schemas/lms-core.sql` | [business-operations/lms](./business-operations/lms/README.md) |
| **Document Management & Archiving (DMS)** | `configs/docker-compose.paperless.yml` | [business-operations/document-management](./business-operations/document-management/README.md) |
| **PDF Generation, Invoices & E-Signature** | `examples/pdfme/`, `examples/pdfkit-examples/` | [business-operations/pdf-and-esignature](./business-operations/pdf-and-esignature/README.md) |
| **Customer Helpdesk, Ticketing & SLA** | `schemas/helpdesk-core.sql` | [business-operations/helpdesk](./business-operations/helpdesk/README.md) |
| **Marketing Automation, Newsletters & Social Scheduling** | `configs/docker-compose.marketing-infra.yml` | [business-operations/marketing-and-social](./business-operations/marketing-and-social/README.md) |
| **Privacy-First Web & Product Analytics** | `configs/docker-compose.umami.yml`, `examples/umami-schema/` | [business-operations/analytics](./business-operations/analytics/README.md) |
| **Appointment & Service Scheduling** | `schemas/booking-core.sql` | [business-operations/booking](./business-operations/booking/README.md) |

---

## Ready-made stack ideas

Not sure what to pair together? Here are three practical stacks you can build straight from this repo:

| Goal | Recommended stack |
| :-- | :-- |
| **Indian SaaS / Marketplace** | [Next.js Commerce](./commerce/ecommerce/examples/nextjs-commerce/) + [Razorpay & Webhook Verifier](./commerce/payment-gateways/README.md) + [CRM/ERP schemas](./commerce/crm/schemas/crm-core.sql) + [WhatsApp Cloud API](./messaging/whatsapp/examples/jaspers-market/) + [Mailpit / Resend](./messaging/email/README.md) |
| **B2B Multi-Tenant SaaS** | [Next.js SaaS Starter Kit](./saas-and-billing/saas/examples/nextjs-saas-starter-kit/) + [Casbin](./identity-and-security/authentication/examples/casbin-models/) / [OpenFGA](./identity-and-security/authentication/README.md) + [Subscription & Metering SQL](./saas-and-billing/billing/schemas/subscription-metering.sql) + [Standard Webhooks](./data-and-backend/webhooks/examples/standard-webhooks/) |
| **AI & Voice Agent App** | [MCP Reference Servers](./ai-and-agents/ai-agents/examples/mcp-reference-servers/) + [Vercel AI Tool Agent](./ai-and-agents/ai-agents/examples/vercel-ai-tool-agent.ts) + [Ollama Docker Compose](./ai-and-agents/ai-agents/configs/docker-compose.ollama.yml) + [LiveKit Agents](./ai-and-agents/voice-agents/examples/livekit-agents-examples/) / [Pipecat](./ai-and-agents/voice-agents/examples/pipecat-quickstart/) |

---

## How the folder stays clean

| Script | What it does |
| :-- | :-- |
| `scripts/audit_repos.py` & `scripts/audit_repos_batch2.py` | Checks every upstream repo's license, size, language, and stars via the GitHub API |
| `scripts/build_docs_and_catalog.py` | Rebuilds all category READMEs, `CATALOG.json`, `CATALOG.md`, `THIRD_PARTY_LICENSES.md`, and this README |
| `scripts/validate_repo.py` | Checks for broken links, duplicate entries, missing `LICENSE` / `ATTRIBUTION.md`, and disallowed vendored licenses |

---

## Quick tag finder

- **`accounting`**: [erp](./commerce/erp/README.md)
- **`activepieces`**: [automation](./devops-and-automation/automation/README.md)
- **`admin-dashboard`**: [admin-dashboards](./frontend-and-mobile/admin-dashboards/README.md)
- **`adminlte`**: [admin-dashboards](./frontend-and-mobile/admin-dashboards/README.md)
- **`agile`**: [project-management](./business-operations/project-management/README.md)
- **`ai-agents`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`aiogram`**: [telegram](./messaging/telegram/README.md)
- **`analytics`**: [analytics](./business-operations/analytics/README.md)
- **`ant-design-pro`**: [admin-dashboards](./frontend-and-mobile/admin-dashboards/README.md)
- **`apollo`**: [apis](./data-and-backend/apis/README.md)
- **`appointments`**: [booking](./business-operations/booking/README.md)
- **`archiving`**: [document-management](./business-operations/document-management/README.md)
- **`astro`**: [frontend](./frontend-and-mobile/frontend/README.md)
- **`aureuserp`**: [erp](./commerce/erp/README.md)
- **`auth`**: [authentication](./identity-and-security/authentication/README.md)
- **`automation`**: [automation](./devops-and-automation/automation/README.md)
- **`awesome-lists`**: [awesome-indexes](./awesome-indexes/README.md)
- **`backend`**: [backend](./data-and-backend/backend/README.md)
- **`better-auth`**: [authentication](./identity-and-security/authentication/README.md), [saas](./saas-and-billing/saas/README.md)
- **`billing`**: [billing](./saas-and-billing/billing/README.md)
- **`booking`**: [booking](./business-operations/booking/README.md)
- **`bot-api`**: [telegram](./messaging/telegram/README.md)
- **`botpress`**: [chatbots](./ai-and-agents/chatbots/README.md)
- **`bots`**: [discord](./messaging/discord/README.md)
- **`caddy`**: [deployment](./devops-and-automation/deployment/README.md)
- **`calcom`**: [saas](./saas-and-billing/saas/README.md)
- **`calendar`**: [booking](./business-operations/booking/README.md)
- **`canvas`**: [lms](./business-operations/lms/README.md)
- **`capacitor`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`cart`**: [ecommerce](./commerce/ecommerce/README.md)
- **`casbin`**: [authentication](./identity-and-security/authentication/README.md)
- **`catalog`**: [awesome-indexes](./awesome-indexes/README.md)
- **`chakra`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`charts`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`chatbots`**: [chatbots](./ai-and-agents/chatbots/README.md)
- **`chatwoot`**: [chatbots](./ai-and-agents/chatbots/README.md)
- **`clickhouse`**: [databases](./data-and-backend/databases/README.md)
- **`contacts`**: [crm](./commerce/crm/README.md)
- **`coolify`**: [deployment](./devops-and-automation/deployment/README.md)
- **`coreui`**: [admin-dashboards](./frontend-and-mobile/admin-dashboards/README.md)
- **`courses`**: [lms](./business-operations/lms/README.md)
- **`crm`**: [crm](./commerce/crm/README.md)
- **`csv`**: [awesome-indexes](./awesome-indexes/README.md)
- **`daisyui`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`dify`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`discord`**: [discord](./messaging/discord/README.md)
- **`discovery`**: [awesome-indexes](./awesome-indexes/README.md)
- **`django`**: [backend](./data-and-backend/backend/README.md), [saas](./saas-and-billing/saas/README.md)
- **`dm-automation`**: [instagram](./messaging/instagram/README.md)
- **`dms`**: [document-management](./business-operations/document-management/README.md)
- **`docker`**: [deployment](./devops-and-automation/deployment/README.md)
- **`docs`**: [documentation](./data-and-backend/documentation/README.md)
- **`documenso`**: [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md)
- **`documents`**: [document-management](./business-operations/document-management/README.md)
- **`docusaurus`**: [documentation](./data-and-backend/documentation/README.md)
- **`docuseal`**: [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md)
- **`dokploy`**: [deployment](./devops-and-automation/deployment/README.md)
- **`dotnet`**: [discord](./messaging/discord/README.md)
- **`double-entry`**: [erp](./commerce/erp/README.md)
- **`drizzle`**: [databases](./data-and-backend/databases/README.md)
- **`duckdb`**: [databases](./data-and-backend/databases/README.md)
- **`easyappointments`**: [booking](./business-operations/booking/README.md)
- **`ecommerce`**: [ecommerce](./commerce/ecommerce/README.md)
- **`education`**: [lms](./business-operations/lms/README.md)
- **`email`**: [email](./messaging/email/README.md)
- **`email-marketing`**: [marketing-and-social](./business-operations/marketing-and-social/README.md)
- **`erp`**: [erp](./commerce/erp/README.md)
- **`erpnext`**: [erp](./commerce/erp/README.md)
- **`esi`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`esignature`**: [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md)
- **`expo`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`express`**: [backend](./data-and-backend/backend/README.md)
- **`facebook`**: [facebook](./messaging/facebook/README.md)
- **`fastapi`**: [backend](./data-and-backend/backend/README.md)
- **`flows`**: [whatsapp](./messaging/whatsapp/README.md)
- **`flutter`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`frappe-hr`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`frappe-lms`**: [lms](./business-operations/lms/README.md)
- **`gantt`**: [project-management](./business-operations/project-management/README.md)
- **`github-actions`**: [deployment](./devops-and-automation/deployment/README.md)
- **`gitleaks`**: [security](./identity-and-security/security/README.md)
- **`go`**: [discord](./messaging/discord/README.md)
- **`gqlgen`**: [apis](./data-and-backend/apis/README.md)
- **`grammy`**: [telegram](./messaging/telegram/README.md)
- **`graph-api`**: [meta](./messaging/meta/README.md), [facebook](./messaging/facebook/README.md), [instagram](./messaging/instagram/README.md)
- **`graphql`**: [apis](./data-and-backend/apis/README.md)
- **`greaterwms`**: [inventory-and-wms](./commerce/inventory-and-wms/README.md)
- **`gst`**: [pos-and-billing](./commerce/pos-and-billing/README.md)
- **`gstr-1`**: [pos-and-billing](./commerce/pos-and-billing/README.md)
- **`hasura`**: [apis](./data-and-backend/apis/README.md)
- **`headless`**: [ecommerce](./commerce/ecommerce/README.md)
- **`helpdesk`**: [helpdesk](./business-operations/helpdesk/README.md)
- **`helpy`**: [helpdesk](./business-operations/helpdesk/README.md)
- **`heroicons`**: [svg-icons](./frontend-and-mobile/svg-icons/README.md)
- **`hledger`**: [erp](./commerce/erp/README.md)
- **`hmac`**: [payment-gateways](./commerce/payment-gateways/README.md), [webhooks](./data-and-backend/webhooks/README.md)
- **`hono`**: [backend](./data-and-backend/backend/README.md)
- **`hookdeck`**: [webhooks](./data-and-backend/webhooks/README.md)
- **`horilla`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`hrms`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`hsn`**: [pos-and-billing](./commerce/pos-and-billing/README.md)
- **`huginn`**: [automation](./devops-and-automation/automation/README.md)
- **`icons`**: [svg-icons](./frontend-and-mobile/svg-icons/README.md)
- **`idempotency`**: [webhooks](./data-and-backend/webhooks/README.md)
- **`india-dlt`**: [sms-telephony](./messaging/sms-telephony/README.md)
- **`india-gst`**: [pos-and-billing](./commerce/pos-and-billing/README.md)
- **`india-payroll`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`instagram`**: [instagram](./messaging/instagram/README.md)
- **`inventory`**: [inventory-and-wms](./commerce/inventory-and-wms/README.md)
- **`inventree`**: [inventory-and-wms](./commerce/inventory-and-wms/README.md)
- **`invoices`**: [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md)
- **`issues`**: [project-management](./business-operations/project-management/README.md)
- **`jest`**: [testing](./devops-and-automation/testing/README.md)
- **`json`**: [awesome-indexes](./awesome-indexes/README.md)
- **`k6`**: [testing](./devops-and-automation/testing/README.md)
- **`keycloak`**: [authentication](./identity-and-security/authentication/README.md)
- **`killbill`**: [billing](./saas-and-billing/billing/README.md)
- **`krayin`**: [crm](./commerce/crm/README.md)
- **`kubernetes`**: [deployment](./devops-and-automation/deployment/README.md)
- **`lago`**: [billing](./saas-and-billing/billing/README.md)
- **`langchain`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`langflow`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`laravel`**: [backend](./data-and-backend/backend/README.md)
- **`leave`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`ledgersmb`**: [erp](./commerce/erp/README.md)
- **`libredesk`**: [helpdesk](./business-operations/helpdesk/README.md)
- **`livekit`**: [voice-agents](./ai-and-agents/voice-agents/README.md)
- **`llamaindex`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`lms`**: [lms](./business-operations/lms/README.md)
- **`locust`**: [testing](./devops-and-automation/testing/README.md)
- **`lucide`**: [svg-icons](./frontend-and-mobile/svg-icons/README.md)
- **`mailpit`**: [email](./messaging/email/README.md)
- **`mantine`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`marketing-api`**: [meta](./messaging/meta/README.md)
- **`marketing-automation`**: [marketing-and-social](./business-operations/marketing-and-social/README.md)
- **`matomo`**: [analytics](./business-operations/analytics/README.md)
- **`mautic`**: [marketing-and-social](./business-operations/marketing-and-social/README.md)
- **`mcp`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`medusa`**: [ecommerce](./commerce/ecommerce/README.md)
- **`messenger`**: [facebook](./messaging/facebook/README.md)
- **`meta`**: [meta](./messaging/meta/README.md)
- **`meta-cloud-api`**: [whatsapp](./messaging/whatsapp/README.md)
- **`metering`**: [billing](./saas-and-billing/billing/README.md)
- **`mixpost`**: [marketing-and-social](./business-operations/marketing-and-social/README.md)
- **`mobile`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`modernwms`**: [inventory-and-wms](./commerce/inventory-and-wms/README.md)
- **`moodle`**: [lms](./business-operations/lms/README.md)
- **`motion`**: [frontend](./frontend-and-mobile/frontend/README.md)
- **`mui`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`multi-tenant`**: [saas](./saas-and-billing/saas/README.md)
- **`mysql`**: [databases](./data-and-backend/databases/README.md)
- **`n8n`**: [automation](./devops-and-automation/automation/README.md)
- **`nestjs`**: [backend](./data-and-backend/backend/README.md)
- **`nextjs`**: [saas](./saas-and-billing/saas/README.md), [frontend](./frontend-and-mobile/frontend/README.md)
- **`nextjs-commerce`**: [ecommerce](./commerce/ecommerce/README.md)
- **`nginx`**: [deployment](./devops-and-automation/deployment/README.md)
- **`nodejs`**: [whatsapp](./messaging/whatsapp/README.md), [discord](./messaging/discord/README.md)
- **`nodemailer`**: [email](./messaging/email/README.md)
- **`nuxt`**: [frontend](./frontend-and-mobile/frontend/README.md)
- **`oauth`**: [meta](./messaging/meta/README.md)
- **`oauth2`**: [authentication](./identity-and-security/authentication/README.md)
- **`ocr`**: [document-management](./business-operations/document-management/README.md)
- **`odoo`**: [erp](./commerce/erp/README.md)
- **`oidc`**: [authentication](./identity-and-security/authentication/README.md)
- **`ollama`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`omnichannel`**: [chatbots](./ai-and-agents/chatbots/README.md)
- **`openapi`**: [apis](./data-and-backend/apis/README.md), [documentation](./data-and-backend/documentation/README.md)
- **`openedx`**: [lms](./business-operations/lms/README.md)
- **`openfga`**: [authentication](./identity-and-security/authentication/README.md)
- **`openproject`**: [project-management](./business-operations/project-management/README.md)
- **`opensign`**: [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md)
- **`otp`**: [sms-telephony](./messaging/sms-telephony/README.md)
- **`owasp`**: [security](./identity-and-security/security/README.md)
- **`pages`**: [facebook](./messaging/facebook/README.md)
- **`pagination`**: [apis](./data-and-backend/apis/README.md)
- **`paperless-ngx`**: [document-management](./business-operations/document-management/README.md)
- **`payments`**: [payment-gateways](./commerce/payment-gateways/README.md)
- **`paypal`**: [payment-gateways](./commerce/payment-gateways/README.md)
- **`payroll`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`payu`**: [payment-gateways](./commerce/payment-gateways/README.md)
- **`pdf`**: [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md)
- **`pdfkit`**: [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md)
- **`pdfme`**: [pdf-and-esignature](./business-operations/pdf-and-esignature/README.md)
- **`pf`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`php`**: [instagram](./messaging/instagram/README.md)
- **`pipecat`**: [voice-agents](./ai-and-agents/voice-agents/README.md)
- **`pipelines`**: [crm](./commerce/crm/README.md)
- **`plane`**: [project-management](./business-operations/project-management/README.md)
- **`plausible`**: [analytics](./business-operations/analytics/README.md)
- **`playwright`**: [testing](./devops-and-automation/testing/README.md)
- **`pos`**: [pos-and-billing](./commerce/pos-and-billing/README.md)
- **`postgresql`**: [crm](./commerce/crm/README.md), [erp](./commerce/erp/README.md), [databases](./data-and-backend/databases/README.md), [billing](./saas-and-billing/billing/README.md)
- **`postiz`**: [marketing-and-social](./business-operations/marketing-and-social/README.md)
- **`pothos`**: [apis](./data-and-backend/apis/README.md)
- **`prisma`**: [databases](./data-and-backend/databases/README.md), [saas](./saas-and-billing/saas/README.md)
- **`privacy`**: [analytics](./business-operations/analytics/README.md)
- **`project-management`**: [project-management](./business-operations/project-management/README.md)
- **`pwa`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`pytest`**: [testing](./devops-and-automation/testing/README.md)
- **`python`**: [whatsapp](./messaging/whatsapp/README.md), [facebook](./messaging/facebook/README.md), [instagram](./messaging/instagram/README.md), [telegram](./messaging/telegram/README.md), [discord](./messaging/discord/README.md)
- **`pywa`**: [whatsapp](./messaging/whatsapp/README.md)
- **`radix-ui`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`rasa`**: [chatbots](./ai-and-agents/chatbots/README.md)
- **`razorpay`**: [payment-gateways](./commerce/payment-gateways/README.md)
- **`rbac`**: [authentication](./identity-and-security/authentication/README.md)
- **`react`**: [frontend](./frontend-and-mobile/frontend/README.md), [admin-dashboards](./frontend-and-mobile/admin-dashboards/README.md)
- **`react-email`**: [email](./messaging/email/README.md)
- **`react-native`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`rebac`**: [authentication](./identity-and-security/authentication/README.md)
- **`recharts`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`redis`**: [databases](./data-and-backend/databases/README.md)
- **`redoc`**: [documentation](./data-and-backend/documentation/README.md)
- **`reels`**: [instagram](./messaging/instagram/README.md)
- **`resend`**: [email](./messaging/email/README.md)
- **`rest`**: [apis](./data-and-backend/apis/README.md)
- **`retail`**: [pos-and-billing](./commerce/pos-and-billing/README.md)
- **`retries`**: [webhooks](./data-and-backend/webhooks/README.md)
- **`saas`**: [saas](./saas-and-billing/saas/README.md)
- **`saleor`**: [ecommerce](./commerce/ecommerce/README.md)
- **`sast`**: [security](./identity-and-security/security/README.md)
- **`scalar`**: [documentation](./data-and-backend/documentation/README.md)
- **`scheduling`**: [booking](./business-operations/booking/README.md)
- **`seaweedfs`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`secrets-scanning`**: [security](./identity-and-security/security/README.md)
- **`security`**: [security](./identity-and-security/security/README.md)
- **`self-hosted`**: [awesome-indexes](./awesome-indexes/README.md)
- **`semgrep`**: [security](./identity-and-security/security/README.md)
- **`shadcn-ui`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`simple-icons`**: [svg-icons](./frontend-and-mobile/svg-icons/README.md)
- **`sla`**: [helpdesk](./business-operations/helpdesk/README.md)
- **`slash-commands`**: [discord](./messaging/discord/README.md)
- **`sms`**: [sms-telephony](./messaging/sms-telephony/README.md)
- **`smtp`**: [email](./messaging/email/README.md)
- **`social-media`**: [marketing-and-social](./business-operations/marketing-and-social/README.md)
- **`sops`**: [deployment](./devops-and-automation/deployment/README.md)
- **`spring-boot`**: [backend](./data-and-backend/backend/README.md)
- **`sprints`**: [project-management](./business-operations/project-management/README.md)
- **`sqlite`**: [databases](./data-and-backend/databases/README.md)
- **`sso`**: [authentication](./identity-and-security/authentication/README.md)
- **`standard-webhooks`**: [webhooks](./data-and-backend/webhooks/README.md)
- **`stock`**: [inventory-and-wms](./commerce/inventory-and-wms/README.md)
- **`storefront`**: [ecommerce](./commerce/ecommerce/README.md)
- **`stripe`**: [payment-gateways](./commerce/payment-gateways/README.md)
- **`stt`**: [voice-agents](./ai-and-agents/voice-agents/README.md)
- **`subscriptions`**: [billing](./saas-and-billing/billing/README.md)
- **`supabase`**: [databases](./data-and-backend/databases/README.md)
- **`support`**: [chatbots](./ai-and-agents/chatbots/README.md), [helpdesk](./business-operations/helpdesk/README.md)
- **`sveltekit`**: [frontend](./frontend-and-mobile/frontend/README.md)
- **`svg`**: [svg-icons](./frontend-and-mobile/svg-icons/README.md)
- **`svix`**: [webhooks](./data-and-backend/webhooks/README.md)
- **`swagger-ui`**: [documentation](./data-and-backend/documentation/README.md)
- **`tabler`**: [admin-dashboards](./frontend-and-mobile/admin-dashboards/README.md)
- **`tabler-icons`**: [svg-icons](./frontend-and-mobile/svg-icons/README.md)
- **`tailwind`**: [frontend](./frontend-and-mobile/frontend/README.md)
- **`tanstack-table`**: [ui-components](./frontend-and-mobile/ui-components/README.md)
- **`tds`**: [hr-and-payroll](./commerce/hr-and-payroll/README.md)
- **`teedy`**: [document-management](./business-operations/document-management/README.md)
- **`telegraf`**: [telegram](./messaging/telegram/README.md)
- **`telegram`**: [telegram](./messaging/telegram/README.md)
- **`telemetry`**: [analytics](./business-operations/analytics/README.md)
- **`telephony`**: [sms-telephony](./messaging/sms-telephony/README.md)
- **`templates`**: [whatsapp](./messaging/whatsapp/README.md), [frontend](./frontend-and-mobile/frontend/README.md)
- **`testcontainers`**: [testing](./devops-and-automation/testing/README.md)
- **`testing`**: [testing](./devops-and-automation/testing/README.md)
- **`thermal-printing`**: [pos-and-billing](./commerce/pos-and-billing/README.md)
- **`ticketing`**: [helpdesk](./business-operations/helpdesk/README.md)
- **`traefik`**: [deployment](./devops-and-automation/deployment/README.md)
- **`trivy`**: [security](./identity-and-security/security/README.md)
- **`tts`**: [voice-agents](./ai-and-agents/voice-agents/README.md)
- **`turn-detection`**: [voice-agents](./ai-and-agents/voice-agents/README.md)
- **`twenty`**: [crm](./commerce/crm/README.md)
- **`twilio`**: [sms-telephony](./messaging/sms-telephony/README.md)
- **`typebot`**: [chatbots](./ai-and-agents/chatbots/README.md)
- **`typescript`**: [telegram](./messaging/telegram/README.md)
- **`umami`**: [analytics](./business-operations/analytics/README.md)
- **`upi`**: [payment-gateways](./commerce/payment-gateways/README.md)
- **`uppy`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`usage-based`**: [billing](./saas-and-billing/billing/README.md)
- **`valkey`**: [databases](./data-and-backend/databases/README.md)
- **`vercel-ai-sdk`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`vitest`**: [testing](./devops-and-automation/testing/README.md)
- **`vllm`**: [ai-agents](./ai-and-agents/ai-agents/README.md)
- **`vocode`**: [voice-agents](./ai-and-agents/voice-agents/README.md)
- **`voice`**: [sms-telephony](./messaging/sms-telephony/README.md)
- **`voice-agents`**: [voice-agents](./ai-and-agents/voice-agents/README.md)
- **`vonage`**: [sms-telephony](./messaging/sms-telephony/README.md)
- **`vue`**: [frontend](./frontend-and-mobile/frontend/README.md)
- **`warehouse`**: [inventory-and-wms](./commerce/inventory-and-wms/README.md)
- **`webhooks`**: [whatsapp](./messaging/whatsapp/README.md), [meta](./messaging/meta/README.md), [payment-gateways](./commerce/payment-gateways/README.md), [webhooks](./data-and-backend/webhooks/README.md), [automation](./devops-and-automation/automation/README.md)
- **`webrtc`**: [voice-agents](./ai-and-agents/voice-agents/README.md)
- **`whatsapp`**: [whatsapp](./messaging/whatsapp/README.md)
- **`windmill`**: [automation](./devops-and-automation/automation/README.md)
- **`wms`**: [inventory-and-wms](./commerce/inventory-and-wms/README.md)
- **`workbox`**: [mobile-apps](./frontend-and-mobile/mobile-apps/README.md)
- **`workflows`**: [automation](./devops-and-automation/automation/README.md)
- **`yoga`**: [apis](./data-and-backend/apis/README.md)
- **`zammad`**: [helpdesk](./business-operations/helpdesk/README.md)

---

## Credits

Everything **original** in this repository (guides, scripts, SQL schemas, Docker configs, and clean-room helpers)
is **MIT** (see [LICENSE](./LICENSE)). In short: use it, change it, share it - just keep the credit.

Everything **copied into `*/examples/` or `*/vendored/`** stays under its own upstream license,
with the original `LICENSE` file and an `ATTRIBUTION.md` right beside it.
See [`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md) for all **61 vendored packages** and pinned commit SHAs.

- **Awesome lists & catalogs:** [sindresorhus/awesome](https://github.com/sindresorhus/awesome) (CC0-1.0), [stack127labs/awesome-self-hosted-apps](https://github.com/stack127labs/awesome-self-hosted-apps) (CC-BY-4.0), [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) (linked only, CC-BY-SA-3.0)
- **Messaging & Meta:** [Meta Jasper's Market](https://github.com/fbsamples/whatsapp-business-jaspers-market) (Apache-2.0), [meta/openapi](https://github.com/meta/openapi) (MIT), [Meta Lead Ads sample](https://github.com/fbsamples/lead-ads-webhook-sample) (MIT), [PyWa](https://github.com/david-lev/pywa) (MIT), [whatsapp-api-js](https://github.com/Secreto31126/whatsapp-api-js) (MIT), [whatsapp-business-sdk](https://github.com/MarcosNicolau/whatsapp-business-sdk) (MIT), [aiogram](https://github.com/aiogram/aiogram) (MIT), [Telegraf](https://github.com/telegraf/telegraf) (MIT), [discord.py](https://github.com/Rapptz/discord.py) (MIT), [discordgo](https://github.com/bwmarrin/discordgo) (BSD-3-Clause), [React Email](https://github.com/resend/react-email) (MIT), [Nodemailer](https://github.com/nodemailer/nodemailer) (MIT-0), [Twilio Node](https://github.com/twilio/twilio-node) (MIT)
- **Payments, Commerce, CRM & ERP:** [Stripe Samples](https://github.com/stripe-samples) & [stripe-node](https://github.com/stripe/stripe-node) (MIT), [Razorpay Node](https://github.com/razorpay/razorpay-node) & [Python](https://github.com/razorpay/razorpay-python) (MIT), [Next.js Commerce](https://github.com/vercel/commerce) (MIT), [Atomic CRM](https://github.com/marmelab/atomic-crm) (MIT), [AureusERP](https://github.com/aureuserp/aureuserp) (MIT)
- **Auth, Data, Backend & SaaS:** [Casbin](https://github.com/casbin/casbin) (Apache-2.0), [OpenFGA](https://github.com/openfga/openfga) (Apache-2.0), [Ory Kratos](https://github.com/ory/kratos) (Apache-2.0), [Gitleaks](https://github.com/gitleaks/gitleaks) (MIT), [Supabase](https://github.com/supabase/supabase) (Apache-2.0), [Hono](https://github.com/honojs/hono) (MIT), [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks) (Apache-2.0), [OpenAPI Specification](https://github.com/OAI/OpenAPI-Specification) (Apache-2.0), [Next.js SaaS Starter Kit](https://github.com/openstarterkit/nextjs-saas-starter-kit) (MIT)
- **Dashboards, UI, Icons & PDF:** [Heroicons](https://github.com/tailwindlabs/heroicons) (MIT), [TanStack Table](https://github.com/TanStack/table) (MIT), [CoreUI React](https://github.com/coreui/coreui-free-react-admin-template) (MIT), [shadcn dashboard](https://github.com/shadcndashboard/shadcndashboard) (MIT), [Flowbite Admin](https://github.com/themesberg/flowbite-admin-dashboard) (MIT), [Tremor](https://github.com/tremorlabs/template-dashboard-oss) (Apache-2.0), [Providentia](https://github.com/rrstudioapps/providentia) (MIT), [SaaS Dashboard Template](https://github.com/Serkanbyx/saas-dashboard-template) (MIT), [AdminKit](https://github.com/adminkit/adminkit) (MIT), [Gentelella](https://github.com/ColorlibHQ/gentelella) (MIT), [pdfme](https://github.com/pdfme/pdfme) (MIT), [PDFKit](https://github.com/foliojs/pdfkit) (MIT), [Umami](https://github.com/umami-software/umami) (MIT)
- **DevOps, Testing & AI:** [GitHub starter-workflows](https://github.com/actions/starter-workflows) (MIT), [Vitest](https://github.com/vitest-dev/vitest) (MIT), [Locust](https://github.com/locustio/locust) (MIT), [MCP Servers](https://github.com/modelcontextprotocol/servers) (MIT / Apache-2.0), [LiveKit Agents](https://github.com/livekit/agents) (Apache-2.0), [Pipecat](https://github.com/pipecat-ai/pipecat) (BSD-2-Clause), [Rasa](https://github.com/RasaHQ/rasa) (Apache-2.0)
- **Everything else** (copyleft `GPL`/`AGPL`/`LGPL`, source-available `BSL`/`SSPL`/`FSL`, `CC-BY-NC`/`CC-BY-SA`, or unlicensed repos) is **linked and documented only** - all rights belong to their original authors, and you should check their own license before using them.

Respect to the open-source community.
