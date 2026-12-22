# Databases, ORMs & Backend-as-a-Service

> **Domain**: Data & Backend · **Path**: `data-and-backend/databases/` · **Tags**: `postgresql`, `mysql`, `sqlite`, `valkey`, `redis`, `clickhouse`, `duckdb`, `supabase`, `prisma`, `drizzle`

Relational, cache, analytical databases, BaaS platforms (Supabase, Appwrite, PocketBase), ORMs, and self-hosted Docker Compose stacks.

## What This Category Contains

- [`configs/docker-compose.data-stack.yml`](./configs/docker-compose.data-stack.yml) — PostgreSQL 17 + Valkey 8 + ClickHouse Compose stack
- [`configs/supabase-docker/`](./configs/supabase-docker/) — Official Supabase self-hosted Docker stack (`Apache-2.0`)

## When to Use What

| Need | Recommended Choice | License | Why |
| :--- | :--- | :--- | :--- |
| **Primary OLTP DB** | `PostgreSQL` | PostgreSQL | Best relational/JSONB/extension ecosystem |
| **Cache / Queues** | `Valkey` | BSD-3-Clause | True open-source drop-in Redis replacement |
| **OLAP / Embedded Analytics** | `ClickHouse` / `DuckDB` | Apache-2.0 / MIT | Real-time events (ClickHouse) or local Parquet/SQL (DuckDB) |
| **BaaS** | `Supabase` / `PocketBase` | Apache-2.0 / MIT | Instant Auth + DB + Storage |
| **TypeScript ORM** | `Drizzle ORM` / `Prisma` | Apache-2.0 | Type-safe migrations & queries |

## How It Works (Architecture)

```mermaid
flowchart TB
  App["Backend Services"] --> PG[("PostgreSQL (OLTP)")]
  App --> VK[("Valkey (Cache / PubSub)")]
  App --> CH[("ClickHouse / DuckDB (Analytics)")]
```

## Dependencies & Prerequisites

- Docker & Docker Compose

## Setup & Quickstart

```bash
# Boot PostgreSQL 17 + Valkey 8 + ClickHouse locally
docker compose -f data-and-backend/databases/configs/docker-compose.data-stack.yml up -d

# Or inspect official self-hosted Supabase Docker stack
ls data-and-backend/databases/configs/supabase-docker/docker
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [postgres/postgres](https://github.com/postgres/postgres) | `PostgreSQL License` | C | 23.3k | Mirror of the official PostgreSQL GIT repository. Note that this is just a *mirror* - we don't work wi... |
| [mysql/mysql-server](https://github.com/mysql/mysql-server) | `GPL-2.0 / Commercial` | C++ | 12.6k | MySQL Server, the world's most popular open source database, and MySQL Cluster, a real-time, open sour... |
| [sqlite/sqlite](https://github.com/sqlite/sqlite) | `Public Domain` | C | 11.4k | Official Git mirror of the SQLite source tree |
| [mongodb/mongo](https://github.com/mongodb/mongo) | `SSPL-1.0` | C++ | 28.8k | The MongoDB Database |
| [redis/redis](https://github.com/redis/redis) | `RSALv2 / SSPLv1 / AGPLv3` | C | 78.1k | For developers, who are building real-time data-driven applications, Redis is the preferred, fastest, ... |
| [valkey-io/valkey](https://github.com/valkey-io/valkey) | `BSD-3-Clause` | C | 28.1k | A flexible distributed key-value database that is optimized for caching and other realtime workloads. |
| [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse) | `Apache-2.0` | C++ | 51.7k | ClickHouse® is a real-time analytics database management system |
| [duckdb/duckdb](https://github.com/duckdb/duckdb) | `MIT` | C++ | 44.2k | DuckDB is a high-performance analytical database system |
| [supabase/supabase](https://github.com/supabase/supabase) | `Apache-2.0` | TypeScript | 116.3k | **Vendored** at [`configs/supabase-docker/`](./configs/supabase-docker/) — The Postgres development platform. Supabase gives you a dedicated Postgres database to build your web,... |
| [appwrite/appwrite](https://github.com/appwrite/appwrite) | `BSD-3-Clause` | TypeScript | 59.1k | The open-source cloud for agents & devs. Including Auth, Databases, Storage, Functions, Messaging, Hos... |
| [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase) | `MIT` | Go | 61.6k | Open Source realtime backend in 1 file |
| [prisma/prisma](https://github.com/prisma/orm) | `Apache-2.0` | TypeScript | 47.8k | The Prisma ORM: write your application in TypeScript with human-readable queries instead of SQL. Host ... |
| [drizzle-team/drizzle-orm](https://github.com/drizzle-team/drizzle-orm) | `Apache-2.0` | TypeScript | 36.6k | ORM |
| [typeorm/typeorm](https://github.com/typeorm/typeorm) | `MIT` | TypeScript | 36.7k | TypeScript & JavaScript ORM for Node.js — supports PostgreSQL, MySQL, MariaDB, SQLite, SQL Server, Ora... |
| [sqlalchemy/sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) | `MIT` | Python | 12.4k | The Database Toolkit for Python |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
