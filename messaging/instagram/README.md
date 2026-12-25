# Instagram Platform & Messaging

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/instagram/` · **Tags**: `instagram`, `graph-api`, `dm-automation`, `reels`, `php`, `python`

Instagram Business Platform docs, media publishing, and DM/comment webhook automation.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/instagram-php-sdk/`](./examples/instagram-php-sdk/) - Instagram PHP SDK & examples (`MIT`)

## When to Use What

| Need | Recommended Choice |
| :--- | :--- |
| Official Instagram Business publishing & DM webhooks | Instagram Platform API (Graph API) |
| PHP Graph API integration | `amirsarhang/instagram-php-sdk` (`MIT`) |
| Python Instagram API client | `Inoue-AI/Inoue-AI-Instagram-SDK` (`MIT`) |

## How It Works (Architecture)

```mermaid
flowchart LR
  IG["Instagram Professional Account"] -->|Webhook: comments / messages| Server["API Server"]
  Server -->|POST /ig-user-id/media + media_publish| Graph["Instagram Graph API"]
```

## Dependencies & Prerequisites

- Instagram Professional/Business account linked to a Meta App

## Setup & Quickstart

```bash
ls messaging/instagram/examples/instagram-php-sdk
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [amirsarhang/instagram-php-sdk](https://github.com/amirsarhang/instagram-php-sdk) | `MIT` | PHP | 54 | **Vendored** at [`examples/instagram-php-sdk/`](./examples/instagram-php-sdk/) - Instagram Graph API SDK |
| [Inoue-AI/Inoue-AI-Instagram-SDK](https://github.com/Inoue-AI/Inoue-AI-Instagram-SDK) | `MIT` | Python | 0 | Async Python SDK for the Instagram Graph API — publishing, insights, comments, hashtags, and more. Bui... |

## Official Docs & Design Resources

- [Instagram Platform Docs](https://developers.facebook.com/docs/instagram-platform)

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
