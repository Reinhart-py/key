# Facebook Graph API & Page Integrations

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/facebook/` · **Tags**: `facebook`, `pages`, `messenger`, `python`, `graph-api`

Facebook Graph API Python SDK, Page publishing, and Messenger webhook patterns.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/facebook-sdk-python/`](./examples/facebook-sdk-python/) - Python Facebook Graph SDK & examples (`Apache-2.0`)
- [`examples/lead-ads-webhook-sample/`](./examples/lead-ads-webhook-sample/) - Official Meta Lead Ads webhook C# / AWS SAM sample (`MIT`, archived)
- [`examples/meta-lead-ads-sync/`](./examples/meta-lead-ads-sync/) - Self-hosted Node.js Meta Lead Ads webhook service (`MIT`)

## When to Use What

| Use Case | Recommended Choice |
| :--- | :--- |
| Python Graph API scripting & Page insights | `mobolic/facebook-sdk` (`Apache-2.0`) |
| Node.js Business / Ads / Catalogs | `facebook-nodejs-business-sdk` (see [Meta](../meta/README.md)) |

## How It Works (Architecture)

```mermaid
flowchart LR
  App["Backend Service"] -->|Page Access Token| PageAPI["Graph API /me/feed & /messages"]
  PageAPI -->|Page Webhook Events| Handler["Webhook Handler"]
```

## Dependencies & Prerequisites

- Python 3.9+ or Node.js 18+
- Facebook Page permissions (`pages_manage_posts`, `pages_messaging`)

## Setup & Quickstart

```bash
ls messaging/facebook/examples/facebook-sdk-python/examples
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [mobolic/facebook-sdk](https://github.com/mobolic/facebook-sdk) | `Apache-2.0` | Python | 2.8k | **Vendored** at [`examples/facebook-sdk-python/`](./examples/facebook-sdk-python/) - Python SDK for Facebook's Graph API |
| [fbsamples/lead-ads-webhook-sample](https://github.com/fbsamples/lead-ads-webhook-sample) | `MIT` | C# | 27 | **Vendored** at [`examples/lead-ads-webhook-sample/`](./examples/lead-ads-webhook-sample/) - Sample code to accelerate client's adoption of Lead Ads and Conversion Leads products, by integrating ... |
| [saizul/meta-lead-ads-sync](https://github.com/saizul/meta-lead-ads-sync) | `MIT` | TypeScript | 0 | **Vendored** at [`examples/meta-lead-ads-sync/`](./examples/meta-lead-ads-sync/) - Self-hosted webhook service for Facebook and Instagram Lead Ads: signature checks, Graph API lead fetc... |
| [kazimshah39/facebook-leads-to-crm-forwarder](https://github.com/kazimshah39/facebook-leads-to-crm-forwarder) | `No License Declared` | PHP | 1 | A PHP webhook that maps Facebook Lead Ads form fields and campaign data to a CRM. |

## Official Docs & Design Resources

- [Graph API Overview](https://developers.facebook.com/docs/graph-api/)

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
