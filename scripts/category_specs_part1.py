"""Category specifications (Part 1: Awesome Indexes, Messaging, Commerce)."""

CATEGORIES_PART_1 = {
    "awesome-indexes": {
        "title": "Awesome Indexes & Machine-Readable Discovery",
        "domain": "Discovery",
        "tags": ["awesome-lists", "self-hosted", "catalog", "json", "csv", "discovery"],
        "summary": "Master curated indexes and machine-readable software catalogs for AI coding agents and developers.",
        "when_to_use": (
            "| Resource | Best For | Format | License |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| `sindresorhus/awesome` | Broad domain discovery across all software ecosystems | Markdown | CC0-1.0 |\n"
            "| `awesome-selfhosted` | Evaluating deployable self-hosted open-source applications | Markdown | CC-BY-SA-3.0 |\n"
            "| `awesome-self-hosted-apps` | Programmatic filtering of 4,815 apps across 42 categories | CSV / JSON | CC-BY-4.0 |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  A[\"Developer / AI Agent Need\"] --> B[\"CATALOG.json (Local Warehouse)\"]\n"
            "  B -->|Found locally| C[\"Vendored Code / Config / Schema\"]\n"
            "  B -->|Need broader ecosystem| D[\"awesome-self-hosted-apps (4,815 JSON/CSV)\"]\n"
            "  D --> E[\"scripts/search_apps.py\"]\n"
            "  B -->|Need niche domain index| F[\"sindresorhus/awesome\"]"
        ),
        "dependencies": ["Python 3.10+ (for `scripts/search_apps.py` CLI search)"],
        "quickstart": (
            "```bash\n"
            "# Search 4,815 self-hosted apps locally by keyword, category, or license\n"
            "python awesome-indexes/scripts/search_apps.py invoice --license MIT\n"
            "python awesome-indexes/scripts/search_apps.py crm --limit 10\n"
            "```"
        ),
        "local_artifacts": [
            ("scripts/search_apps.py", "CLI tool to query the 4,815-app JSON dataset locally"),
            ("vendored/awesome/", "Vendored `sindresorhus/awesome` master index (`CC0-1.0`)"),
            ("vendored/awesome-self-hosted-apps/", "Vendored `awesome-self-hosted-apps` CSV & JSON dataset (`CC-BY-4.0`)"),
        ],
        "repos": [
            "sindresorhus/awesome",
            "awesome-selfhosted/awesome-selfhosted",
            "stack127labs/awesome-self-hosted-apps",
        ],
        "external_links": [],
    },
    "messaging/whatsapp": {
        "title": "WhatsApp Business & Cloud API",
        "domain": "Messaging & Social Platforms",
        "tags": ["whatsapp", "meta-cloud-api", "webhooks", "flows", "templates", "pywa", "nodejs", "python"],
        "summary": "Official WhatsApp Cloud API reference app (Jasper's Market), SDK examples, and webhook verification.",
        "when_to_use": (
            "| Approach | Production Safe? | Best For | Tradeoffs |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **WhatsApp Cloud API** (Official) | **Yes** | Production customer messaging, OTPs, catalogs, Flows | Requires Meta Business verification & per-conversation pricing |\n"
            "| **PyWa / whatsapp-api-js / Java API** | **Yes** (wraps Cloud API) | Rapid Python/TS/Java integration with typed webhooks | Thin SDK over Meta Cloud API |\n"
            "| **Baileys / whatsapp-web.js** | **No (Ban Risk)** | Local prototypes, personal automation experiments | Unofficial Web protocol; violates WhatsApp ToS for commercial use |"
        ),
        "diagram": (
            "sequenceDiagram\n"
            "  participant User as WhatsApp User\n"
            "  participant Meta as Meta Cloud API\n"
            "  participant App as Your Webhook Server\n"
            "  User->>Meta: Sends message / clicks Flow button\n"
            "  Meta->>App: POST /webhook (X-Hub-Signature-256)\n"
            "  App->>App: Verify HMAC-SHA256 & enqueue job\n"
            "  App-->>Meta: 200 OK (fast <5s ack)\n"
            "  App->>Meta: POST /{phone-number-id}/messages"
        ),
        "dependencies": ["Meta Developer App & WhatsApp Business Account (WABA)", "HTTPS webhook endpoint (ngrok/Cloudflare Tunnel locally)", "Node.js 20+ or Python 3.11+"],
        "quickstart": (
            "```bash\n"
            "# 1. Explore the official complete reference app (messages, webhooks, flows)\n"
            "cd messaging/whatsapp/examples/jaspers-market\n"
            "npm install\n\n"
            "# 2. Copy webhook HMAC verification helper into your backend\n"
            "# See: messaging/whatsapp/configs/webhook-verifier.ts\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/jaspers-market/", "Complete official Meta Jasper's Market sample app (`Apache-2.0`)"),
            ("examples/pywa-examples/", "PyWa Python Cloud API examples (`MIT`)"),
            ("examples/whatsapp-api-js/", "TypeScript Cloud API examples (`MIT`)"),
            ("examples/whatsapp-business-sdk/", "Node/TS Cloud API SDK with integration tests (`MIT`)"),
            ("examples/meta-openapi/", "Official Meta / WhatsApp OpenAPI specifications (`MIT`)"),
            ("configs/webhook-verifier.ts", "Clean-room `X-Hub-Signature-256` & challenge verifier"),
        ],
        "repos": [
            "fbsamples/whatsapp-business-jaspers-market",
            "meta/openapi",
            "Secreto31126/whatsapp-api-js",
            "MarcosNicolau/whatsapp-business-sdk",
            "david-lev/pywa",
            "Bindambc/whatsapp-business-java-api",
            "WhiskeySockets/Baileys",
            "pedroslopez/whatsapp-web.js",
            "awelist/awesome-whatsapp",
            "check-ai/receevi",
        ],
        "external_links": [
            ("WhatsApp Cloud API Docs", "https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started"),
            ("WhatsApp Docs llms.txt (AI Agents)", "https://developers.facebook.com/documentation/business-messaging/whatsapp/llms.txt"),
        ],
    },
    "messaging/meta": {
        "title": "Meta Platform & Graph Webhooks",
        "domain": "Messaging & Social Platforms",
        "tags": ["meta", "graph-api", "webhooks", "oauth", "marketing-api"],
        "summary": "Shared Meta Graph API authentication, webhook subscription handshakes, and cross-platform SDKs.",
        "when_to_use": (
            "| Need | Recommended Choice |\n"
            "| :--- | :--- |\n"
            "| Node.js Ads / Business integrations | `facebook-nodejs-business-sdk` |\n"
            "| Lightweight Go Graph API client | `huandu/facebook` (`MIT`) |\n"
            "| Shared webhook signature verification | `messaging/whatsapp/configs/webhook-verifier.ts` |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Client[\"App Server\"] -->|OAuth / System User Token| Graph[\"Meta Graph API v21+\"]\n"
            "  Graph -->|Signed Webhook Events| Webhook[\"POST /webhooks/meta\"]\n"
            "  Webhook -->|Verify X-Hub-Signature-256| Queue[\"Async Event Processor\"]"
        ),
        "dependencies": ["Meta App ID & App Secret", "Long-lived System User Access Token"],
        "quickstart": (
            "```bash\n"
            "# Inspect vendored Go Graph API SDK\n"
            "ls messaging/meta/examples/facebook-go-sdk\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/facebook-go-sdk/", "Go Facebook/Meta Graph API SDK core & docs (`MIT`)"),
        ],
        "repos": [
            "facebook/facebook-nodejs-business-sdk",
            "huandu/facebook",
        ],
        "external_links": [
            ("Meta Graph API Docs", "https://developers.facebook.com/docs/graph-api/"),
            ("Meta Webhooks Docs", "https://developers.facebook.com/docs/graph-api/webhooks"),
        ],
    },
    "messaging/facebook": {
        "title": "Facebook Graph API & Page Integrations",
        "domain": "Messaging & Social Platforms",
        "tags": ["facebook", "pages", "messenger", "python", "graph-api"],
        "summary": "Facebook Graph API Python SDK, Page publishing, and Messenger webhook patterns.",
        "when_to_use": (
            "| Use Case | Recommended Choice |\n"
            "| :--- | :--- |\n"
            "| Python Graph API scripting & Page insights | `mobolic/facebook-sdk` (`Apache-2.0`) |\n"
            "| Node.js Business / Ads / Catalogs | `facebook-nodejs-business-sdk` (see [Meta](../meta/README.md)) |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  App[\"Backend Service\"] -->|Page Access Token| PageAPI[\"Graph API /me/feed & /messages\"]\n"
            "  PageAPI -->|Page Webhook Events| Handler[\"Webhook Handler\"]"
        ),
        "dependencies": ["Python 3.9+ or Node.js 18+", "Facebook Page permissions (`pages_manage_posts`, `pages_messaging`)"],
        "quickstart": (
            "```bash\n"
            "ls messaging/facebook/examples/facebook-sdk-python/examples\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/facebook-sdk-python/", "Python Facebook Graph SDK & examples (`Apache-2.0`)"),
            ("examples/lead-ads-webhook-sample/", "Official Meta Lead Ads webhook C# / AWS SAM sample (`MIT`, archived)"),
            ("examples/meta-lead-ads-sync/", "Self-hosted Node.js Meta Lead Ads webhook service (`MIT`)"),
        ],
        "repos": [
            "mobolic/facebook-sdk",
            "fbsamples/lead-ads-webhook-sample",
            "saizul/meta-lead-ads-sync",
            "kazimshah39/facebook-leads-to-crm-forwarder",
        ],
        "external_links": [
            ("Graph API Overview", "https://developers.facebook.com/docs/graph-api/"),
        ],
    },
    "messaging/instagram": {
        "title": "Instagram Platform & Messaging",
        "domain": "Messaging & Social Platforms",
        "tags": ["instagram", "graph-api", "dm-automation", "reels", "php", "python"],
        "summary": "Instagram Business Platform docs, media publishing, and DM/comment webhook automation.",
        "when_to_use": (
            "| Need | Recommended Choice |\n"
            "| :--- | :--- |\n"
            "| Official Instagram Business publishing & DM webhooks | Instagram Platform API (Graph API) |\n"
            "| PHP Graph API integration | `amirsarhang/instagram-php-sdk` (`MIT`) |\n"
            "| Python Instagram API client | `Inoue-AI/Inoue-AI-Instagram-SDK` (`MIT`) |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  IG[\"Instagram Professional Account\"] -->|Webhook: comments / messages| Server[\"API Server\"]\n"
            "  Server -->|POST /ig-user-id/media + media_publish| Graph[\"Instagram Graph API\"]"
        ),
        "dependencies": ["Instagram Professional/Business account linked to a Meta App"],
        "quickstart": (
            "```bash\n"
            "ls messaging/instagram/examples/instagram-php-sdk\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/instagram-php-sdk/", "Instagram PHP SDK & examples (`MIT`)"),
        ],
        "repos": [
            "amirsarhang/instagram-php-sdk",
            "Inoue-AI/Inoue-AI-Instagram-SDK",
        ],
        "external_links": [
            ("Instagram Platform Docs", "https://developers.facebook.com/docs/instagram-platform"),
        ],
    },
    "messaging/telegram": {
        "title": "Telegram Bots & Mini Apps",
        "domain": "Messaging & Social Platforms",
        "tags": ["telegram", "bot-api", "grammy", "telegraf", "aiogram", "typescript", "python"],
        "summary": "Production Telegram bot frameworks (grammY, Telegraf, aiogram) with async webhook & polling examples.",
        "when_to_use": (
            "| Stack | Recommended Framework | License | Why |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| TypeScript / Node.js / Edge | `grammY` or `Telegraf` | MIT | First-class TypeScript types, middleware, serverless webhooks |\n"
            "| Python (permissive MIT) | `aiogram` | MIT | Modern asyncio, FSM routers, webhook support |\n"
            "| Python (copyleft) | `python-telegram-bot` | GPL-3.0 | Mature ecosystem; link/install via pip only if GPL fits |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  TG[\"Telegram Bot API\"] -->|Webhook HTTPS or Long Polling| Router[\"aiogram / grammY Router\"]\n"
            "  Router --> Cmd[\"Command & Callback Handlers\"]\n"
            "  Router --> FSM[\"Redis/Valkey FSM State\"]"
        ),
        "dependencies": ["Bot token from `@BotFather`", "Node.js 18+ or Python 3.10+"],
        "quickstart": (
            "```bash\n"
            "# Python async examples (aiogram, MIT)\n"
            "ls messaging/telegram/examples/aiogram-examples/examples\n\n"
            "# TypeScript examples (Telegraf, MIT)\n"
            "ls messaging/telegram/examples/telegraf-examples/docs/examples\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/aiogram-examples/", "aiogram 3.x async Python bot examples (`MIT`)"),
            ("examples/telegraf-examples/", "Telegraf Node/TS bot examples (`MIT`)"),
        ],
        "repos": [
            "grammyjs/grammY",
            "telegraf/telegraf",
            "aiogram/aiogram",
            "python-telegram-bot/python-telegram-bot",
            "ebertti/awesome-telegram",
        ],
        "external_links": [
            ("Telegram Bot API Docs", "https://core.telegram.org/bots/api"),
        ],
    },
    "messaging/discord": {
        "title": "Discord Bots & Slash Commands",
        "domain": "Messaging & Social Platforms",
        "tags": ["discord", "slash-commands", "bots", "nodejs", "python", "go", "dotnet"],
        "summary": "Discord Gateway & Interaction bot examples across Python (`discord.py`), Go (`discordgo`), JS, and .NET.",
        "when_to_use": (
            "| Language | Recommended SDK | License |\n"
            "| :--- | :--- | :--- |\n"
            "| JavaScript / TypeScript | `discord.js` | Apache-2.0 |\n"
            "| Python | `discord.py` | MIT |\n"
            "| Go | `discordgo` | BSD-3-Clause |\n"
            "| C# / .NET | `Discord.Net` | MIT |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  GW[\"Discord Gateway WebSocket / Interactions HTTP\"] --> Bot[\"Bot Client\"]\n"
            "  Bot --> Slash[\"Slash Commands & Modals\"]\n"
            "  Bot --> Events[\"Guild / Message Listeners\"]"
        ),
        "dependencies": ["Discord Application & Bot Token", "Message Content / Guild Intents enabled when needed"],
        "quickstart": (
            "```bash\n"
            "ls messaging/discord/examples/discord-py-examples/examples\n"
            "ls messaging/discord/examples/discordgo-examples/examples\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/discord-py-examples/", "discord.py cogs, slash commands, and views (`MIT`)"),
            ("examples/discordgo-examples/", "discordgo Go bot examples (`BSD-3-Clause`)"),
        ],
        "repos": [
            "discordjs/discord.js",
            "Rapptz/discord.py",
            "discord-net/Discord.Net",
            "bwmarrin/discordgo",
            "jacc/awesome-discord",
        ],
        "external_links": [],
    },
    "messaging/email": {
        "title": "Transactional Email, Templates & Local Testing",
        "domain": "Messaging & Social Platforms",
        "tags": ["email", "smtp", "resend", "react-email", "nodemailer", "mailpit"],
        "summary": "Transactional email APIs, React Email templates, Nodemailer SMTP transport, and Mailpit local sandbox.",
        "when_to_use": (
            "| Component | Recommended Tool | Why |\n"
            "| :--- | :--- | :--- |\n"
            "| Managed Email API | `Resend` | Modern DX, webhooks, domain verification |\n"
            "| SMTP Library | `Nodemailer` | Universal Node.js SMTP / OAuth2 client |\n"
            "| HTML Templates | `React Email` | Componentized TSX emails tested across clients |\n"
            "| Local Dev Sink | `Mailpit` | Zero-risk local SMTP trap + web inbox on port 8025 |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  App[\"App Backend\"] --> Render[\"React Email (.tsx -> HTML)\"]\n"
            "  Render --> Dev{\"Environment?\"}\n"
            "  Dev -->|Local / CI| Mailpit[\"Mailpit SMTP :1025 -> UI :8025\"]\n"
            "  Dev -->|Production| Resend[\"Resend API / SMTP Relay\"]"
        ),
        "dependencies": ["Docker (for Mailpit)", "Node.js 18+ (for React Email / Nodemailer)"],
        "quickstart": (
            "```bash\n"
            "# Start local Mailpit SMTP + Web UI (http://localhost:8025)\n"
            "docker compose -f messaging/email/configs/docker-compose.mailpit.yml up -d\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/docker-compose.mailpit.yml", "Mailpit local SMTP server & web UI (`MIT`)"),
            ("examples/react-email-templates/", "React Email `.tsx` transactional email templates (`MIT`)"),
            ("examples/nodemailer-examples/", "Nodemailer SMTP & OAuth2 examples (`MIT-0`)"),
        ],
        "repos": [
            "resend/resend-node",
            "resend/react-email",
            "nodemailer/nodemailer",
            "axllent/mailpit",
        ],
        "external_links": [],
    },
    "messaging/sms-telephony": {
        "title": "SMS & Voice Telephony",
        "domain": "Messaging & Social Platforms",
        "tags": ["sms", "voice", "telephony", "twilio", "vonage", "otp", "india-dlt"],
        "summary": "Programmable SMS, OTP, and voice calling SDKs (Twilio, Vonage) with regional gateway notes.",
        "when_to_use": (
            "| Provider | Best For | Notes |\n"
            "| :--- | :--- | :--- |\n"
            "| `Twilio` | Global SMS, Verify OTP, programmable voice | Mature Node SDK & webhook TwiML |\n"
            "| `Vonage` | Global SMS/Voice & Verify API | Apache-2.0 Node SDK |\n"
            "| `MSG91 / Gupshup` | India DLT-compliant OTPs & regional SMS | Note: cited GitHub links `Wireload/smsg91-php` and `gupshup/gupshup-node` returned 404; use official vendor REST APIs/SDKs |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  API[\"App Service\"] -->|REST Call| Provider[\"Twilio / Vonage / Regional Gateway\"]\n"
            "  Provider -->|SMS / Voice| User[\"End User Phone\"]\n"
            "  Provider -->|Delivery Status Webhook| API"
        ),
        "dependencies": ["Provider Account SID & Auth Token", "DLT registration (required for India A2P SMS)"],
        "quickstart": (
            "```bash\n"
            "ls messaging/sms-telephony/examples/twilio-examples/examples\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/twilio-examples/", "Twilio Node.js SMS, Voice & webhook examples (`MIT`)"),
        ],
        "repos": [
            "twilio/twilio-node",
            "Vonage/vonage-node-sdk",
            "Wireload/smsg91-php",
            "gupshup/gupshup-node",
        ],
        "external_links": [],
    },
    "commerce/payment-gateways": {
        "title": "Payment Gateways & Webhook Verification",
        "domain": "Commerce & Business Apps",
        "tags": ["payments", "stripe", "razorpay", "paypal", "payu", "upi", "webhooks", "hmac"],
        "summary": "Stripe, Razorpay, and PayPal SDK examples plus production HMAC-SHA256 webhook signature verifiers.",
        "when_to_use": (
            "| Gateway | Best For | Key Strength |\n"
            "| :--- | :--- | :--- |\n"
            "| **Stripe** | Global cards, SaaS subscriptions, Connect | Best-in-class API, Checkout, Billing |\n"
            "| **Razorpay** | India UPI, NetBanking, RuPay, cards, mandates | Essential for Indian SaaS & marketplaces |\n"
            "| **PayPal** | Global consumer wallet checkout | High buyer trust in US/EU |\n"
            "| **PayU** | India & emerging markets gateway | Alternative Indian payment aggregator |"
        ),
        "diagram": (
            "sequenceDiagram\n"
            "  participant Client as Frontend Checkout\n"
            "  participant Server as Backend API\n"
            "  participant PG as Stripe / Razorpay\n"
            "  Client->>Server: POST /checkout/create-order\n"
            "  Server->>PG: Create Order / Checkout Session\n"
            "  PG-->>Client: Order ID / Session URL\n"
            "  Client->>PG: Complete UPI / Card Payment\n"
            "  PG->>Server: POST /webhooks/payments (HMAC Signature)\n"
            "  Server->>Server: Verify Signature + Idempotency Check -> Fulfill"
        ),
        "dependencies": ["Test API keys & Webhook Signing Secret", "Raw request body preserved for HMAC verification"],
        "quickstart": (
            "```bash\n"
            "# Inspect unified Stripe + Razorpay HMAC verification helper\n"
            "cat commerce/payment-gateways/examples/webhook-verification.ts\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/webhook-verification.ts", "Unified Razorpay + Stripe HMAC-SHA256 verification helper"),
            ("examples/razorpay-node/", "Razorpay Node.js SDK & examples (`MIT`)"),
            ("examples/razorpay-python/", "Razorpay Python SDK & examples (`MIT`)"),
            ("examples/stripe-node-samples/", "Stripe Node.js examples (`MIT`)"),
            ("examples/stripe-samples/", "7 vendored `stripe-samples` reference apps (`MIT`: checkout, subscriptions, Link, agents, Workers)"),
        ],
        "repos": [
            "razorpay/razorpay-node",
            "razorpay/razorpay-python",
            "stripe/stripe-node",
            "stripe/stripe-python",
            "paypal/paypal-js",
            "stripe-samples/accept-a-payment",
            "stripe-samples/checkout-one-time-payments",
            "stripe-samples/checkout-single-subscription",
            "stripe-samples/subscription-use-cases",
            "stripe-samples/stripe-node-cloudflare-worker-template",
            "stripe-samples/link",
            "stripe-samples/agents",
            "stripe-samples/issuing-treasury",
            "stripe-samples/issuing",
            "stripe-samples/identity",
            "stripe-samples/machine-payments",
            "stripe-samples/crypto-embedded-components-onramp",
            "stripe-samples/push-provisioning-samples",
            "stripe-samples/terminal-apps-on-devices",
            "stripe-samples/webmcp",
            "stripe-samples/samples-list",
            "stripe-samples/sample-ci",
            "stripe-samples/.github",
        ],
        "external_links": [
            ("PayU Developer Docs", "https://docs.payu.in/"),
        ],
    },
    "commerce/ecommerce": {
        "title": "Headless Commerce & Storefronts",
        "domain": "Commerce & Business Apps",
        "tags": ["ecommerce", "headless", "medusa", "saleor", "nextjs-commerce", "storefront", "cart"],
        "summary": "Headless commerce engines (Medusa, Saleor, Spree, Bagisto) and Next.js Commerce storefront template.",
        "when_to_use": (
            "| Platform | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Medusa** | TypeScript / Node.js | MIT (core) | Customizable headless commerce, plugins, Indian Razorpay flows |\n"
            "| **Saleor** | Python / Django / GraphQL | BSD-3-Clause | High-scale GraphQL headless commerce |\n"
            "| **Next.js Commerce** | Next.js / React | MIT | Fast modern storefront reference UI |\n"
            "| **Bagisto / Shopware** | PHP / Laravel / Symfony | MIT | Full-featured storefront + admin ecosystems |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  SF[\"Next.js Storefront\"] -->|REST / GraphQL| Engine[\"Medusa / Saleor Core\"]\n"
            "  Engine --> DB[(\"PostgreSQL\")]\n"
            "  Engine --> Cache[(\"Valkey / Redis\")]\n"
            "  Engine --> PG[\"Razorpay / Stripe\"]"
        ),
        "dependencies": ["Node.js 20+ (Next.js Commerce / Medusa)", "PostgreSQL & Redis/Valkey"],
        "quickstart": (
            "```bash\n"
            "cd commerce/ecommerce/examples/nextjs-commerce\n"
            "npm install\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/nextjs-commerce/", "Complete Vercel Next.js Commerce storefront (`MIT`)"),
        ],
        "repos": [
            "jluterek/awesome-ecommerce",
            "medusajs/medusa",
            "medusajs/examples",
            "saleor/saleor",
            "spree/spree",
            "vendure-ecommerce/vendure",
            "bagisto/bagisto",
            "woocommerce/woocommerce",
            "shopware/shopware",
            "nopCommerce/nopCommerce",
            "vercel/commerce",
        ],
        "external_links": [],
    },
    "commerce/crm": {
        "title": "Customer Relationship Management (CRM)",
        "domain": "Commerce & Business Apps",
        "tags": ["crm", "twenty", "krayin", "contacts", "pipelines", "postgresql"],
        "summary": "Multi-tenant CRM PostgreSQL schema, pipeline modeling, and open-source CRM references (Twenty, Krayin, SuiteCRM, EspoCRM).",
        "when_to_use": (
            "| CRM | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Twenty** | TypeScript / React / NestJS | AGPL-3.0 | Modern Salesforce/HubSpot alternative (self-host via Docker) |\n"
            "| **Krayin** | PHP / Laravel | MIT | Permissive Laravel CRM if you want to fork/extend code |\n"
            "| **EspoCRM / SuiteCRM** | PHP | AGPL-3.0 | Established self-hosted enterprise CRM |"
        ),
        "diagram": (
            "erDiagram\n"
            "  CRM_WORKSPACES ||--o{ CRM_COMPANIES : owns\n"
            "  CRM_COMPANIES ||--o{ CRM_CONTACTS : employs\n"
            "  CRM_PIPELINE_STAGES ||--o{ CRM_DEALS : categorizes\n"
            "  CRM_DEALS ||--o{ CRM_ACTIVITIES : logs"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/crm-core.sql`)"],
        "quickstart": (
            "```bash\n"
            "# Apply reusable multi-tenant CRM schema\n"
            "psql \"$DATABASE_URL\" -f commerce/crm/schemas/crm-core.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/atomic-crm/", "Vendored Atomic CRM: React + shadcn-admin-kit + Supabase starter (`MIT`)"),
            ("schemas/crm-core.sql", "Multi-tenant PostgreSQL schema for Companies, Contacts, Deals, and Activities"),
        ],
        "repos": [
            "sneg55/awesome-open-source-crm",
            "marmelab/atomic-crm",
            "frappe/crm",
            "twentyhq/twenty",
            "krayin/laravel-crm",
            "salesagility/SuiteCRM",
            "espocrm/espocrm",
        ],
        "external_links": [],
    },
    "commerce/erp": {
        "title": "Enterprise Resource Planning (ERP) & Accounting Engines",
        "domain": "Commerce & Business Apps",
        "tags": ["erp", "accounting", "erpnext", "odoo", "aureuserp", "ledgersmb", "hledger", "double-entry", "postgresql"],
        "summary": "Double-entry ledger & inventory SQL schema, AureusERP (`MIT`) plugins/structure, and ERP/accounting references (Odoo, ERPNext, LedgerSMB, hledger, ledger).",
        "when_to_use": (
            "| System | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **AureusERP** | PHP / Laravel / Filament | MIT | Permissive modern Laravel ERP modular plugins |\n"
            "| **ERPNext** | Python / Frappe | GPL-3.0 | Complete open-source ERP, GST/India compliance, manufacturing |\n"
            "| **Odoo** | Python / PostgreSQL | LGPL-3.0 (Community) | Modular ERP & accounting apps |\n"
            "| **LedgerSMB / hledger / ledger** | Perl+PG / Haskell / C++ | GPL-2.0 / GPL-3.0 / BSD-3-Clause | Studying double-entry accounting logic |"
        ),
        "diagram": (
            "erDiagram\n"
            "  ERP_ACCOUNTS ||--o{ ERP_JOURNAL_LINES : records\n"
            "  ERP_JOURNAL_ENTRIES ||--o{ ERP_JOURNAL_LINES : balances\n"
            "  ERP_ITEMS ||--o{ ERP_STOCK_LEDGER : tracks\n"
            "  ERP_WAREHOUSES ||--o{ ERP_STOCK_LEDGER : stores"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/erp-core.sql`)"],
        "quickstart": (
            "```bash\n"
            "# Apply double-entry GL, stock ledger, and invoicing schema\n"
            "psql \"$DATABASE_URL\" -f commerce/erp/schemas/erp-core.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/erp-core.sql", "Double-entry General Ledger, immutable Stock Ledger, and Invoicing schema"),
            ("examples/aureuserp/", "Vendored AureusERP (`MIT`) modular Laravel ERP database migrations & Docker config"),
        ],
        "repos": [
            "aureuserp/aureuserp",
            "frappe/erpnext",
            "odoo/odoo",
            "Dolibarr/dolibarr",
            "axelor/axelor-open-suite",
            "ledgersmb/LedgerSMB",
            "simonmichael/hledger",
            "ledger/ledger",
        ],
        "external_links": [],
    },
    "commerce/hr-and-payroll": {
        "title": "HRMS & India Payroll (PF, ESI, TDS, Leave)",
        "domain": "Commerce & Business Apps",
        "tags": ["hrms", "payroll", "india-payroll", "pf", "esi", "tds", "leave", "frappe-hr", "horilla"],
        "summary": "HR & Payroll PostgreSQL schema (PF/ESI/PT/TDS/Leave) plus Frappe HR, Horilla, and JantaHR references.",
        "when_to_use": (
            "| System | Stack | License | Notes |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Frappe HR** | Python / Frappe | GPL-3.0 | 13+ modules: leave, expense claims, salary structures, tax slabs |\n"
            "| **JantaHR** | Web + Android + Supabase | AGPL-3.0 | India PF, ESI, TDS, PT & labour codes (verify math—new repo) |\n"
            "| **Horilla** | Python / Django | LGPL-2.1 | General open-source HRMS |"
        ),
        "diagram": (
            "erDiagram\n"
            "  HR_EMPLOYEES ||--o{ HR_LEAVE_REQUESTS : submits\n"
            "  HR_EMPLOYEES ||--o{ HR_SALARY_STRUCTURES : assigned\n"
            "  HR_EMPLOYEES ||--o{ HR_PAYSLIPS : receives"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/hr-payroll-india.sql`)"],
        "quickstart": (
            "```bash\n"
            "psql \"$DATABASE_URL\" -f commerce/hr-and-payroll/schemas/hr-payroll-india.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/hr-payroll-india.sql", "Employees, Leave, Salary Structures, and India PF/ESI/PT/TDS Payslips schema"),
        ],
        "repos": [
            "frappe/hrms",
            "devag7/jantahr",
            "horilla-opensource/horilla",
        ],
        "external_links": [],
    },
    "commerce/inventory-and-wms": {
        "title": "Inventory Control & Warehouse Management (WMS)",
        "domain": "Commerce & Business Apps",
        "tags": ["inventory", "wms", "warehouse", "inventree", "modernwms", "greaterwms", "stock"],
        "summary": "Multi-warehouse bin/lot WMS PostgreSQL schema plus InvenTree, ModernWMS, GreaterWMS, Inventoros, and OpenBoxes.",
        "when_to_use": (
            "| System | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **InvenTree** | Python / Django | MIT | Electronic parts, BOMs, and stock control |\n"
            "| **ModernWMS / GreaterWMS** | .NET+Vue / Python+Quasar | Apache-2.0 | Multi-warehouse WMS & barcode flows |\n"
            "| **Inventoros** | Laravel 13 + Inertia + Vue 3 | AGPL-3.0 | Modern multi-warehouse PO/SO/returns/audits |\n"
            "| **OpenBoxes** | Grails / Java | EPL-1.0 | Healthcare & supply-chain stock tracking |"
        ),
        "diagram": (
            "erDiagram\n"
            "  WMS_WAREHOUSES ||--o{ WMS_LOCATIONS : contains\n"
            "  WMS_SKUS ||--o{ WMS_STOCK_QUANTS : stored_in\n"
            "  WMS_LOCATIONS ||--o{ WMS_STOCK_QUANTS : holds\n"
            "  WMS_SKUS ||--o{ WMS_STOCK_MOVES : moves"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/wms-core.sql`)"],
        "quickstart": (
            "```bash\n"
            "psql \"$DATABASE_URL\" -f commerce/inventory-and-wms/schemas/wms-core.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/wms-core.sql", "Warehouses, Bin Locations, SKUs, Lot Quants, and Stock Moves schema"),
        ],
        "repos": [
            "inventree/InvenTree",
            "Inventoros/Inventoros",
            "fjykTec/ModernWMS",
            "GreaterWMS/GreaterWMS",
            "openboxes/openboxes",
        ],
        "external_links": [],
    },
    "commerce/pos-and-billing": {
        "title": "Point of Sale (POS) & India GST Billing",
        "domain": "Commerce & Business Apps",
        "tags": ["pos", "gst", "india-gst", "hsn", "gstr-1", "thermal-printing", "retail"],
        "summary": "India GST POS PostgreSQL schema (HSN/SAC, CGST/SGST/IGST) plus offline-first GST POS references (Posnic, CrizaVoise).",
        "when_to_use": (
            "| Project | Type | License | Key Features |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Posnic** | Web / Offline-first POS | AGPL-3.0 | GST invoices, IGST/CGST/SGST, HSN codes, restaurant tables |\n"
            "| **CrizaVoise** | Desktop POS & GST | AGPL-3.0 | GSTR-1/3B returns, barcode, thermal printing, WhatsApp sharing |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Cart[\"POS Cart + Barcode Scan\"] --> Tax{\"Interstate Supply?\"}\n"
            "  Tax -->|Same State| Intra[\"CGST + SGST Split\"]\n"
            "  Tax -->|Different State| Inter[\"IGST\"]\n"
            "  Intra & Inter --> Inv[\"GST Invoice + Thermal Receipt + GSTR-1\"]"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/india-gst-pos.sql`)"],
        "quickstart": (
            "```bash\n"
            "psql \"$DATABASE_URL\" -f commerce/pos-and-billing/schemas/india-gst-pos.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/india-gst-pos.sql", "Stores (GSTIN), HSN/SAC Products, and CGST/SGST/IGST Invoice schema"),
        ],
        "repos": [
            "posnic/pos",
            "CRIZA-LABS/crizavoise",
        ],
        "external_links": [],
    },
}
