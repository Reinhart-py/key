# Transactional Email, Templates & Local Testing

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/email/` · **Tags**: `email`, `smtp`, `resend`, `react-email`, `nodemailer`, `mailpit`

Transactional email APIs, React Email templates, Nodemailer SMTP transport, and Mailpit local sandbox.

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

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
