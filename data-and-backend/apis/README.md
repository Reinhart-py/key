# REST & GraphQL API Design

> **Domain**: Data & Backend · **Path**: `data-and-backend/apis/` · **Tags**: `rest`, `graphql`, `openapi`, `apollo`, `hasura`, `yoga`, `pothos`, `gqlgen`, `pagination`

REST API standards blueprint (OpenAPI 3.1, cursor pagination, RFC 9457 errors, idempotency) and GraphQL server ecosystems.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/rest-api-standards.openapi.yaml`](./schemas/rest-api-standards.openapi.yaml) - OpenAPI 3.1 starter with cursor pagination, Idempotency-Key, and RFC 9457 errors

## When to Use What

| Paradigm | Recommended Tools | Best For |
| :--- | :--- | :--- |
| **REST (Public / Mobile APIs)** | OpenAPI 3.1 + FastAPI / Hono | Cacheable endpoints, simple webhooks, broad client compatibility |
| **GraphQL (TS)** | `GraphQL Yoga` + `Pothos` / `Apollo Server` | Rich nested queries & schema-typed frontend data fetching |
| **GraphQL (Go / Instant)** | `gqlgen` / `Hasura` | High-performance Go GraphQL or instant Postgres GraphQL |

## How It Works (Architecture)

```mermaid
flowchart LR
  Client["Web / Mobile / Partner"] --> GW["API Gateway (REST or GraphQL)"]
  GW -->|REST| OpenAPI["OpenAPI 3.1 Contract"]
  GW -->|GraphQL| GQL["Yoga / Apollo / gqlgen Resolver"]
```

## Dependencies & Prerequisites

- OpenAPI 3.1 validator or GraphQL runtime

## Setup & Quickstart

```bash
# Inspect the REST API OpenAPI 3.1 contract blueprint
cat data-and-backend/apis/schemas/rest-api-standards.openapi.yaml
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [marmelab/awesome-rest](https://github.com/marmelab/awesome-rest) | `CC0-1.0` | - | 3.9k | A collaborative list of great resources about RESTful API architecture, development, test, and perform... |
| [chentsulin/awesome-graphql](https://github.com/chentsulin/awesome-graphql) | `CC0-1.0` | - | 15.2k | Awesome list of GraphQL |
| [apollographql/apollo-server](https://github.com/apollographql/apollo-server) | `MIT` | TypeScript | 14.0k | 🌍  Spec-compliant and production ready JavaScript GraphQL server that lets you develop in a schema-fir... |
| [hasura/graphql-engine](https://github.com/hasura/graphql-engine) | `Apache-2.0` | TypeScript | 32.1k | Blazing fast, instant realtime GraphQL APIs on all your data with fine grained access control, also tr... |
| [graphql-hive/graphql-yoga](https://github.com/graphql-hive/graphql-yoga) | `MIT` | TypeScript | 8.5k | 🧘 Rewrite of a fully-featured GraphQL Server with focus on easy setup, performance & great developer e... |
| [hayes/pothos](https://github.com/hayes/pothos) | `ISC` | TypeScript | 2.6k | Pothos GraphQL is library for creating GraphQL schemas in typescript using a strongly typed code first... |
| [99designs/gqlgen](https://github.com/99designs/gqlgen) | `MIT` | Go | 10.8k | go generate based graphql server library |
<!-- collection:start -->
## Collected Resources

15 resources from the source collection, 13 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Real-time, API, and platform infrastructure

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [Kong/kong](https://github.com/Kong/kong) | Lua and OpenResty API gateway. Authentication, rate limiting, routing, plugins, observability, and Kubernetes support. | `Apache-2.0` | 44.5k | [`vendored/kong`](../realtime-and-platform/vendored/kong/) | **In this repo** |

### API specifications, clients, and documentation

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [OpenAPITools/openapi-generator](https://github.com/OpenAPITools/openapi-generator) | Generates clients, server stubs, and documentation from OpenAPI 2.0 and 3.x specs. | `Apache-2.0` | 26.9k | [`vendored/openapi-generator`](vendored/openapi-generator/) | **In this repo** |
| [swagger-api/swagger-ui](https://github.com/swagger-api/swagger-ui) | Interactive OpenAPI documentation and request testing. | `Apache-2.0` | 29.1k | [`vendored/swagger-ui`](vendored/swagger-ui/) | **In this repo** |
| [scalar/scalar](https://github.com/scalar/scalar) | Modern OpenAPI reference UI and API client. | `MIT` | 16.6k | [`vendored/scalar`](vendored/scalar/) | **In this repo** |
| [fern-api/fern](https://github.com/fern-api/fern) | Generates typed SDKs from OpenAPI or Fern definitions, with docs and mock servers. | `Apache-2.0` | 3.8k | [`vendored/fern`](vendored/fern/) | **In this repo** |
| [speakeasy-api/speakeasy](https://github.com/speakeasy-api/speakeasy) | OpenAPI-driven SDK generation, Terraform providers, and API governance. | `Elastic-2.0` | 463 | - | Link only (licence) |
| [dotansimha/graphql-code-generator](https://github.com/dotansimha/graphql-code-generator) | Generates typed GraphQL clients, hooks, resolvers, and schema utilities. | `MIT` | 11.3k | [`vendored/graphql-code-generator`](vendored/graphql-code-generator/) | **In this repo** |
| [graphql/graphql-js](https://github.com/graphql/graphql-js) | Reference JavaScript GraphQL implementation for schemas and execution. | `MIT` | 20.4k | [`vendored/graphql-js`](vendored/graphql-js/) | **In this repo** |

### Gateways, auth, and API security

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [apache/apisix](https://github.com/apache/apisix) | High-performance API and AI gateway with dynamic routing, auth plugins, and Kubernetes support. | `Apache-2.0` | 17.5k | [`vendored/apisix`](vendored/apisix/) | **In this repo** |
| [envoyproxy/gateway](https://github.com/envoyproxy/gateway) | Kubernetes Gateway API implementation built on Envoy. | `Apache-2.0` | 3.2k | [`vendored/gateway`](vendored/gateway/) | **In this repo** |
| [oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy) | Reverse-proxy authentication for OIDC, Google, GitHub, and other identity providers. | `MIT` | 15.5k | [`vendored/oauth2-proxy`](vendored/oauth2-proxy/) | **In this repo** |
| [nextauthjs/next-auth](https://github.com/nextauthjs/next-auth) | Authentication for Next.js with OAuth providers, sessions, JWT, and database adapters. | `ISC` | 28.4k | [`vendored/next-auth`](vendored/next-auth/) | **In this repo** |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Identity and access management with OIDC, SAML, social login, RBAC, and user federation. | `Apache-2.0` | 38.7k | [`vendored/keycloak`](vendored/keycloak/) | **In this repo** |
| [ory/hydra](https://github.com/ory/hydra) | OAuth 2.0 and OpenID Connect server with consent, clients, and token management. | `Apache-2.0` | 17.7k | [`vendored/hydra`](vendored/hydra/) | **In this repo** |
| [unkeyed/unkey](https://github.com/unkeyed/sdks) | API key management with hashing, scopes, rate limits, and usage analytics. | - | - | - | **Unavailable**: the listed repo returns 404; link goes to the official source |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
