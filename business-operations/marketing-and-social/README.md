# Marketing Automation, Newsletters & Social Scheduling

> **Domain**: Business Operations · **Path**: `business-operations/marketing-and-social/` · **Tags**: `marketing-automation`, `email-marketing`, `social-media`, `mautic`, `postiz`, `mixpost`

Email marketing & newsletter platforms (Mautic, Notifuse, BillionMail) and social media schedulers (Postiz, Mixpost, Postmill).

## What This Category Contains

- [`configs/docker-compose.marketing-infra.yml`](./configs/docker-compose.marketing-infra.yml) — PostgreSQL + Valkey baseline stack for marketing/social workers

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

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
