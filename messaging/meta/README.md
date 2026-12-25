# Meta Platform & Graph Webhooks

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/meta/` · **Tags**: `meta`, `graph-api`, `webhooks`, `oauth`, `marketing-api`

Shared Meta Graph API authentication, webhook subscription handshakes, and cross-platform SDKs.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/facebook-go-sdk/`](./examples/facebook-go-sdk/) - Go Facebook/Meta Graph API SDK core & docs (`MIT`)

## When to Use What

| Need | Recommended Choice |
| :--- | :--- |
| Node.js Ads / Business integrations | `facebook-nodejs-business-sdk` |
| Lightweight Go Graph API client | `huandu/facebook` (`MIT`) |
| Shared webhook signature verification | `messaging/whatsapp/configs/webhook-verifier.ts` |

## How It Works (Architecture)

```mermaid
flowchart LR
  Client["App Server"] -->|OAuth / System User Token| Graph["Meta Graph API v21+"]
  Graph -->|Signed Webhook Events| Webhook["POST /webhooks/meta"]
  Webhook -->|Verify X-Hub-Signature-256| Queue["Async Event Processor"]
```

## Dependencies & Prerequisites

- Meta App ID & App Secret
- Long-lived System User Access Token

## Setup & Quickstart

```bash
# Inspect vendored Go Graph API SDK
ls messaging/meta/examples/facebook-go-sdk
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [facebook/facebook-nodejs-business-sdk](https://github.com/meta/facebook-nodejs-business-sdk) | `Meta Platform SDK License` | JavaScript | 630 | Node.js SDK for Meta Marketing APIs |
| [huandu/facebook](https://github.com/huandu/facebook) | `MIT` | Go | 1.5k | **Vendored** at [`examples/facebook-go-sdk/`](./examples/facebook-go-sdk/) - A Facebook Graph API SDK For Go. |

## Official Docs & Design Resources

- [Meta Graph API Docs](https://developers.facebook.com/docs/graph-api/)
- [Meta Webhooks Docs](https://developers.facebook.com/docs/graph-api/webhooks)

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
