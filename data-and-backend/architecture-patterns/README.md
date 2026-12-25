# Architecture Patterns

> **Domain**: Data & Backend · **Path**: `data-and-backend/architecture-patterns/` · **Tags**: `ddd`, `clean-architecture`, `cqrs`, `event-driven`, `multi-tenant`

Clean architecture, DDD, modular monoliths, event-driven and multi-tenant references.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Layered .NET service | [ardalis/CleanArchitecture](https://github.com/ardalis/CleanArchitecture) ([local](vendored/ardalis-CleanArchitecture/)) | Clear boundaries and tests |
| Modular monolith | [kgrzybek/modular-monolith-with-ddd](https://github.com/kgrzybek/modular-monolith-with-ddd) ([local](vendored/modular-monolith-with-ddd/)) | Outbox, event bus, module isolation |
| DDD in TypeScript | [Sairyss/domain-driven-hexagon](https://github.com/Sairyss/domain-driven-hexagon) ([local](vendored/domain-driven-hexagon/)) | Annotated hexagonal example |
| DDD in Java | [ddd-by-examples/library](https://github.com/ddd-by-examples/library) ([local](vendored/library/)) | Event storming to code |
| Microservice building blocks | [dapr/dapr](https://github.com/dapr/dapr) ([local](vendored/dapr/)) | Pub/sub, state and secrets as sidecars |

## How It Works

```mermaid
graph TD
  API[API / adapters] --> App[Application use cases]
  App --> Domain[Domain model]
  Infra[Infrastructure] --> App
  App --> Outbox[(Outbox)] --> Bus[Event bus]
```

## Dependencies & Prerequisites

- Start as a modular monolith; split out services when a boundary needs it
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls data-and-backend/architecture-patterns/vendored
cat data-and-backend/architecture-patterns/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

14 resources from the source collection, 11 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Clean architecture, DDD, and modular monoliths

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [ardalis/CleanArchitecture](https://github.com/ardalis/CleanArchitecture) | .NET Clean Architecture template with CQRS, REPR endpoints, EF Core, dependency injection, and testing. | `MIT` | 18.6k | [`vendored/ardalis-CleanArchitecture`](vendored/ardalis-CleanArchitecture/) | **In this repo** |
| [jasontaylordev/CleanArchitecture](https://github.com/jasontaylordev/CleanArchitecture) | ASP.NET Core template with Clean Architecture, CQRS, MediatR, EF Core, OpenAPI, and tests. | `MIT` | 20.8k | [`vendored/jasontaylordev-CleanArchitecture`](vendored/jasontaylordev-CleanArchitecture/) | **In this repo** |
| [Sairyss/domain-driven-hexagon](https://github.com/Sairyss/domain-driven-hexagon) | TypeScript and Node.js examples for DDD, hexagonal architecture, CQRS, dependency injection, and functional patterns. | `MIT` | 15.1k | [`vendored/domain-driven-hexagon`](vendored/domain-driven-hexagon/) | **In this repo** |
| [ddd-by-examples/library](https://github.com/ddd-by-examples/library) | Java and Spring example covering strategic DDD, bounded contexts, aggregates, domain events, and event storming. | `MIT` | 6.1k | [`vendored/library`](vendored/library/) | **In this repo** |
| [kgrzybek/modular-monolith-with-ddd](https://github.com/kgrzybek/modular-monolith-with-ddd) | .NET modular monolith with DDD, CQRS, outbox, event bus, module isolation, and permissions. | `MIT` | 14.2k | [`vendored/modular-monolith-with-ddd`](vendored/modular-monolith-with-ddd/) | **In this repo** |
| [farid-labs/modular-architecture-laravel](https://github.com/farid-labs/modular-architecture-laravel) | Laravel modular monolith demonstrating DDD, Clean Architecture, and enterprise patterns. | `MIT` | 3 | [`vendored/modular-architecture-laravel`](vendored/modular-architecture-laravel/) | **In this repo** |

### Event-driven, serverless, and multi-tenant systems

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [dapr/dapr](https://github.com/dapr/dapr) | Go-based distributed application runtime. Service invocation, pub/sub, state, workflows, secrets, and bindings through sidecars. | `Apache-2.0` | 26.3k | [`vendored/dapr`](vendored/dapr/) | **In this repo** |
| [thangchung/go-coffeeshop](https://github.com/thangchung/go-coffeeshop) | Go event-driven microservices demo with gRPC, messaging, Nomad, Consul, Vault, and Terraform. | `MIT` | 4.4k | [`vendored/go-coffeeshop`](vendored/go-coffeeshop/) | **In this repo** |
| [juicycleff/ultimate-backend](https://github.com/juicycleff/ultimate-backend) | NestJS, GraphQL, gRPC, CQRS, event sourcing, Stripe, and multi-tenant SaaS strategies. | `MIT` | 2.9k | [`vendored/ultimate-backend`](vendored/ultimate-backend/) | **In this repo** |
| [event-catalog/eventcatalog](https://github.com/event-catalog/eventcatalog) | React and Node documentation platform for events, services, domains, AsyncAPI, and OpenAPI. | `BUSL-1.1` | 3.0k | - | Link only (licence) |
| [serverless/serverless](https://github.com/serverless/serverless) | Node.js CLI and IaC framework for AWS Lambda and other FaaS platforms. Plugins, offline development, and packaging. | `Serverless customer agreement` | 46.9k | - | Link only (licence) |
| [temporalio/temporal](https://github.com/temporalio/temporal) | Durable workflow engine with Go, Java, TypeScript, Python, and .NET SDKs. Retries, timers, signals, and long-running processes. | `MIT` | 25.3k | [`vendored/temporal`](vendored/temporal/) | **In this repo** |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | TypeScript workflow automation with hundreds of integrations, webhooks, queues, and a visual editor. | `Sustainable Use` | 215.4k | - | Link only (licence) |
| [boxyhq/saas-starter-kit](https://github.com/boxyhq/saas-starter-kit) | Next.js and TypeScript SaaS starter with multi-tenant teams, SSO/SAML, SCIM, roles, invitations, and Stripe. | `Apache-2.0` | 5.0k | [`vendored/saas-starter-kit`](vendored/saas-starter-kit/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
