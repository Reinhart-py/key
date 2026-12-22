# REST & GraphQL API Design

> **Domain**: Data & Backend · **Path**: `data-and-backend/apis/` · **Tags**: `rest`, `graphql`, `openapi`, `apollo`, `hasura`, `yoga`, `pothos`, `gqlgen`, `pagination`

REST API standards blueprint (OpenAPI 3.1, cursor pagination, RFC 9457 errors, idempotency) and GraphQL server ecosystems.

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

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
