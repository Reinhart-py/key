# SaaS Integrations & Connectors

> **Domain**: Data & Backend · **Path**: `data-and-backend/integrations/` · **Tags**: `sdk`, `oauth`, `connectors`, `google`, `microsoft`, `slack`

Official SDKs and embedded integration platforms.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| GitHub | [octokit/octokit.js](https://github.com/octokit/octokit.js) ([local](vendored/octokit.js/)) | Official REST + GraphQL client |
| Google Workspace | [googleapis/google-api-nodejs-client](https://github.com/googleapis/google-api-nodejs-client) ([local](../../business-operations/marketing-and-social/vendored/google-api-nodejs-client/)) | Official, OAuth and service accounts |
| Slack | [slackapi/python-slack-sdk](https://github.com/slackapi/python-slack-sdk) ([local](vendored/python-slack-sdk/)) | Official, retries and async |
| Many SaaS tools for AI agents | [ComposioHQ/composio](https://github.com/ComposioHQ/composio) ([local](vendored/composio/)) | Managed auth and triggers |
| AWS | [aws/aws-sdk-js-v3](https://github.com/aws/aws-sdk-js-v3) ([local](vendored/aws-sdk-js-v3/)) | Modular official SDK |

## How It Works

```mermaid
sequenceDiagram
  User->>App: Connect account
  App->>Provider: OAuth (state + PKCE)
  Provider-->>App: Code, then tokens
  App->>App: Encrypt and store per tenant
  App->>Provider: API call (refresh on expiry)
```

## Dependencies & Prerequisites

- OAuth app credentials per provider, kept in a secret store
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls data-and-backend/integrations/vendored
cat data-and-backend/integrations/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

36 resources from the source collection, 21 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Event-driven, serverless, and multi-tenant systems

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | TypeScript workflow automation with hundreds of integrations, webhooks, queues, and a visual editor. | `Sustainable Use` | 215.4k | - | Link only (licence) |

### Complete integration platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [ComposioHQ/composio](https://github.com/ComposioHQ/composio) | 500+ tool integrations with authentication, tool calling, triggers, and agent frameworks. | `MIT` | 31.7k | [`vendored/composio`](vendored/composio/) | **In this repo** |
| [ArcadeAI/arcade-mcp](https://github.com/ArcadeAI/arcade-mcp) | Tool-calling platform with per-user auth, permissions, audit logs, and framework SDKs. | `MIT` | 1.1k | [`vendored/arcade-mcp`](vendored/arcade-mcp/) | **In this repo**; listed as `ArcadeAI/arcade-ai` |
| [PipedreamHQ/pipedream](https://github.com/PipedreamHQ/pipedream) | Workflow and connector platform with thousands of APIs, OAuth handling, and event sources. | `Pipedream Source Available` | 11.8k | - | Link only (licence) |
| [NangoHQ/nango](https://github.com/NangoHQ/nango) | Embedded integration platform with OAuth, credential management, syncs, and hundreds of APIs. | `Elastic-2.0` | 13.6k | - | Link only (licence) |

### Non-MCP connectors worth considering

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [Zapier](https://zapier.com/) | Zapier has the broadest SaaS connector coverage and now exposes MCP access, but execution is hosted and usage-priced. | - | - | - | Hosted service or external site |
| [Merge.dev](https://merge.dev/) | Merge.dev provides unified APIs for HR, payroll, accounting, CRM, and ticketing, normalizing many vendors behind one schema. | - | - | - | Hosted service or external site |
| [Unified.to](https://unified.to/) | Unified.to offers similar embedded integrations with a strong multi-tenant authentication model. | - | - | - | Hosted service or external site |
| [Workato](https://www.workato.com/) | Workato and Make provide enterprise workflow automation with mature connectors and governance. | - | - | - | Hosted service or external site |
| [Make](https://www.make.com/) | Workato and Make provide enterprise workflow automation with mature connectors and governance. | - | - | - | Hosted service or external site |

### Universal integration and connector platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [zapier/zapier-platform](https://github.com/zapier/zapier-platform) | SDK and CLI for building Zapier integrations. | `Zapier Platform terms` | 581 | - | Link only (licence) |
| [merge-api/merge-python-client](https://github.com/merge-api/merge-python-client) | Unified APIs for HR, payroll, accounting, CRM, and ticketing. | `Merge SDK licence` | 15 | - | Link only (licence) |
| [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | Data integration platform with hundreds of connectors and a connector development kit. | `Elastic-2.0` | 22.6k | - | Link only (licence) |

### Google, Microsoft, and developer platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [googleapis/google-api-python-client](https://github.com/googleapis/google-api-python-client) | Official Python client for Google APIs including Drive, Gmail, Calendar, YouTube, and Maps. | `Apache-2.0` | 9.0k | [`vendored/google-api-python-client`](vendored/google-api-python-client/) | **In this repo** |
| [microsoftgraph/msgraph-sdk-python](https://github.com/microsoftgraph/msgraph-sdk-python) | Official Microsoft Graph SDK for users, mail, calendar, files, and Teams. | `MIT` | 639 | [`vendored/msgraph-sdk-python`](vendored/msgraph-sdk-python/) | **In this repo** |
| [octokit/octokit.js](https://github.com/octokit/octokit.js) | Official GitHub REST and GraphQL client with pagination, retries, and auth strategies. | `MIT` | 7.9k | [`vendored/octokit.js`](vendored/octokit.js/) | **In this repo** |
| [python-gitlab/python-gitlab](https://github.com/python-gitlab/python-gitlab) | GitLab REST API client covering projects, issues, merge requests, and pipelines. | `LGPL-3.0` | 2.5k | - | Link only (licence) |
| [slackapi/python-slack-sdk](https://github.com/slackapi/python-slack-sdk) | Official Slack SDK for Web API, events, sockets, OAuth, and Block Kit. | `MIT` | 4.0k | [`vendored/python-slack-sdk`](vendored/python-slack-sdk/) | **In this repo** |
| [wwebjs/whatsapp-web.js](https://github.com/wwebjs/whatsapp-web.js) | WhatsApp Web automation through a headless browser. | `Apache-2.0` | 23.1k | [`vendored/whatsapp-web.js`](vendored/whatsapp-web.js/) | **In this repo**; listed as `pedroslopez/whatsapp-web.js` |
| [meta/facebook-python-business-sdk](https://github.com/meta/facebook-python-business-sdk) | Meta Graph API client for ads, pages, Instagram, and business assets. | `Meta Platform licence` | 1.6k | - | Link only (licence); listed as `facebook/facebook-python-business-sdk` |
| [tweepy/tweepy](https://github.com/tweepy/tweepy) | X/Twitter API client with OAuth 1.0a and 2.0, streaming, and pagination. | `MIT` | 11.2k | [`vendored/tweepy`](vendored/tweepy/) | **In this repo** |

### Commerce, payments, communication, and files

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [stripe/stripe-node](https://github.com/stripe/stripe-node) | Official Stripe SDK for payments, subscriptions, invoices, tax, identity, and webhooks. | `MIT` | 4.6k | [`vendored/stripe-node`](../../commerce/payment-gateways/vendored/stripe-node/) | **In this repo** |
| [Shopify/shopify-api-js](https://github.com/Shopify/shopify-api-js) | Official Shopify app SDK with OAuth, sessions, webhooks, and REST/GraphQL clients. | `MIT` | 950 | [`vendored/shopify-api-js`](vendored/shopify-api-js/) | **In this repo**; archived upstream |
| [twilio/twilio-node](https://github.com/twilio/twilio-node) | Official Twilio SDK for SMS, voice, WhatsApp, Verify, and programmable messaging. | `MIT` | 1.5k | [`vendored/twilio-node`](../../messaging/sms-telephony/vendored/twilio-node/) | **In this repo** |
| [sendgrid/sendgrid-python](https://github.com/sendgrid/sendgrid-python) | Official SendGrid client for transactional email, templates, and webhooks. | `MIT` | 1.6k | [`vendored/sendgrid-python`](vendored/sendgrid-python/) | **In this repo** |
| [resend/resend-node](https://github.com/resend/resend-node) | Modern email API SDK with React Email support, batch sending, and webhooks. | `MIT` | 996 | [`vendored/resend-node`](vendored/resend-node/) | **In this repo** |
| [cloudinary/cloudinary_npm](https://github.com/cloudinary/cloudinary_npm) | Image and video upload, transformation, optimization, and delivery. | `MIT` | 673 | [`vendored/cloudinary_npm`](vendored/cloudinary_npm/) | **In this repo** |
| [aws/aws-sdk-js-v3](https://github.com/aws/aws-sdk-js-v3) | Modular AWS SDK for S3, SES, SQS, Lambda, and other services. | `Apache-2.0` | 3.7k | [`vendored/aws-sdk-js-v3`](vendored/aws-sdk-js-v3/) | **In this repo** |
| [googleapis/google-cloud-python](https://github.com/googleapis/google-cloud-python) | Official Python clients for Cloud Storage, Pub/Sub, BigQuery, and other GCP services. | `Apache-2.0` | 5.4k | [`vendored/google-cloud-python`](vendored/google-cloud-python/) | **In this repo** |

### Documents, meetings, tax, shipping, and identity

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [docusign/docusign-esign-node-client](https://github.com/docusign/docusign-esign-node-client) | Official DocuSign eSignature SDK with OAuth, envelopes, templates, and webhooks. | `MIT` | 156 | [`vendored/docusign-esign-node-client`](vendored/docusign-esign-node-client/) | **In this repo** |
| [Stirling-Tools/Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF) | Self-hosted PDF processing: merge, split, convert, OCR, sign, and redact. | `MIT` | 99.7k | [`vendored/Stirling-PDF`](vendored/Stirling-PDF/) | **In this repo** |
| [zoom/zoom-sdk-electron](https://github.com/zoom/zoom-sdk-electron) | Official Zoom Meeting SDK for embedding meetings in Electron apps. | `Custom (see upstream)` | 95 | - | Link only (licence); archived upstream |
| [stripe/stripe-python](https://github.com/stripe/stripe-python) | Python Stripe SDK, including Tax, Identity, Billing, and payment APIs. | `MIT` | 2.1k | [`vendored/stripe-python`](vendored/stripe-python/) | **In this repo** |
| [goshippo/shippo-python-sdk](https://github.com/goshippo/shippo-python-sdk) | Multi-carrier shipping rates, labels, tracking, and address validation. | `MIT` | 18 | [`vendored/shippo-python-sdk`](vendored/shippo-python-sdk/) | **In this repo**; listed as `goshippo/shippo-python` |
| [lineofflight/frankfurter](https://github.com/lineofflight/frankfurter) | Free currency exchange-rate API backed by European Central Bank data. | `MIT` | 2.2k | [`vendored/frankfurter`](vendored/frankfurter/) | **In this repo** |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | Web scraping, crawling, search, and structured extraction API. | `AGPL-3.0` | 223.7k | - | Link only (licence) |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
