# WhatsApp Business & Cloud API

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/whatsapp/` · **Tags**: `whatsapp`, `meta-cloud-api`, `webhooks`, `flows`, `templates`, `pywa`, `nodejs`, `python`

Official WhatsApp Cloud API reference app (Jasper's Market), SDK examples, and webhook verification.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/jaspers-market/`](./examples/jaspers-market/) - Complete official Meta Jasper's Market sample app (`Apache-2.0`)
- [`examples/pywa-examples/`](./examples/pywa-examples/) - PyWa Python Cloud API examples (`MIT`)
- [`examples/whatsapp-api-js/`](./examples/whatsapp-api-js/) - TypeScript Cloud API examples (`MIT`)
- [`examples/whatsapp-business-sdk/`](./examples/whatsapp-business-sdk/) - Node/TS Cloud API SDK with integration tests (`MIT`)
- [`examples/meta-openapi/`](./examples/meta-openapi/) - Official Meta / WhatsApp OpenAPI specifications (`MIT`)
- [`configs/webhook-verifier.ts`](./configs/webhook-verifier.ts) - Clean-room `X-Hub-Signature-256` & challenge verifier

## When to Use What

| Approach | Production Safe? | Best For | Tradeoffs |
| :--- | :--- | :--- | :--- |
| **WhatsApp Cloud API** (Official) | **Yes** | Production customer messaging, OTPs, catalogs, Flows | Requires Meta Business verification & per-conversation pricing |
| **PyWa / whatsapp-api-js / Java API** | **Yes** (wraps Cloud API) | Rapid Python/TS/Java integration with typed webhooks | Thin SDK over Meta Cloud API |
| **Baileys / whatsapp-web.js** | **No (Ban Risk)** | Local prototypes, personal automation experiments | Unofficial Web protocol; violates WhatsApp ToS for commercial use |

## How It Works (Architecture)

```mermaid
sequenceDiagram
  participant User as WhatsApp User
  participant Meta as Meta Cloud API
  participant App as Your Webhook Server
  User->>Meta: Sends message / clicks Flow button
  Meta->>App: POST /webhook (X-Hub-Signature-256)
  App->>App: Verify HMAC-SHA256 & enqueue job
  App-->>Meta: 200 OK (fast <5s ack)
  App->>Meta: POST /{phone-number-id}/messages
```

## Dependencies & Prerequisites

- Meta Developer App & WhatsApp Business Account (WABA)
- HTTPS webhook endpoint (ngrok/Cloudflare Tunnel locally)
- Node.js 20+ or Python 3.11+

## Setup & Quickstart

```bash
# 1. Explore the official complete reference app (messages, webhooks, flows)
cd messaging/whatsapp/examples/jaspers-market
npm install

# 2. Copy webhook HMAC verification helper into your backend
# See: messaging/whatsapp/configs/webhook-verifier.ts
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [fbsamples/whatsapp-business-jaspers-market](https://github.com/fbsamples/whatsapp-business-jaspers-market) | `Apache-2.0` | JavaScript | 783 | **Vendored** at [`examples/jaspers-market/`](./examples/jaspers-market/) - Sample Whatsapp App - Jasper's Market |
| [meta/openapi](https://github.com/meta/openapi) | `MIT` | - | 218 | **Vendored** at [`examples/meta-openapi/`](./examples/meta-openapi/) - This repository provides OpenAPI specifications for Meta APIs |
| [Secreto31126/whatsapp-api-js](https://github.com/Secreto31126/whatsapp-api-js) | `MIT` | TypeScript | 359 | **Vendored** at [`examples/whatsapp-api-js/`](./examples/whatsapp-api-js/) - A lightweight, dependency-less, efficient TS library for interacting with the official WhatsApp Cloud API |
| [MarcosNicolau/whatsapp-business-sdk](https://github.com/MarcosNicolau/whatsapp-business-sdk) | `MIT` | TypeScript | 169 | **Vendored** at [`examples/whatsapp-business-sdk/`](./examples/whatsapp-business-sdk/) - Node.js connector for the WhatsApp Business APIs with TypeScript support, integration tests and more. |
| [david-lev/pywa](https://github.com/david-lev/pywa) | `MIT` | Python | 607 | **Vendored** at [`examples/pywa-examples/`](./examples/pywa-examples/) - Fully-typed Python framework for the WhatsApp Cloud API: messaging, webhooks, templates, Flows, calls ... |
| [Bindambc/whatsapp-business-java-api](https://github.com/Bindambc/whatsapp-business-java-api) | `MIT` | Java | 260 | Whatsapp business api SDK, written in java. This SDK implements the Official Whatsapp Cloud API and Wh... |
| [WhiskeySockets/Baileys](https://github.com/WhiskeySockets/Baileys) | `MIT` | TypeScript | 12.0k | Socket-based TS/JavaScript API for WhatsApp Web |
| [pedroslopez/whatsapp-web.js](https://github.com/wwebjs/whatsapp-web.js) | `Apache-2.0` | JavaScript | 23.1k | A WhatsApp client library for NodeJS that connects through the WhatsApp Web browser app |
| [awelist/awesome-whatsapp](https://github.com/awelist/awesome-whatsapp) | `Unlicensed / Check Upstream` | Python | 6 | A curated list of tools, APIs, platforms, automation frameworks, integrations, business solutions, lea... |
| [check-ai/receevi](https://github.com/check-ai/receevi) | `Unavailable (gh: Not Found (HTTP 404))` | - | - | Upstream check failed: `gh: Not Found (HTTP 404)` |

## Official Docs & Design Resources

- [WhatsApp Cloud API Docs](https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started)
- [WhatsApp Docs llms.txt (AI Agents)](https://developers.facebook.com/documentation/business-messaging/whatsapp/llms.txt)
<!-- collection:start -->
## Collected Resources

3 resources from the source collection, 1 with code in this repo. Licences were read from each repo's licence file, not from its description.

### WhatsApp and chatbot platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [evolution-foundation/evolution-api](https://github.com/evolution-foundation/evolution-api) | WhatsApp API gateway with instances, webhooks, chatbots, and integrations. | `Apache-2.0 + extra conditions` | 10.4k | - | Link only (licence); listed as `EvolutionAPI/evolution-api` |
| [WhiskeySockets/Baileys](https://github.com/WhiskeySockets/Baileys) | WhatsApp Web protocol library for messaging, media, groups, and presence. | `MIT` | 12.1k | [`vendored/Baileys`](vendored/Baileys/) | **In this repo** |
| [wppconnect-team/wppconnect](https://github.com/wppconnect-team/wppconnect) | WhatsApp automation with browser-based sessions, messaging, and webhooks. | `LGPL-3.0` | 3.6k | - | Link only (licence) |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
