"""Category specifications (Part 2: Identity & Security, Data & Backend, SaaS & Billing)."""

CATEGORIES_PART_2 = {
    "identity-and-security/authentication": {
        "title": "Authentication, SSO & Fine-Grained Authorization",
        "domain": "Identity & Security",
        "tags": ["auth", "sso", "oauth2", "oidc", "rbac", "rebac", "casbin", "openfga", "better-auth", "keycloak"],
        "summary": "Identity platforms (Keycloak, Authentik, Casdoor, Ory Kratos), app auth (Better Auth, Auth.js), and authorization engines (OpenFGA, Casbin).",
        "when_to_use": (
            "| Layer | Recommended Option | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **App Auth (TS)** | `Better Auth` / `Auth.js` | MIT / ISC | Embedded auth, sessions, OAuth, organizations |\n"
            "| **Full IdP / SSO** | `Keycloak` / `Casdoor` / `Ory Kratos` | Apache-2.0 | Enterprise SAML/OIDC, centralized user directory |\n"
            "| **Policy AuthZ (RBAC/ABAC)** | `Casbin` | Apache-2.0 | Multi-tenant role & policy enforcement |\n"
            "| **Relationship AuthZ (ReBAC)** | `OpenFGA` | Apache-2.0 | Google Zanzibar-style document/org sharing permissions |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  User[\"User\"] --> AuthN[\"AuthN: Better Auth / Keycloak / Ory Kratos\"]\n"
            "  AuthN -->|JWT / Session (userId, orgId)| API[\"Backend API\"]\n"
            "  API -->|Check(user, relation, object)| AuthZ[\"AuthZ: OpenFGA / Casbin\"]"
        ),
        "dependencies": ["Docker (for Ory Kratos / Keycloak / OpenFGA)", "PostgreSQL"],
        "quickstart": (
            "```bash\n"
            "# Inspect Casbin RBAC/ABAC/multi-tenant policy models\n"
            "ls identity-and-security/authentication/examples/casbin-models/examples\n\n"
            "# Run Ory Kratos quickstart Docker Compose\n"
            "ls identity-and-security/authentication/examples/ory-kratos-quickstart/contrib/quickstart\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/casbin-models/", "Casbin RBAC, ABAC, ACL, and multi-tenant policy models (`Apache-2.0`)"),
            ("examples/ory-kratos-quickstart/", "Ory Kratos Docker Compose & identity schema quickstart (`Apache-2.0`)"),
            ("examples/openfga-models/", "OpenFGA ReBAC assets & authorization references (`Apache-2.0`)"),
        ],
        "repos": [
            "casdoor/awesome-auth",
            "keycloak/keycloak",
            "goauthentik/authentik",
            "casdoor/casdoor",
            "ory/kratos",
            "nextauthjs/next-auth",
            "better-auth/better-auth",
            "supabase/auth",
            "lucia-auth/lucia",
            "openfga/openfga",
            "casbin/casbin",
            "Permify/permify",
        ],
        "external_links": [],
    },
    "identity-and-security/security": {
        "title": "Application & Supply-Chain Security",
        "domain": "Identity & Security",
        "tags": ["security", "owasp", "gitleaks", "trivy", "semgrep", "sast", "secrets-scanning"],
        "summary": "OWASP references, secret scanning (`gitleaks`), container/dependency vulnerability scanning (`trivy`), and SAST (`semgrep`).",
        "when_to_use": (
            "| Check Type | Tool | License | When to Run |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Secret Scanning** | `Gitleaks` | MIT | Pre-commit hook & every PR |\n"
            "| **Container & SCA Scan** | `Trivy` | Apache-2.0 | CI/CD image & lockfile scan |\n"
            "| **SAST Code Rules** | `Semgrep` | LGPL-2.1 | Every PR for injection / auth flaws |\n"
            "| **Secure Coding Baseline** | `OWASP Top 10 / Cheat Sheets` | CC-BY-SA-4.0 | Architecture & code review |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Commit[\"Git Push / PR\"] --> GL[\"Gitleaks (Secrets)\"]\n"
            "  Commit --> SG[\"Semgrep (SAST)\"]\n"
            "  Build[\"Container Build\"] --> TV[\"Trivy (CVEs & SBOM)\"]\n"
            "  GL & SG & TV --> Gate{\"Pass CI Gate?\"}"
        ),
        "dependencies": ["`gitleaks`, `trivy`, or `semgrep` CLI / GitHub Action"],
        "quickstart": (
            "```bash\n"
            "# Run Gitleaks locally using the vendored default config\n"
            "gitleaks detect --source . --config identity-and-security/security/configs/gitleaks-default/config/gitleaks.toml\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/gitleaks-default/", "Gitleaks default secret-detection rules (`MIT`)"),
        ],
        "repos": [
            "OWASP/CheatSheetSeries",
            "OWASP/Top10",
            "semgrep/semgrep",
            "aquasecurity/trivy",
            "gitleaks/gitleaks",
        ],
        "external_links": [],
    },
    "data-and-backend/databases": {
        "title": "Databases, ORMs & Backend-as-a-Service",
        "domain": "Data & Backend",
        "tags": ["postgresql", "mysql", "sqlite", "valkey", "redis", "clickhouse", "duckdb", "supabase", "prisma", "drizzle"],
        "summary": "Relational, cache, analytical databases, BaaS platforms (Supabase, Appwrite, PocketBase), ORMs, and self-hosted Docker Compose stacks.",
        "when_to_use": (
            "| Need | Recommended Choice | License | Why |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Primary OLTP DB** | `PostgreSQL` | PostgreSQL | Best relational/JSONB/extension ecosystem |\n"
            "| **Cache / Queues** | `Valkey` | BSD-3-Clause | True open-source drop-in Redis replacement |\n"
            "| **OLAP / Embedded Analytics** | `ClickHouse` / `DuckDB` | Apache-2.0 / MIT | Real-time events (ClickHouse) or local Parquet/SQL (DuckDB) |\n"
            "| **BaaS** | `Supabase` / `PocketBase` | Apache-2.0 / MIT | Instant Auth + DB + Storage |\n"
            "| **TypeScript ORM** | `Drizzle ORM` / `Prisma` | Apache-2.0 | Type-safe migrations & queries |"
        ),
        "diagram": (
            "flowchart TB\n"
            "  App[\"Backend Services\"] --> PG[(\"PostgreSQL (OLTP)\")]\n"
            "  App --> VK[(\"Valkey (Cache / PubSub)\")]\n"
            "  App --> CH[(\"ClickHouse / DuckDB (Analytics)\")]"
        ),
        "dependencies": ["Docker & Docker Compose"],
        "quickstart": (
            "```bash\n"
            "# Boot PostgreSQL 17 + Valkey 8 + ClickHouse locally\n"
            "docker compose -f data-and-backend/databases/configs/docker-compose.data-stack.yml up -d\n\n"
            "# Or inspect official self-hosted Supabase Docker stack\n"
            "ls data-and-backend/databases/configs/supabase-docker/docker\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/docker-compose.data-stack.yml", "PostgreSQL 17 + Valkey 8 + ClickHouse Compose stack"),
            ("configs/supabase-docker/", "Official Supabase self-hosted Docker stack (`Apache-2.0`)"),
        ],
        "repos": [
            "postgres/postgres",
            "mysql/mysql-server",
            "sqlite/sqlite",
            "mongodb/mongo",
            "redis/redis",
            "valkey-io/valkey",
            "ClickHouse/ClickHouse",
            "duckdb/duckdb",
            "supabase/supabase",
            "appwrite/appwrite",
            "pocketbase/pocketbase",
            "prisma/prisma",
            "drizzle-team/drizzle-orm",
            "typeorm/typeorm",
            "sqlalchemy/sqlalchemy",
        ],
        "external_links": [],
    },
    "data-and-backend/backend": {
        "title": "REST & Web Backend Frameworks",
        "domain": "Data & Backend",
        "tags": ["fastapi", "hono", "nestjs", "express", "django", "laravel", "spring-boot", "backend"],
        "summary": "Production backend frameworks across Python (FastAPI, DRF), TypeScript (Hono, NestJS, Express), PHP (Laravel), and Java (Spring Boot).",
        "when_to_use": (
            "| Stack | Recommended Framework | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **TypeScript (Edge/Node)** | `Hono` | MIT | Ultra-fast typed APIs on Node, Bun, Cloudflare Workers |\n"
            "| **TypeScript (Enterprise)** | `NestJS` | MIT | Modular DI architecture for large teams |\n"
            "| **Python (Async + OpenAPI)** | `FastAPI` | MIT | AI/ML services, Pydantic validation, auto OpenAPI docs |\n"
            "| **Python / PHP / Java** | `DRF` / `Laravel` / `Spring Boot` | BSD / MIT / Apache-2.0 | Full batteries-included monoliths |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Req[\"HTTP Request\"] --> MW[\"Auth + Rate Limit + Request ID Middleware\"]\n"
            "  MW --> Val[\"Schema Validation (Zod / Pydantic)\"]\n"
            "  Val --> Svc[\"Domain Service Layer\"]\n"
            "  Svc --> Repo[\"DB / Cache\"]"
        ),
        "dependencies": ["Python 3.11+ (`fastapi`, `uvicorn`) or Node.js 20+ (`hono`)"],
        "quickstart": (
            "```bash\n"
            "# Run the minimal FastAPI RFC 9457 starter\n"
            "pip install fastapi uvicorn\n"
            "uvicorn main:app --app-dir data-and-backend/backend/examples/fastapi-starter --reload\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/fastapi-starter/main.py", "FastAPI starter with lifespan, Pydantic v2, and RFC 9457 Problem Details"),
            ("examples/hono-examples/", "Hono TypeScript framework examples (`MIT`)"),
        ],
        "repos": [
            "fastapi/fastapi",
            "nestjs/nest",
            "expressjs/express",
            "encode/django-rest-framework",
            "laravel/laravel",
            "spring-projects/spring-boot",
            "honojs/hono",
        ],
        "external_links": [],
    },
    "data-and-backend/apis": {
        "title": "REST & GraphQL API Design",
        "domain": "Data & Backend",
        "tags": ["rest", "graphql", "openapi", "apollo", "hasura", "yoga", "pothos", "gqlgen", "pagination"],
        "summary": "REST API standards blueprint (OpenAPI 3.1, cursor pagination, RFC 9457 errors, idempotency) and GraphQL server ecosystems.",
        "when_to_use": (
            "| Paradigm | Recommended Tools | Best For |\n"
            "| :--- | :--- | :--- |\n"
            "| **REST (Public / Mobile APIs)** | OpenAPI 3.1 + FastAPI / Hono | Cacheable endpoints, simple webhooks, broad client compatibility |\n"
            "| **GraphQL (TS)** | `GraphQL Yoga` + `Pothos` / `Apollo Server` | Rich nested queries & schema-typed frontend data fetching |\n"
            "| **GraphQL (Go / Instant)** | `gqlgen` / `Hasura` | High-performance Go GraphQL or instant Postgres GraphQL |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Client[\"Web / Mobile / Partner\"] --> GW[\"API Gateway (REST or GraphQL)\"]\n"
            "  GW -->|REST| OpenAPI[\"OpenAPI 3.1 Contract\"]\n"
            "  GW -->|GraphQL| GQL[\"Yoga / Apollo / gqlgen Resolver\"]"
        ),
        "dependencies": ["OpenAPI 3.1 validator or GraphQL runtime"],
        "quickstart": (
            "```bash\n"
            "# Inspect the REST API OpenAPI 3.1 contract blueprint\n"
            "cat data-and-backend/apis/schemas/rest-api-standards.openapi.yaml\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/rest-api-standards.openapi.yaml", "OpenAPI 3.1 starter with cursor pagination, Idempotency-Key, and RFC 9457 errors"),
        ],
        "repos": [
            "marmelab/awesome-rest",
            "chentsulin/awesome-graphql",
            "apollographql/apollo-server",
            "hasura/graphql-engine",
            "graphql-hive/graphql-yoga",
            "hayes/pothos",
            "99designs/gqlgen",
        ],
        "external_links": [],
    },
    "data-and-backend/webhooks": {
        "title": "Reliable Webhooks & Event Delivery",
        "domain": "Data & Backend",
        "tags": ["webhooks", "svix", "standard-webhooks", "hookdeck", "hmac", "retries", "idempotency"],
        "summary": "Standard Webhooks specification & libraries, Svix webhook infrastructure, and Hookdeck local CLI.",
        "when_to_use": (
            "| Need | Tool | License |\n"
            "| :--- | :--- | :--- |\n"
            "| **Sending webhooks (DIY standard)** | `Standard Webhooks` | Apache-2.0 |\n"
            "| **Full webhook delivery engine (retries, portal, DLQ)** | `Svix` | MIT |\n"
            "| **Local tunnel, replay & ingestion queue** | `Hookdeck CLI` | Apache-2.0 |"
        ),
        "diagram": (
            "sequenceDiagram\n"
            "  participant Producer as Your App\n"
            "  participant Dispatcher as Svix / Queue Worker\n"
            "  participant Consumer as Customer Endpoint\n"
            "  Producer->>Dispatcher: Enqueue event (idempotency_key)\n"
            "  Dispatcher->>Consumer: POST (webhook-id, webhook-timestamp, webhook-signature)\n"
            "  Consumer-->>Dispatcher: 2xx OK (or retry with exponential backoff)"
        ),
        "dependencies": ["Raw body middleware before JSON parsing", "Redis/Valkey or DB queue for retries"],
        "quickstart": (
            "```bash\n"
            "# Explore Standard Webhooks multi-language libraries & spec\n"
            "ls data-and-backend/webhooks/examples/standard-webhooks/libraries\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/standard-webhooks/", "Standard Webhooks spec & reference libraries (`Apache-2.0`)"),
        ],
        "repos": [
            "svix/svix-webhooks",
            "standard-webhooks/standard-webhooks",
            "hookdeck/hookdeck-cli",
        ],
        "external_links": [],
    },
    "data-and-backend/documentation": {
        "title": "API Specifications & Developer Documentation",
        "domain": "Data & Backend",
        "tags": ["openapi", "swagger-ui", "redoc", "scalar", "docusaurus", "docs"],
        "summary": "OpenAPI 3.1 examples and interactive documentation generators (Scalar, Redoc, Swagger UI, Docusaurus).",
        "when_to_use": (
            "| Tool | Best For | License |\n"
            "| :--- | :--- | :--- |\n"
            "| `Scalar` | Modern interactive API reference & playground | MIT |\n"
            "| `Redoc` | Clean three-panel OpenAPI documentation | MIT |\n"
            "| `Swagger UI` | Classic interactive OpenAPI try-it-out | Apache-2.0 |\n"
            "| `Docusaurus` | Full product docs, guides, versioning, MDX | MIT |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Spec[\"OpenAPI 3.1 YAML/JSON\"] --> Scalar[\"Scalar / Redoc / Swagger UI\"]\n"
            "  Guides[\"Markdown / MDX Guides\"] --> Docu[\"Docusaurus Static Site\"]"
        ),
        "dependencies": ["OpenAPI 3.0/3.1 spec file"],
        "quickstart": (
            "```bash\n"
            "ls data-and-backend/documentation/examples/openapi-3.1/examples/v3.1\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/openapi-3.1/", "Official OpenAPI 3.1 specification examples (`Apache-2.0`)"),
        ],
        "repos": [
            "OAI/OpenAPI-Specification",
            "swagger-api/swagger-ui",
            "Redocly/redoc",
            "scalar/scalar",
            "facebook/docusaurus",
        ],
        "external_links": [],
    },
    "saas-and-billing/saas": {
        "title": "Multi-Tenant SaaS Starters & Reference Apps",
        "domain": "SaaS & Billing",
        "tags": ["saas", "multi-tenant", "nextjs", "django", "better-auth", "prisma", "calcom"],
        "summary": "Complete MIT Next.js SaaS Starter Kit (Better Auth, Stripe, Prisma, Tailwind) plus Django/React & Cal.com references.",
        "when_to_use": (
            "| Starter / Reference | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Next.js SaaS Starter Kit** | Next.js, Better Auth, Stripe, Prisma, Tailwind | MIT | Launching a TypeScript SaaS on day one |\n"
            "| **SaaS Boilerplate (Apptension)** | React, Django, AWS | MIT | Python/Django + React SaaS with teams & plans |\n"
            "| **Cal.com** | Next.js, Prisma, tRPC | MIT (core) | Studying large-scale multi-tenant orgs & scheduling |"
        ),
        "diagram": (
            "flowchart TB\n"
            "  UI[\"Next.js App Router + Tailwind\"] --> Auth[\"Better Auth (Users + Orgs)\"]\n"
            "  UI --> Billing[\"Stripe / Razorpay Checkout\"]\n"
            "  Auth & Billing --> ORM[\"Prisma / Drizzle -> PostgreSQL\"]"
        ),
        "dependencies": ["Node.js 20+", "PostgreSQL", "Stripe test keys"],
        "quickstart": (
            "```bash\n"
            "cd saas-and-billing/saas/examples/nextjs-saas-starter-kit\n"
            "npm install\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/nextjs-saas-starter-kit/", "Complete Next.js SaaS Starter Kit (`MIT`)"),
        ],
        "repos": [
            "openstarterkit/nextjs-saas-starter-kit",
            "apptension/saas-boilerplate",
            "calcom/cal.com",
        ],
        "external_links": [],
    },
    "saas-and-billing/billing": {
        "title": "Subscription & Usage-Based Billing",
        "domain": "SaaS & Billing",
        "tags": ["billing", "subscriptions", "metering", "usage-based", "killbill", "lago", "postgresql"],
        "summary": "Reusable subscription & usage-metering PostgreSQL schema plus Kill Bill and Lago billing engines.",
        "when_to_use": (
            "| Option | License | Best For |\n"
            "| :--- | :--- | :--- |\n"
            "| **PostgreSQL Schema + Stripe/Razorpay** | MIT | Most B2B/B2C SaaS apps (<100M events/mo) |\n"
            "| **Kill Bill** | Apache-2.0 | Enterprise recurring billing, dunning, invoicing |\n"
            "| **Lago** | AGPL-3.0 | High-volume usage-based metering & tiered pricing |"
        ),
        "diagram": (
            "erDiagram\n"
            "  BILLING_PLANS ||--o{ BILLING_SUBSCRIPTIONS : defines\n"
            "  BILLING_SUBSCRIPTIONS ||--o{ BILLING_USAGE_EVENTS : meters\n"
            "  BILLING_WEBHOOK_EVENTS }o--|| BILLING_SUBSCRIPTIONS : updates"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/subscription-metering.sql`)"],
        "quickstart": (
            "```bash\n"
            "psql \"$DATABASE_URL\" -f saas-and-billing/billing/schemas/subscription-metering.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/subscription-metering.sql", "Plans, subscriptions, idempotent usage events, and webhook log schema"),
        ],
        "repos": [
            "killbill/killbill",
            "getlago/lago",
        ],
        "external_links": [],
    },
}
