# Transactional Email, Templates & Local Testing

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/email/` · **Tags**: `email`, `smtp`, `resend`, `react-email`, `nodemailer`, `mailpit`

Transactional email APIs, React Email templates, Nodemailer SMTP transport, and Mailpit local sandbox.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`configs/docker-compose.mailpit.yml`](./configs/docker-compose.mailpit.yml) - Mailpit local SMTP server & web UI (`MIT`)
- [`examples/react-email-templates/`](./examples/react-email-templates/) - React Email `.tsx` transactional email templates (`MIT`)
- [`examples/nodemailer-examples/`](./examples/nodemailer-examples/) - Nodemailer SMTP & OAuth2 examples (`MIT-0`)

## When to Use What

| Component | Recommended Tool | Why |
| :--- | :--- | :--- |
| Managed Email API | `Resend` | Modern DX, webhooks, domain verification |
| SMTP Library | `Nodemailer` | Universal Node.js SMTP / OAuth2 client |
| HTML Templates | `React Email` | Componentized TSX emails tested across clients |
| Local Dev Sink | `Mailpit` | Zero-risk local SMTP trap + web inbox on port 8025 |

## How It Works (Architecture)

```mermaid
flowchart LR
  App["App Backend"] --> Render["React Email (.tsx -> HTML)"]
  Render --> Dev{"Environment?"}
  Dev -->|Local / CI| Mailpit["Mailpit SMTP :1025 -> UI :8025"]
  Dev -->|Production| Resend["Resend API / SMTP Relay"]
```

## Dependencies & Prerequisites

- Docker (for Mailpit)
- Node.js 18+ (for React Email / Nodemailer)

## Setup & Quickstart

```bash
# Start local Mailpit SMTP + Web UI (http://localhost:8025)
docker compose -f messaging/email/configs/docker-compose.mailpit.yml up -d
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [resend/resend-node](https://github.com/resend/resend-node) | `MIT` | TypeScript | 995 | Resend's Official Node.js SDK |
| [resend/react-email](https://github.com/resend/react-email) | `MIT` | TypeScript | 20.1k | **Vendored** at [`examples/react-email-templates/`](./examples/react-email-templates/) - 💌 Build and send emails using React |
| [nodemailer/nodemailer](https://github.com/nodemailer/nodemailer) | `MIT-0` | TypeScript | 17.7k | **Vendored** at [`examples/nodemailer-examples/`](./examples/nodemailer-examples/) - ✉️ Send e-mails with Node.JS – easy as cake! |
| [axllent/mailpit](https://github.com/axllent/mailpit) | `MIT` | Go | 11.3k | An email and SMTP testing tool with API for developers |
<!-- collection:start -->
## Collected Resources

16 resources from the source collection, 8 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Email sending and marketing platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [knadh/listmonk](https://github.com/knadh/listmonk) | Newsletter and mailing-list manager with templates, segments, bounce handling, and analytics. | `AGPL-3.0` | 24.8k | - | Link only (licence) |
| [mautic/mautic](https://github.com/mautic/mautic) | Full marketing automation: campaigns, segments, lead scoring, landing pages, forms, email, and A/B testing. | `GPL-3.0` | 11.3k | - | Link only (licence) |
| [pentacent/keila](https://github.com/pentacent/keila) | Newsletter campaigns, templates, segments, and transactional email. | `AGPL-3.0` | 2.3k | - | Link only (licence); listed as `keila-io/keila` |
| [Mailtrain-org/mailtrain](https://github.com/Mailtrain-org/mailtrain) | Self-hosted newsletter manager with lists, templates, and automation. | `GPL-3.0` | 5.7k | - | Link only (licence) |
| [mettle/sendportal](https://github.com/mettle/sendportal) | Email campaign management with lists, templates, and tracking. | `MIT` | 2.2k | [`vendored/sendportal`](vendored/sendportal/) | **In this repo** |
| [phpList/phplist3](https://github.com/phpList/phplist3) | Bulk email campaigns, lists, templates, and bounce processing. | `AGPL-3.0` | 885 | - | Link only (licence) |
| [useplunk/plunk](https://github.com/useplunk/plunk) | Transactional and marketing email with templates, automations, and analytics. | `AGPL-3.0` | 5.7k | - | Link only (licence) |
| [resend/react-email](https://github.com/resend/react-email) | Build and preview email templates using React components. | `MIT` | 20.1k | [`vendored/react-email`](vendored/react-email/) | **In this repo** |
| [mjmlio/mjml](https://github.com/mjmlio/mjml) | Responsive email markup language compiled to HTML. | `MIT` | 18.3k | [`vendored/mjml`](vendored/mjml/) | **In this repo** |
| [nodemailer/nodemailer](https://github.com/nodemailer/nodemailer) | SMTP and provider-based email sending for Node.js. | `MIT-0` | 17.7k | [`vendored/nodemailer`](vendored/nodemailer/) | **In this repo** |
| [resend/resend-python](https://github.com/resend/resend-python) | Official Resend SDK for transactional email, batch sending, and webhooks. | `MIT` | 134 | [`vendored/resend-python`](vendored/resend-python/) | **In this repo** |
| [sendgrid/sendgrid-nodejs](https://github.com/sendgrid/sendgrid-nodejs) | Official SendGrid SDK for transactional email, templates, and webhooks. | `MIT` | 3.1k | [`vendored/sendgrid-nodejs`](vendored/sendgrid-nodejs/) | **In this repo** |
| [mailgun/mailgun-go](https://github.com/mailgun/mailgun-go) | Official Mailgun Go SDK for sending, validation, and events. | `BSD-3-Clause` | 743 | [`vendored/mailgun-go`](vendored/mailgun-go/) | **In this repo** |

### Mail servers and SMTP infrastructure

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [postalserver/postal](https://github.com/postalserver/postal) | Full mail server with SMTP, webhooks, tracking, and multi-organization support. | `MIT` | 17.0k | [`vendored/postal`](vendored/postal/) | **In this repo**; listed as `postalhq/postal` |
| [mailcow/mailcow-dockerized](https://github.com/mailcow/mailcow-dockerized) | Dockerized mail server with SMTP, IMAP, spam filtering, and admin UI. | `GPL-3.0` | 14.0k | - | Link only (licence) |
| [zone-eu/wildduck](https://github.com/zone-eu/wildduck) | Scalable IMAP and SMTP server with user management and spam protection. | `EUPL-1.2` | 2.1k | - | Link only (licence); listed as `postalsys/wildduck` |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
