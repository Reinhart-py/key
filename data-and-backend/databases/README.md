# Databases, ORMs & Backend-as-a-Service

> **Domain**: Data & Backend · **Path**: `data-and-backend/databases/` · **Tags**: `postgresql`, `mysql`, `sqlite`, `valkey`, `redis`, `clickhouse`, `duckdb`, `supabase`, `prisma`, `drizzle`

Relational, cache, analytical databases, BaaS platforms (Supabase, Appwrite, PocketBase), ORMs, and self-hosted Docker Compose stacks.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`configs/docker-compose.data-stack.yml`](./configs/docker-compose.data-stack.yml) - PostgreSQL 17 + Valkey 8 + ClickHouse Compose stack
- [`configs/supabase-docker/`](./configs/supabase-docker/) - Official Supabase self-hosted Docker stack (`Apache-2.0`)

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
| [supabase/supabase](https://github.com/supabase/supabase) | `Apache-2.0` | TypeScript | 116.3k | **Vendored** at [`configs/supabase-docker/`](./configs/supabase-docker/) - The Postgres development platform. Supabase gives you a dedicated Postgres database to build your web,... |
| [appwrite/appwrite](https://github.com/appwrite/appwrite) | `BSD-3-Clause` | TypeScript | 59.1k | The open-source cloud for agents & devs. Including Auth, Databases, Storage, Functions, Messaging, Hos... |
| [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase) | `MIT` | Go | 61.6k | Open Source realtime backend in 1 file |
| [prisma/prisma](https://github.com/prisma/orm) | `Apache-2.0` | TypeScript | 47.8k | The Prisma ORM: write your application in TypeScript with human-readable queries instead of SQL. Host ... |
| [drizzle-team/drizzle-orm](https://github.com/drizzle-team/drizzle-orm) | `Apache-2.0` | TypeScript | 36.6k | ORM |
| [typeorm/typeorm](https://github.com/typeorm/typeorm) | `MIT` | TypeScript | 36.7k | TypeScript & JavaScript ORM for Node.js — supports PostgreSQL, MySQL, MariaDB, SQLite, SQL Server, Ora... |
| [sqlalchemy/sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) | `MIT` | Python | 12.4k | The Database Toolkit for Python |
<!-- collection:start -->
## Collected Resources

39 resources from the source collection, 29 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Desktop applications

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [dbeaver/dbeaver](https://github.com/dbeaver/dbeaver) | Free universal database tool and SQL client | `Apache-2.0` | 52.8k | [`vendored/dbeaver`](../../frontend-and-mobile/desktop-apps/vendored/dbeaver/) | **In this repo** |

### Relational and document databases

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [postgres/postgres](https://github.com/postgres/postgres) | Reference relational database with extensions, logical replication and JSONB. | `PostgreSQL` | 23.3k | [`vendored/postgres`](vendored/postgres/) | **In this repo** |
| [mysql/mysql-server](https://github.com/mysql/mysql-server) | Mainstream relational database. | `GPL-2.0` | 12.6k | - | Link only (licence) |
| [MariaDB/server](https://github.com/MariaDB/server) | MySQL-compatible fork with Galera clustering. | `GPL-2.0` | 8.8k | - | Link only (licence) |
| [mongodb/mongo](https://github.com/mongodb/mongo) | Document database. | `SSPL-1.0` | 28.8k | - | Link only (licence) |
| [sqlite/sqlite](https://github.com/sqlite/sqlite) | Embedded SQL engine. | `Public-Domain` | 11.4k | [`vendored/sqlite`](vendored/sqlite/) | **In this repo** |
| [redis/redis](https://github.com/redis/redis) | In-memory data structures, streams and pub/sub. | `RSALv2 / SSPL / AGPL-3.0` | 78.0k | - | Link only (licence) |
| [valkey-io/valkey](https://github.com/valkey-io/valkey) | Linux Foundation fork of Redis. | `BSD-3-Clause` | 28.2k | [`vendored/valkey`](vendored/valkey/) | **In this repo** |
| [tursodatabase/libsql](https://github.com/tursodatabase/libsql) | SQLite fork with replication and server mode. | `MIT` | 17.5k | [`vendored/libsql`](vendored/libsql/) | **In this repo** |

### Backend-as-a-service

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [supabase/supabase](https://github.com/supabase/supabase) | Postgres with auth, storage, realtime and edge functions. | `Apache-2.0` | 116.3k | [`vendored/supabase`](vendored/supabase/) | **In this repo** |
| [appwrite/appwrite](https://github.com/appwrite/appwrite) | Auth, databases, storage and functions. | `BSD-3-Clause` | 59.3k | [`vendored/appwrite`](vendored/appwrite/) | **In this repo** |
| [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase) | Single Go binary with SQLite, auth, files and realtime. | `MIT` | 61.6k | [`vendored/pocketbase`](vendored/pocketbase/) | **In this repo**; archived upstream |
| [convex/convex-backend](https://github.com/convex/convex-backend) | Reactive TypeScript database and functions. | `FSL-1.1` | 12.9k | - | Link only (licence); listed as `get-convex/convex-backend` |
| [nhost/nhost](https://github.com/nhost/nhost) | Postgres, Hasura GraphQL, auth and storage. | `MIT` | 9.4k | [`vendored/nhost`](vendored/nhost/) | **In this repo** |
| [neondatabase/neon](https://github.com/neondatabase/neon) | Serverless Postgres with branching and storage separated from compute. | `Apache-2.0` | 23.6k | [`vendored/neon`](vendored/neon/) | **In this repo** |
| [vitessio/vitess](https://github.com/vitessio/vitess) | MySQL sharding layer behind PlanetScale. | `Apache-2.0` | 21.5k | [`vendored/vitess`](vendored/vitess/) | **In this repo** |
| [firebase/firebase-js-sdk](https://github.com/firebase/firebase-js-sdk) | Client SDK for Firebase. | `Apache-2.0` | 5.2k | [`vendored/firebase-js-sdk`](vendored/firebase-js-sdk/) | **In this repo** |

### ORMs and migrations

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [prisma/orm](https://github.com/prisma/orm) | Schema-first ORM with migrations. | `Apache-2.0` | 47.7k | [`vendored/orm`](vendored/orm/) | **In this repo**; listed as `prisma/prisma` |
| [drizzle-team/drizzle-orm](https://github.com/drizzle-team/drizzle-orm) | SQL-like TypeScript ORM. | `Apache-2.0` | 36.7k | [`vendored/drizzle-orm`](vendored/drizzle-orm/) | **In this repo** |
| [typeorm/typeorm](https://github.com/typeorm/typeorm) | Decorator-based ORM. | `MIT` | 36.7k | [`vendored/typeorm`](vendored/typeorm/) | **In this repo** |
| [sqlalchemy/sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) | Python ORM and SQL toolkit. | `MIT` | 12.4k | [`vendored/sqlalchemy`](vendored/sqlalchemy/) | **In this repo** |
| [kysely-org/kysely](https://github.com/kysely-org/kysely) | Type-safe query builder. | `MIT` | 14.5k | [`vendored/kysely`](vendored/kysely/) | **In this repo** |
| [sqlc-dev/sqlc](https://github.com/sqlc-dev/sqlc) | Generates typed Go and other code from SQL. | `MIT` | 18.7k | [`vendored/sqlc`](vendored/sqlc/) | **In this repo** |
| [golang-migrate/migrate](https://github.com/golang-migrate/migrate) | Migration CLI. | `MIT` | 19.2k | [`vendored/migrate`](vendored/migrate/) | **In this repo** |
| [flyway/flyway](https://github.com/flyway/flyway) | Versioned SQL migrations. | `Apache-2.0` | 10.3k | [`vendored/flyway`](vendored/flyway/) | **In this repo** |
| [liquibase/liquibase](https://github.com/liquibase/liquibase) | Changelog-based migrations. | `FSL-1.1` | 5.7k | - | Link only (licence) |
| [sqlalchemy/alembic](https://github.com/sqlalchemy/alembic) | Migrations for SQLAlchemy. | `MIT` | 4.5k | [`vendored/alembic`](vendored/alembic/) | **In this repo** |

### Operations: backup, pooling, monitoring, admin

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [pgbackrest/pgbackrest](https://github.com/pgbackrest/pgbackrest) | Postgres backup and point-in-time restore. | `MIT` | 4.6k | [`vendored/pgbackrest`](vendored/pgbackrest/) | **In this repo** |
| [pgbouncer/pgbouncer](https://github.com/pgbouncer/pgbouncer) | Postgres connection pooler. | `ISC` | 4.5k | [`vendored/pgbouncer`](vendored/pgbouncer/) | **In this repo** |
| [patroni/patroni](https://github.com/patroni/patroni) | Postgres high availability and failover. | `MIT` | 8.9k | [`vendored/patroni`](vendored/patroni/) | **In this repo** |
| [percona/percona-xtrabackup](https://github.com/percona/percona-xtrabackup) | MySQL hot backups. | `GPL-2.0` | 1.6k | - | Link only (licence) |
| [prometheus-community/postgres_exporter](https://github.com/prometheus-community/postgres_exporter) | Postgres metrics for Prometheus. | `Apache-2.0` | 3.7k | [`vendored/postgres_exporter`](vendored/postgres_exporter/) | **In this repo** |
| [pgadmin-org/pgadmin4](https://github.com/pgadmin-org/pgadmin4) | Postgres admin UI. | `PostgreSQL` | 4.0k | [`vendored/pgadmin4`](vendored/pgadmin4/) | **In this repo** |
| [debezium/debezium](https://github.com/debezium/debezium) | Change data capture for synchronization. | `Apache-2.0` | 13.5k | [`vendored/debezium`](vendored/debezium/) | **In this repo** |

### Object and file storage

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [rustfs/rustfs](https://github.com/rustfs/rustfs) | MinIO-style server with a web console. | `Apache-2.0` | 37.5k | [`vendored/rustfs`](vendored/rustfs/) | **In this repo** |
| [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs) | Distributed file system with an S3 layer, good with millions of small files. | `Apache-2.0` | 36.8k | [`vendored/seaweedfs`](vendored/seaweedfs/) | **In this repo** |
| [Deuxfleurs/garage](https://git.deuxfleurs.fr/Deuxfleurs/garage) | Lightweight S3 store for small clusters across locations. | `AGPL-3.0` | 184 | - | Link only (licence); listed as `deuxfleurs-org/garage` |
| [ceph/ceph](https://github.com/ceph/ceph) | Cluster storage with S3 via RGW. | `LGPL (mixed)` | 17.4k | - | Link only (licence) |
| [cloudflare R2](https://developers.cloudflare.com/r2/) | S3-compatible managed storage. | - | - | - | Hosted service or external site |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
