# Reliable Webhooks & Event Delivery

> **Domain**: Data & Backend · **Path**: `data-and-backend/webhooks/` · **Tags**: `webhooks`, `svix`, `standard-webhooks`, `hookdeck`, `hmac`, `retries`, `idempotency`

Standard Webhooks specification & libraries, Svix webhook infrastructure, and Hookdeck local CLI.

## What This Category Contains

- [`examples/standard-webhooks/`](./examples/standard-webhooks/) — Standard Webhooks spec & reference libraries (`Apache-2.0`)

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
| [standard-webhooks/standard-webhooks](https://github.com/standard-webhooks/standard-webhooks) | `Apache-2.0` | C# | 1.9k | **Vendored** at [`examples/standard-webhooks/`](./examples/standard-webhooks/) — The Standard Webhooks specification |
| [hookdeck/hookdeck-cli](https://github.com/hookdeck/hookdeck-cli) | `Apache-2.0` | Go | 372 | CLI for Hookdeck: forward webhooks to localhost (ngrok alternative), manage and query Event Gateway re... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
