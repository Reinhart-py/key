# Reliable Webhooks & Event Delivery

> **Domain**: Data & Backend · **Path**: `data-and-backend/webhooks/` · **Tags**: `webhooks`, `svix`, `standard-webhooks`, `hookdeck`, `hmac`, `retries`, `idempotency`

Standard Webhooks specification & libraries, Svix webhook infrastructure, and Hookdeck local CLI.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/standard-webhooks/`](./examples/standard-webhooks/) - Standard Webhooks spec & reference libraries (`Apache-2.0`)

## When to Use What

| Need | Tool | License |
| :--- | :--- | :--- |
| **Sending webhooks (DIY standard)** | `Standard Webhooks` | Apache-2.0 |
| **Full webhook delivery engine (retries, portal, DLQ)** | `Svix` | MIT |
| **Local tunnel, replay & ingestion queue** | `Hookdeck CLI` | Apache-2.0 |

## How It Works (Architecture)

```mermaid
sequenceDiagram
  participant Producer as Your App
  participant Dispatcher as Svix / Queue Worker
  participant Consumer as Customer Endpoint
  Producer->>Dispatcher: Enqueue event (idempotency_key)
  Dispatcher->>Consumer: POST (webhook-id, webhook-timestamp, webhook-signature)
  Consumer-->>Dispatcher: 2xx OK (or retry with exponential backoff)
```

## Dependencies & Prerequisites

- Raw body middleware before JSON parsing
- Redis/Valkey or DB queue for retries

## Setup & Quickstart

```bash
# Explore Standard Webhooks multi-language libraries & spec
ls data-and-backend/webhooks/examples/standard-webhooks/libraries
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [svix/svix-webhooks](https://github.com/svix/svix-webhooks) | `MIT` | Rust | 3.5k | The open source and enterprise-ready webhooks service 🦀 |
| [standard-webhooks/standard-webhooks](https://github.com/standard-webhooks/standard-webhooks) | `Apache-2.0` | C# | 1.9k | **Vendored** at [`examples/standard-webhooks/`](./examples/standard-webhooks/) - The Standard Webhooks specification |
| [hookdeck/hookdeck-cli](https://github.com/hookdeck/hookdeck-cli) | `Apache-2.0` | Go | 372 | CLI for Hookdeck: forward webhooks to localhost (ngrok alternative), manage and query Event Gateway re... |
<!-- collection:start -->
## Collected Resources

4 resources from the source collection, 3 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Webhooks and event delivery

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [svix/svix-webhooks](https://github.com/svix/svix-webhooks) | Webhook sending, retries, signing, versioning, and a management portal. | `MIT` | 3.5k | [`vendored/svix-webhooks`](vendored/svix-webhooks/) | **In this repo** |
| [hookdeck/outpost](https://github.com/hookdeck/outpost) | Outbound webhook and event-destination infrastructure with retries and HMAC signatures. | `Apache-2.0` | 1.1k | [`vendored/outpost`](vendored/outpost/) | **In this repo** |
| [frain-dev/convoy](https://github.com/frain-dev/convoy) | Webhook gateway with ingestion, persistence, retries, rate limits, and circuit breaking. | `Elastic-style proprietary` | 2.9k | - | Link only (licence) |
| [standard-webhooks/standard-webhooks](https://github.com/standard-webhooks/standard-webhooks) | Specification and libraries for webhook signatures, timestamps, and replay protection. | `Apache-2.0` | 1.9k | [`examples/standard-webhooks`](examples/standard-webhooks/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
