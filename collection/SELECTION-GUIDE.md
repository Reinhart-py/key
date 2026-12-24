# Selection Guide

Recommendations from the source document, lightly cleaned. They are the document's opinions and were not tested here.
Its licence and star claims can be out of date: use [LINK-ONLY.md](./LINK-ONLY.md) and the category tables for checked licences.

## Full-stack, SaaS and architecture

### Selection notes

The strongest direct-reuse candidates are Open SaaS, the official FastAPI full-stack template, next-forge, and the two ixartz templates for greenfield products. For architecture study, the .NET Clean Architecture repositories and modular-monolith-with-ddd are more complete than most JavaScript examples. For multi-tenant identity, BoxyHQ fills a gap that most SaaS starters handle only superficially.

I excluded thin tutorials, abandoned boilerplates, and repositories whose only value was a README claim. The main gap in this batch is verified production examples for Svelte, Angular, Vue, and PHP outside Laravel; those should be the focus of the next batch rather than adding weaker duplicates here.


## AI agents

### Gaps and cautions

The weakest area is “self-improving agents.” Most repositories that claim self-improvement are research demos or memory systems that learn preferences, not systems that safely rewrite their own policies. Hindsight and Letta are the closest practical implementations through persistent memory and reflection.

Projects that reuse Claude or Gemini consumer account sessions rather than official APIs or OAuth are risky. They can break silently and may violate provider terms. Use the official Claude Agent SDK, Gemini CLI authentication, or supported API keys instead.

For a combined autonomous platform, the strongest starting combinations are LangGraph or OpenAI Agents SDK for orchestration, LiteLLM for routing, Mem0 or Letta for memory, Langfuse for tracing, and OpenSandbox for execution isolation.


## Voice AI and telephony

### Practical selection guidance

For a self-hosted Indian call center, the strongest combination is FreeSWITCH or Asterisk for SIP, AI Native Call Center or Asterisk AI Voice Agent for call control, IndicConformer or SraVaani for Hindi and Indic ASR, and Kokoro, Piper, or Qwen3-TTS for speech synthesis. This avoids per-minute platform fees but requires GPU capacity and telephony operations.

For the fastest production launch, use LiveKit Agents or Pipecat with Twilio, Telnyx, or Exotel, then connect Deepgram or Cartesia for speech and OpenAI or Gemini for reasoning. This provides a managed latency profile and global support, at the cost of usage-based billing and vendor dependence.

The weakest open-source area is turn-taking and barge-in across noisy Indian phone audio. Silero VAD and provider-level interruption detection help, but real deployments still need echo cancellation, jitter handling, and language-specific tuning.


## MCP servers and tooling

### Non-MCP connectors worth considering

These often outperform MCP for production integrations because they solve OAuth, token refresh, multi-tenancy, rate limits, and webhooks as first-class concerns:

For most teams, the best architecture is not “MCP only.” Use official MCP servers for developer tools and local resources, and use an integration platform such as Nango, Composio, or Pipedream for customer-facing SaaS authentication and lifecycle management.


## API integrations

### Selection guidance

For API infrastructure, OpenAPI Generator, APISIX or Kong, Keycloak, and Svix cover the strongest production paths. For customer-facing integrations, Nango and Composio reduce OAuth and credential-management work substantially compared with building each connector manually.

The weakest repositories in this space are unofficial social-media clients. WhatsApp Web automation, LinkedIn scraping libraries, and Instagram private APIs frequently break and can violate platform terms. For production, prefer official Graph APIs, Business APIs, and approved OAuth applications even when the developer experience is worse.


## Payments, billing and ledgers

### Important gaps

Fraud detection, tax calculation, and revenue analytics are better served by specialist services than by most open-source billing repositories. Stripe Radar, Adyen Risk, and Signifyd cover fraud; Stripe Tax, Avalara, and Paddle handle global VAT and GST; PostHog and Metabase cover product and revenue analytics.

For an Indian SaaS, Hyperswitch plus Razorpay, Cashfree, and PayU gives strong routing and failover. Paymux is simpler and includes GST invoicing and UPI AutoPay. For global subscription billing, Lago or Kill Bill paired with Stripe provides the most reusable open-source foundation.


## Authentication and security

### Gaps and practical guidance

CSRF, XSS, and SQL injection protection are usually framework features rather than standalone repositories. Use Django’s built-in protections, Laravel’s middleware and Eloquent bindings, or Helmet and CSRF middleware in Node.js rather than adding a separate library for each.

For a multi-tenant SaaS, the strongest combination is Keycloak or Zitadel for identity, OpenFGA or Cerbos for fine-grained authorization, Infisical or OpenBao for secrets, and Semgrep, Trivy, and Renovate in CI. For a TypeScript product, Better Auth plus OpenFGA covers most authentication and organization-permission needs with less operational overhead.


## Admin and UI

### Practical guidance

For a complete internal admin application, Appsmith or ToolJet provide real backends and CRUD functionality without building a dashboard from scratch. For a customer-facing SaaS admin, satnaing/shadcn-admin or shadboard provide the strongest starting UI, but you must connect authentication, authorization, and data APIs yourself.

The most reusable combination is shadcn/ui with TanStack Table, React Hook Form, Recharts or ECharts, and cmdk. This stack gives you accessible primitives, advanced tables, typed forms, strong charts, and a command palette without locking the application into a single component vendor.


## Visual resources

### Practical guidance

Lucide, Heroicons, Tabler, and Phosphor cover most product UI needs under permissive licenses. Simple Icons and theSVG are best for brand marks, but trademark rules apply even when the SVG license is CC0 or MIT.

For motion, Lottie handles designer-created JSON animations, Rive handles interactive state machines, and Motion or GSAP handle code-driven UI animation. For node editors, React Flow is the safest permissive choice; tldraw is more complete but has commercial licensing terms.


## Documentation

### Best documentation sites to study

These combine strong information architecture with reusable open-source patterns:

For a new API product, Docusaurus or Starlight plus Scalar or Redoc gives a strong open-source baseline. If API reference quality is the priority, Mintlify, ReadMe, or Fern provide better interactive and SDK workflows at commercial cost.


## Commerce

### Practical guidance

For a custom marketplace with modern APIs, Medusa or Vendure plus Stripe Connect provides the cleanest separation of commerce logic and payouts. Spree and Bagisto are stronger when you want marketplace seller onboarding, commissions, and payout ledgers already in the core.

For B2B, OroCommerce and Shopware offer stronger price lists, customer groups, quotes, and approval workflows than most DTC-first platforms. For operational depth, Odoo or ERPNext avoid stitching together inventory, warehouse, accounting, and commerce as separate systems.


## Communication, CRM and marketing

### Practical guidance

Mautic is the only complete open-source marketing automation suite in this list. For teams that mainly need newsletters, Listmonk is dramatically simpler. For customer support and engagement, Chatwoot, FreeScout, Zammad, and Twenty cover different depths of inbox, ticketing, and CRM.

For WhatsApp, the official Cloud API is the safer production path. Baileys, WPPConnect, and Evolution API are useful for internal automation, but they depend on unofficial WhatsApp Web behavior and carry account-ban risk.

For social publishing, Postiz is the strongest modern open-source scheduler. For notification delivery across channels, Novu is the most reusable infrastructure layer.


## Automation and workflows

### Which to pick

- Business automation: Activepieces is the only permissively licensed option among the main visual tools. n8n has the broadest catalog but restricts resale.
- Application workflows with retries and recovery: Temporal for long-running, business-critical work. Hatchet, DBOS or pg-boss if you want a Postgres-only stack. Inngest or Trigger.dev for TypeScript and serverless.
- Data pipelines: Airflow, Dagster, Prefect or Kestra. Kestra's governance features need the Enterprise edition.
- Governance gaps: Free tiers of the visual tools generally lack RBAC and audit logs. Plan to add them externally or buy the enterprise tier.
I did not verify stars, activity or integrations for most rows above, because only the license and star figures cited here came from the search. Rows 6 to 50 rely mainly on my own knowledge of each project.


## Databases, storage and search

### Object and file storage

MinIO's GitHub repository was archived on 25 April 2026 and receives no features, bug fixes or security patches. It entered maintenance mode in December 2025, and free binaries and images stopped earlier. The code is still AGPLv3 and can be forked. The maintained alternatives are:


### Vector databases and RAG retrieval

A benchmark of seven systems found Qdrant fastest at 216 QPS, then pgvector at 154, Chroma at 133, Milvus and Weaviate at about 87 to 88, and LanceDB at 53. The same paper describes Qdrant as filtering-focused and Milvus as separating storage from compute. Treat these as one study's figures, since results depend on workload.


### Notes

- New S3 storage: SeaweedFS is the safest default, RustFS is the closest to MinIO, and Garage suits a few small machines.
- Vector search: Start with pgvector if you already run Postgres. Move to Qdrant when you need heavy filtering or higher throughput, and to Milvus at billion-vector scale.
- Not covered: Hybrid search and RAG retrieval systems, such as LlamaIndex, Haystack and RAGFlow, appear in earlier batches. Data import and export tooling is partly covered by Airbyte, dlt and Debezium (Batch 13 and above).

## DevOps and monitoring

### Notes

- Choosing a PaaS: Coolify has the largest service catalog and works over SSH. Dokploy is the closest alternative if you want Swarm multi-node and Compose-first deploys. CapRover favors stability, and Dokku suits one box and a terminal.
- Docker Swarm risk: One source calls CapRover's Swarm clustering fragile beyond a few nodes.
- Complete self-hosted stack: Gitea or GitLab, Woodpecker or Actions runners, Argo CD, Traefik or Caddy, Prometheus, Grafana, Loki, SigNoz or Jaeger, Uptime Kuma, and restic.
- Not verified: Docker Compose examples, Nginx configs and domain management are patterns rather than single repositories. I did not cover them separately.

## Testing and code quality

### AI code review

PR-Agent is MIT-licensed, community-maintained and runs on GitHub, GitLab, Bitbucket, Azure DevOps and Gitea with your own model key. Kodus was named the most complete open-source option in August 2026, with an AGPL-3.0 core, Docker or Helm self-hosting and bring-your-own-key models. CodeRabbit is closed-source SaaS, and self-hosting it needs the custom-priced Enterprise plan.


### Notes

- Typical 2026 stack: Vitest with Browser Mode for unit and component tests, and Playwright for E2E. One guide describes this pairing as the new standard.
- Gaps: Memory-leak detection, runtime profiling and repository-quality scoring are covered only partly here. Examples are clinic.js, py-spy, pprof and OpenSSF Scorecard. I did not research them in this batch.
- Complete platform: SonarQube plus Semgrep and Renovate, with Codecov for coverage, is the closest open-source quality suite. Kodus or PR-Agent add AI review.
