# Marketing Automation, Newsletters & Social Scheduling

> **Domain**: Business Operations · **Path**: `business-operations/marketing-and-social/` · **Tags**: `marketing-automation`, `email-marketing`, `social-media`, `mautic`, `postiz`, `mixpost`

Email marketing & newsletter platforms (Mautic, Notifuse, BillionMail) and social media schedulers (Postiz, Mixpost, Postmill).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`configs/docker-compose.marketing-infra.yml`](./configs/docker-compose.marketing-infra.yml) - PostgreSQL + Valkey baseline stack for marketing/social workers

## When to Use What

| Tool | Focus | License | Notes |
| :--- | :--- | :--- | :--- |
| **Mautic** | Full marketing automation (campaigns, segments) | GPL-3.0 | Mature PHP platform |
| **Notifuse / BillionMail** | Newsletters & transactional campaigns | Multi / AGPL-3.0 | Self-hosted Mailchimp alternatives |
| **Postiz / Mixpost / Postmill** | Social media scheduling across X, IG, FB, LinkedIn | AGPL-3.0 | Verify Postmill maturity before production |

## How It Works (Architecture)

```mermaid
flowchart LR
  Audience["Segments / Contacts"] --> Campaign["Mautic / Notifuse"]
  Content["Posts / Media"] --> Social["Postiz / Mixpost / Postmill"]
  Social --> Channels["FB / IG / X / LinkedIn"]
```

## Dependencies & Prerequisites

- Docker, PostgreSQL, Valkey/Redis

## Setup & Quickstart

```bash
ls business-operations/marketing-and-social/configs
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [mautic/mautic](https://github.com/mautic/mautic) | `GPL-3.0` | PHP | 11.3k | Mautic: Open Source Marketing Automation Software. |
| [Notifuse/notifuse](https://github.com/Notifuse/notifuse) | `Multi-License (AGPL-3.0 / MIT SDK)` | Go | 2.3k | Open-source, self-hosted newsletter, email marketing and transactional email platform. Visual MJML edi... |
| [aaPanel/BillionMail](https://github.com/Billionmail/BillionMail) | `AGPL-3.0` | Go | 16.6k | BillionMail gives you open-source MailServer, NewsLetter,  Email Marketing — fully self-hosted, dev-fr... |
| [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) | `AGPL-3.0` | TypeScript | 44.3k | 📨 The ultimate agentic social media scheduling tool 🤖 |
| [inovector/mixpost](https://github.com/inovector/mixpost) | `AGPL-3.0` | Vue | 4.1k | Open source, self-hosted social media management and scheduler. Publish to Facebook, X, Mastodon, Blue... |
| [postmill-ai/postmill-app](https://github.com/postmill-ai/postmill-app) | `AGPL-3.0` | TypeScript | 379 | Open-source social media management platform with an integrated Creative Suite. Design, publish, sched... |
<!-- collection:start -->
## Collected Resources

10 resources from the source collection, 4 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Social media scheduling and publishing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) | Open-source social scheduler with multiple networks, queues, analytics, and AI assistance. | `AGPL-3.0` | 44.5k | - | Link only (licence) |
| [inovector/mixpost](https://github.com/inovector/mixpost) | Self-hosted social media management for scheduling, publishing, and analytics. | `AGPL-3.0` | 4.1k | - | Link only (licence) |
| [civicrm/civicrm-core](https://github.com/civicrm/civicrm-core) | Nonprofit CRM with contacts, email campaigns, events, donations, and segmentation. | `AGPL-3.0` | 801 | - | Link only (licence) |
| [huginn/huginn](https://github.com/huginn/huginn) | Automation agents that monitor sites, send alerts, and connect APIs. | `MIT` | 50.9k | [`vendored/huginn`](vendored/huginn/) | **In this repo** |

### Social platform APIs and advertising

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [meta/facebook-nodejs-business-sdk](https://github.com/meta/facebook-nodejs-business-sdk) | Meta Graph API for Facebook, Instagram, ads, pages, and catalogs. | `Meta Platform licence` | 630 | - | Link only (licence); listed as `facebook/facebook-nodejs-business-sdk` |
| [googleads/google-ads-python](https://github.com/googleads/google-ads-python) | Official Google Ads API client for campaigns, keywords, and reporting. | `Apache-2.0` | 769 | [`vendored/google-ads-python`](vendored/google-ads-python/) | **In this repo** |
| [googleapis/google-api-nodejs-client](https://github.com/googleapis/google-api-nodejs-client) | Official Node client for YouTube, Gmail, Drive, Calendar, and other Google APIs. | `Apache-2.0` | 12.3k | [`vendored/google-api-nodejs-client`](vendored/google-api-nodejs-client/) | **In this repo** |
| [xdevplatform/twitter-api-typescript-sdk](https://github.com/xdevplatform/twitter-api-typescript-sdk) | Official X API TypeScript SDK for posts, users, search, and analytics. | `Apache-2.0` | 992 | [`vendored/twitter-api-typescript-sdk`](vendored/twitter-api-typescript-sdk/) | **In this repo** |
| [Ayrshare](https://www.ayrshare.com/) | Unified social posting API for X, Facebook, Instagram, LinkedIn, TikTok, and YouTube. | - | - | - | Hosted service or external site |
| [LinkedIn API](https://learn.microsoft.com/en-us/linkedin/) | Official LinkedIn APIs for profiles, organizations, posts, and advertising. | - | - | - | Hosted service or external site |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
