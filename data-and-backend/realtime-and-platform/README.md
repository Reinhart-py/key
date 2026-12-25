# Realtime & Platform Infrastructure

> **Domain**: Data & Backend · **Path**: `data-and-backend/realtime-and-platform/` · **Tags**: `websocket`, `graphql`, `grpc`, `queues`, `feature-flags`, `i18n`

Realtime servers, RPC, queues, feature flags and internationalization.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Presence and Postgres change streams | [supabase/realtime](https://github.com/supabase/realtime) ([local](vendored/realtime/)) | Broadcast, presence, CDC |
| Background jobs on Redis | [taskforcesh/bullmq](https://github.com/taskforcesh/bullmq) ([local](vendored/bullmq/)) | Retries, delays, flows |
| Typed service-to-service RPC | [grpc/grpc-go](https://github.com/grpc/grpc-go) ([local](vendored/grpc-go/)) | Streaming and deadlines |
| Feature flags | [Unleash/unleash](https://github.com/Unleash/unleash) | Gradual rollout |
| Translations | [i18next/i18next](https://github.com/i18next/i18next) ([local](vendored/i18next/)) | Plurals, namespaces |

## How It Works

```mermaid
sequenceDiagram
  Client->>Server: Subscribe(channel)
  Server->>Server: Authorize
  DB-->>Server: Change event
  Server-->>Client: Broadcast
```

## Dependencies & Prerequisites

- Redis for queues; sticky sessions or a pub/sub backplane for WebSockets
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls data-and-backend/realtime-and-platform/vendored
cat data-and-backend/realtime-and-platform/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

9 resources from the source collection, 7 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Real-time, API, and platform infrastructure

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [supabase/realtime](https://github.com/supabase/realtime) | Elixir and Phoenix WebSocket server. Broadcast, presence, and Postgres change streams with authorization. | `Apache-2.0` | 7.7k | [`vendored/realtime`](vendored/realtime/) | **In this repo** |
| [soketi/soketi](https://github.com/soketi/soketi) | Node.js Pusher-compatible WebSocket server with channels, presence, and horizontal scaling. | `AGPL-3.0` | 5.6k | - | Link only (licence) |
| [partykit/partykit](https://github.com/partykit/partykit) | TypeScript real-time platform built on Durable Objects. WebSockets, multiplayer state, and Yjs collaboration. | `MIT` | 5.8k | [`vendored/partykit`](vendored/partykit/) | **In this repo** |
| [Kong/kong](https://github.com/Kong/kong) | Lua and OpenResty API gateway. Authentication, rate limiting, routing, plugins, observability, and Kubernetes support. | `Apache-2.0` | 44.5k | [`vendored/kong`](vendored/kong/) | **In this repo** |
| [hasura/graphql-engine](https://github.com/hasura/graphql-engine) | Instant GraphQL over PostgreSQL. Fine-grained permissions, subscriptions, actions, event triggers, and REST endpoints. | `Apache-2.0` | 32.1k | [`vendored/graphql-engine`](vendored/graphql-engine/) | **In this repo** |
| [grpc/grpc-go](https://github.com/grpc/grpc-go) | Go implementation of gRPC. HTTP/2, protobuf, streaming, interceptors, deadlines, and load balancing. | `Apache-2.0` | 23.2k | [`vendored/grpc-go`](vendored/grpc-go/) | **In this repo** |
| [taskforcesh/bullmq](https://github.com/taskforcesh/bullmq) | Node.js and Redis job queue. Workers, retries, delayed and repeatable jobs, flows, rate limiting, and events. | `MIT` | 9.7k | [`vendored/bullmq`](vendored/bullmq/) | **In this repo** |
| [Unleash/unleash](https://github.com/Unleash/unleash) | Feature flag service with gradual rollout, constraints, A/B experiments, approvals, and SDKs for most languages. | `AGPL-3.0` | 14.4k | - | Link only (licence) |
| [i18next/i18next](https://github.com/i18next/i18next) | JavaScript internationalization framework. Plurals, interpolation, namespaces, detectors, backends, and React/Vue integrations. | `MIT` | 8.7k | [`vendored/i18next`](vendored/i18next/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
