# Best Parts: Databases, ORMs & Backend-as-a-Service

What to reuse from each project, found by reading its code. 37 projects: 9 reuse as is, 20 adapt, 8 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Run schema migrations from a Go service | **golang-migrate/migrate** [`migrate.go:723`](../../data-and-backend/databases/vendored/migrate/migrate.go#L723) | Marks a failed version so it is not skipped, and its database drivers lock so two instances do not migrate together. | For MySQL where you keep only the wanted schema, use vitessio/vitess schemadiff to generate the ALTER. |
| Let users filter, sort and page a list safely | **pocketbase/pocketbase** [`tools/search/filter.go:51`](../../data-and-backend/databases/vendored/pocketbase/tools/search/filter.go#L51) | Turns a filter string into bound parameters and allowed fields only. | For fixed queries, write SQL and generate typed code with sqlc-dev/sqlc. |
| Get typed code from SQL queries | **sqlc-dev/sqlc** [`internal/compiler/output_columns.go:55`](../../data-and-backend/databases/vendored/sqlc/internal/compiler/output_columns.go#L55) | Checks queries against the schema at build time and works out result types. | Use pocketbase/pocketbase tools/search when the filter is only known at run time. |
| Handle more Postgres clients than connections | **pgbouncer/pgbouncer** [`src/objects.c:1213`](../../data-and-backend/databases/vendored/pgbouncer/src/objects.c#L1213) | Shares few server connections among many clients and returns only clean ones to the pool. | For MySQL with sharding, look at vitessio/vitess. |
| Back up a database with point-in-time restore | **pgbackrest/pgbackrest** [`src/db/db.c:536`](../../data-and-backend/databases/vendored/pgbackrest/src/db/db.c#L536) | Checks timeline, standby position and log archiving before it trusts a Postgres backup. | Use percona/percona-xtrabackup for MySQL and sqlite/sqlite backup or rsync tools for SQLite. |
| Copy or sync a SQLite file that is in use | **sqlite/sqlite** [`tool/sqlite3_rsync.c:2819`](../../data-and-backend/databases/vendored/sqlite/tool/sqlite3_rsync.c#L2819) | Sends only changed pages and applies them in one transaction. | Use tursodatabase/libsql when devices need a local replica of a remote server. |
| Send database changes to other services | **debezium/debezium** [`debezium-connect-plugins/src/main/java/io/debezium/transforms/outbox/EventRouterDelegate.java:96`](../../data-and-backend/databases/vendored/debezium/debezium-connect-plugins/src/main/java/io/debezium/transforms/outbox/EventRouterDelegate.java#L96) | Publishes events written in the same transaction as the data, so neither is lost alone. | For a small Postgres app without Kafka, poll an outbox table yourself. |
| Cache data in memory | **valkey-io/valkey** [`src/evict.c:115`](../../data-and-backend/databases/vendored/valkey/src/evict.c#L115) | BSD-licensed server with expiry and eviction built in. | redis/redis has newer field-level expiry but a stricter licence. |
| Run database migrations from a TypeScript app with several instances | **kysely-org/kysely** [`src/migration/migrator.ts:65`](../../data-and-backend/databases/vendored/kysely/src/migration/migrator.ts#L65) | Takes a database lock and refuses missing or out-of-order migrations. The Drizzle and TypeORM migrators read here take no lock. | flyway/flyway for Java. sqlalchemy/alembic for Python, but add your own advisory lock: none was seen in its code. nhost/nhost for Go, or when an older release must be able to roll the schema back. |
| Compare two schemas and order the changes | **prisma/prisma** [`packages/1-framework/1-core/framework-components/src/control/schema-diff.ts:168`](../../data-and-backend/databases/vendored/prisma/packages/1-framework/1-core/framework-components/src/control/schema-diff.ts#L168) | Works on any tree of nodes and pairs with a separate dependency sort, so it can be used without the ORM. | sqlalchemy/alembic in Python, where autogenerate already knows SQLAlchemy models. |
| Build SQL strings safely in TypeScript | **drizzle-team/drizzle-orm** [`drizzle-orm/src/sql/sql.ts:139`](../../data-and-backend/databases/vendored/drizzle-orm/drizzle-orm/src/sql/sql.ts#L139) | Values become numbered parameters, even through nested fragments, instead of being quoted into the text. | supabase/supabase (pg-format) when parameters are impossible, such as DDL or SQL shown to a user. kysely-org/kysely for a full query builder. |
| Keep Postgres available when the primary fails | **patroni/patroni** [`patroni/ha.py:1530`](../../data-and-backend/databases/vendored/patroni/patroni/ha.py#L1530) | The only project in this group that handles leader election and failover for ordinary Postgres. | neondatabase/neon if you want storage separated from compute; it is a whole platform, not an add-on. |
| Add a tenant or soft-delete filter to every query | **sqlalchemy/sqlalchemy** [`examples/extending_query/filter_public.py:32`](../../data-and-backend/databases/vendored/sqlalchemy/examples/extending_query/filter_public.py#L32) | A short example that applies the filter in one place, including joins. It covers ORM selects only, not raw SQL or Core statements. | supabase/supabase if the rule should live in Postgres as row level security; its checks find tables where that is off. |
| Let an AI agent query Postgres | **pgadmin-org/pgadmin4** [`web/pgadmin/llm/tools/database.py:224`](../../data-and-backend/databases/vendored/pgadmin4/web/pgadmin/llm/tools/database.py#L224) | Runs the model's SQL in a read-only transaction as a prepared statement, so the server rejects a smuggled second statement, then rolls back. Add your own statement timeout. | supabase/supabase (lints.ts) for fixed health and security checks without a model writing SQL. |
| Self-host a full backend with auth, storage and functions | **supabase/supabase** [`docker/volumes/functions/main/index.ts:305`](../../data-and-backend/databases/configs/supabase-docker/docker/volumes/functions/main/index.ts#L305) | The complete Docker setup is in the local copy, with set-up and update scripts, on plain Postgres. | appwrite/appwrite if you prefer its PHP code base; most of its source is upstream only. |
| Keep a browser client signed in and connected | **firebase/firebase-js-sdk** [`packages/firestore/src/remote/backoff.ts:21`](../../data-and-backend/databases/vendored/firebase-js-sdk/packages/firestore/src/remote/backoff.ts#L21) | Small, separate classes for reconnect backoff, token refresh and storage choice. | nhost/nhost (refreshSession.ts) when several tabs share one refresh token. convex/convex-backend as a reference for optimistic updates. |

## Every project

### drizzle-team/drizzle-orm

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/drizzle-orm/) · [upstream](https://github.com/drizzle-team/drizzle-orm)

TypeScript query builder and light ORM. A tagged template collects SQL chunks that are flattened into text plus numbered parameters; a small migrator applies generated SQL files.

- **Nested SQL template**: [`drizzle-orm/src/sql/sql.ts:139`](../../data-and-backend/databases/vendored/drizzle-orm/drizzle-orm/src/sql/sql.ts#L139) `buildQueryFromSourceParams`. Flattens nested fragments while one shared counter numbers the placeholders, so composed pieces never clash. Escapes identifiers, expands arrays to lists and encodes each value through its column type.
- **Query cache hook**: [`drizzle-orm/src/pg-core/session.ts:64`](../../data-and-backend/databases/vendored/drizzle-orm/drizzle-orm/src/pg-core/session.ts#L64) `queryWithCache`. Keys selects by tag or by a hash of SQL and parameters, and tells the cache which tables an insert, update or delete touched. Wraps driver errors with the query and its parameters.
- **Startup migrator**: [`drizzle-orm/src/pg-core/dialect.ts:73`](../../data-and-backend/databases/vendored/drizzle-orm/drizzle-orm/src/pg-core/dialect.ts#L73) `migrate`. Applies all pending migrations in one transaction, so a failure leaves nothing half done. Good for a single instance; read the risks before using it with several.
- Use it to: build parameterised SQL from nested fragments in TypeScript; run Drizzle migrations at startup; cache select queries and invalidate by table
- Copy with it: `drizzle-orm/src/migrator.ts`
- Needs: drizzle-orm npm package; a Postgres driver such as pg or postgres
- Change: Install the drizzle-orm package rather than copying; the files import each other through a ~/ alias. If several instances start together, wrap migrate in your own advisory lock.
- Watch out: The migrator takes no lock, never compares the stored hash (edited files go unnoticed), and only applies files dated after the last applied one, so an older migration merged later is skipped silently. CREATE INDEX CONCURRENTLY cannot run inside its transaction. queryWithCache runs the write and the invalidation in parallel, so a reader can refill the cache with old rows. sql.raw bypasses escaping. DrizzleQueryError is given the query parameters, so logs may hold personal data. drizzle-kit was not read.

### golang-migrate/migrate

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/databases/vendored/migrate/) · [upstream](https://github.com/golang-migrate/migrate)

Migration engine split into source drivers (files, embed.FS) and database drivers. It takes a database lock, marks the target version dirty, runs the SQL, then marks it clean; a dirty version blocks further runs until someone forces it.

- **Migration run loop with dirty flag**: [`migrate.go:723`](../../data-and-backend/databases/vendored/migrate/migrate.go#L723) `runMigrations`. Writes the version as dirty before the SQL and clean after, so a crash or failure is seen on the next run. Checks the GracefulStop channel between migrations.
- **Postgres driver with advisory lock**: [`database/pgx/v5/pgx.go:221`](../../data-and-backend/databases/vendored/migrate/database/pgx/v5/pgx.go#L221) `Lock`. Holds pg_advisory_lock on one dedicated connection, so lock and unlock hit the same session. The driver also checks for its version table before creating it, so read-only users can read the version, and turns a Postgres error position into line and column.
- **Advisory lock id from names**: [`database/util.go:13`](../../data-and-backend/databases/vendored/migrate/database/util.go#L13) `GenerateAdvisoryLockId`. Hashes database, schema and table into one stable number, so separate apps in one server do not block each other.
- **Migrations from embed.FS**: [`source/iofs/iofs.go:41`](../../data-and-backend/databases/vendored/migrate/source/iofs/iofs.go#L41) `PartialDriver`. Reads any io/fs file system and rejects two files with the same version and direction.
- Use it to: run SQL migrations from Go; embed migrations in a Go binary; stop two app instances migrating at once; Postgres advisory lock
- Copy with it: `migrate.go`; `migration.go`; `database/driver.go`; `database/util.go`; `source/driver.go`; `source/migration.go`; `source/parse.go`
- Needs: github.com/jackc/pgx/v5 (or another database driver)
- Change: Import github.com/golang-migrate/migrate/v4 with only the drivers you need and use source/iofs with go:embed. Treat ErrNoChange as success. Put BEGIN/COMMIT inside each migration file if you want it atomic.
- Watch out: The engine does not wrap a migration in a transaction, so a failed file can be half applied. On lock timeout the goroutine calling Lock keeps waiting and may take the lock later. A code comment admits unlock can deadlock. x-multi-statement splits on every semicolon, which breaks function bodies and strings. Opening by URL keeps the leading slash in the database name while WithInstance asks the server for it, so the two ways look like they produce different lock ids for the same database. Drop removes every table in the current schema.

### kysely-org/kysely

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/databases/vendored/kysely/) · [upstream](https://github.com/kysely-org/kysely)

Type-safe SQL query builder for TypeScript with its own migration runner, abortable queries and plugins that rewrite the query tree.

- **Migration runner**: [`src/migration/migrator.ts:65`](../../data-and-backend/databases/vendored/kysely/src/migration/migrator.ts#L65) `Migrator`. Holds a database lock on one connection, uses a transaction only where the database supports DDL in one, refuses to run when an applied migration is missing or out of order, and returns a status for each migration including the ones not reached.
- **Migration lock for Postgres**: [`src/dialect/postgres/postgres-adapter.ts:18`](../../data-and-backend/databases/vendored/kysely/src/dialect/postgres/postgres-adapter.ts#L18) `acquireMigrationLock`. Advisory lock with a fixed id and a one hour lock_timeout, so a waiting instance does not hang for ever.
- **Abortable wait**: [`src/util/abort.ts:124`](../../data-and-backend/databases/vendored/kysely/src/util/abort.ts#L124) `waitOrAbort`. Races any promise against an AbortSignal and always removes the listener, so long-lived signals do not leak. Adds when it was aborted to the error.
- **Empty IN lists**: [`src/plugin/handle-empty-in-lists/handle-empty-in-lists.ts:44`](../../data-and-backend/databases/vendored/kysely/src/plugin/handle-empty-in-lists/handle-empty-in-lists.ts#L44) `replaceWithNoncontingentExpression`. Turns 'in ()' into a false condition and 'not in ()' into a true one, instead of a syntax error from the database.
- Use it to: run TypeScript migrations safely from several instances; cancel a database query with AbortSignal; handle empty IN lists in SQL
- Copy with it: `src/util/deferred.ts`; `src/util/object-utils.ts`
- Needs: kysely npm package; a database driver such as pg
- Change: Use the npm package. To lift only waitOrAbort, take src/util/abort.ts with deferred.ts and getMessage from object-utils.ts, and drop the dialect parts.
- Watch out: Migrations have no checksums, so edited files go unnoticed. Migrating down skips a migration without a down function and leaves its row in place. By default an abort only stops waiting; the query keeps running in the database unless you choose the cancel or kill strategy.

### pocketbase/pocketbase

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/databases/vendored/pocketbase/) · [upstream](https://github.com/pocketbase/pocketbase)

Go backend on SQLite. The tools packages stand alone: a filter language parser that builds parameterised WHERE clauses, a search/paging provider, a cron ticker and an HTTP router. The core and apis packages hold records, auth, realtime and settings.

- **Filter language to parameterised SQL**: [`tools/search/filter.go:51`](../../data-and-backend/databases/vendored/pocketbase/tools/search/filter.go#L51) `BuildExprWithLimit`. Every literal becomes a bound parameter and every field goes through a resolver you control. Caps the number of expressions, caches up to 500 parsed filters, escapes LIKE wildcards, and uses IS NOT so != also matches NULL rows. For multi-value relations it adds a NOT EXISTS check so 'all match' and 'any match' differ.
- **Search, sort and page provider**: [`tools/search/provider.go:230`](../../data-and-backend/databases/vendored/pocketbase/tools/search/provider.go#L230) `Exec`. Limits filter length, sort count and sort name length, clamps page size, runs the count and the page query at the same time, and lets callers skip the count.
- **Cron expression parser**: [`tools/cron/schedule.go:94`](../../data-and-backend/databases/vendored/pocketbase/tools/cron/schedule.go#L94) `NewSchedule`. Dependency-free parser for lists, ranges, steps and @daily style macros with bounds checks on every part.
- **SQLite lock retry**: [`core/db_retry.go:43`](../../data-and-backend/databases/vendored/pocketbase/core/db_retry.go#L43) `baseLockRetry`. Retries up to a set count with growing waits (100 ms to 1 s) only when the error text says the database or table is locked.
- Use it to: turn a user filter string into safe SQL; paginated search API in Go; small cron scheduler in Go; SQLite retry on database is locked; fixed-window rate limiter per IP
- Copy with it: `tools/search`; `tools/cron`; `tools/security`; `tools/store`; `tools/list`; `tools/inflector`; `tools/routine`; `tools/dbutils`
- Needs: github.com/pocketbase/dbx; github.com/ganigeorgiev/fexpr; github.com/spf13/cast; modernc.org/sqlite
- Change: Import the module and use tools/search and tools/cron directly. Give NewSimpleFieldResolver an explicit field list: an empty list allows every field. The SQL uses SQLite forms (IS with values, JSON_EXTRACT), so rewrite those parts for Postgres. Open SQLite with the same pragmas as core/db_connect.go, busy_timeout first.
- Watch out: Cron.Stop holds the write lock while sending on an unbuffered channel; if the ticker goroutine is at that moment waiting for the read lock in runDue, both block. Cron needs day-of-month and day-of-week to both match (standard cron uses either) and rejects 7 for Sunday. filter.go imports encoding/json/v2, so it needs a Go toolchain that ships it. The rate limiter is in memory and fixed-window, so bursts across a window edge pass. The retry sleeps without watching the context.

### prometheus-community/postgres_exporter

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/postgres_exporter/) · [upstream](https://github.com/prometheus-community/postgres_exporter)

Go program that queries Postgres system views and serves the results as Prometheus metrics. The local copy has the command, config and older exporter packages; the current collectors live in the collector folder, which is absent.

- **Hide secrets in database errors**: [`config/redact.go:45`](../../data-and-backend/databases/vendored/postgres_exporter/config/redact.go#L45) `RedactError`. Removes the whole connection string and any piece of it, such as a password quoted by the driver, in plain, URL-escaped and quoted forms. Works even when the string is malformed, and keeps the original error reachable for errors.Is.
- **Collector runner**: [`collector/collector.go:416`](../../data-and-backend/databases/vendored/postgres_exporter/collector/collector.go#L416) `execute`. Buffers each collector's metrics and publishes them only if it succeeded, so a half-failed query never shows partial numbers. Reports duration and success for every collector.
- **Query statistics per Postgres version**: [`collector/pg_stat_statements.go:169`](../../data-and-backend/databases/vendored/postgres_exporter/collector/pg_stat_statements.go#L169) `pgStatStatementsQuery_PG17`. Separate SQL for versions before 13, 13 to 16 and 17 up, where columns were renamed. Skips the cheapest tenth of queries, limits the row count and drops duplicate label sets that would fail a scrape.
- **Connection string for logs**: [`config/dsn.go:72`](../../data-and-backend/databases/vendored/postgres_exporter/config/dsn.go#L72) `GetConnectionString`. Parses URL and key=value forms, prints only an allow list of parameters in logs, and builds the right form for Unix sockets.
- Use it to: Postgres metrics for Prometheus; remove passwords from connection errors; scrape many databases with one exporter; slow query statistics as metrics
- Copy with it: `config/redact.go`; `config/dsn.go`
- Needs: github.com/prometheus/client_golang; github.com/lib/pq; github.com/blang/semver/v4
- Change: Run the released exporter with a user that has the pg_monitor role. In your own Go service copy config/redact.go with config/dsn.go for safe error logs.
- Watch out: The probe address takes any target from the request and connects to it, so keep it off public networks. A comment there says it has no timeout of its own. Query text as a label can hold private data and creates many series; it is optional.

### sqlalchemy/alembic

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/databases/vendored/alembic/) · [upstream](https://github.com/sqlalchemy/alembic)

Python migration tool for SQLAlchemy. It keeps revisions as a graph, compares models with the live database to write migrations, and runs them with the right transaction handling per database.

- **SQLite table rebuild**: [`alembic/operations/batch.py:226`](../../data-and-backend/databases/vendored/alembic/alembic/operations/batch.py#L226) `ApplyBatchImpl`. Does ALTERs SQLite cannot: builds a temporary table, copies rows with INSERT FROM SELECT, drops the old one, renames, then recreates indexes. Carries over named constraints and self-referencing foreign keys, warns when an unnamed CHECK would be lost, and drops the temporary table if the copy fails.
- **Revision graph**: [`alembic/script/revision.py:121`](../../data-and-backend/databases/vendored/alembic/alembic/script/revision.py#L121) `RevisionMap`. Supports branches, merges, labels and cross-branch dependencies, and detects cycles by intersecting what is reachable from the heads with what is reachable from the bases.
- **Index and constraint diff**: [`alembic/autogenerate/compare/constraints.py:51`](../../data-and-backend/databases/vendored/alembic/alembic/autogenerate/compare/constraints.py#L51) `_compare_indexes_and_uniques`. Compares by signature, and deals with databases that report one unique constraint as both a constraint and an index, which otherwise produces endless false diffs.
- **Autocommit section**: [`alembic/runtime/migration.py:274`](../../data-and-backend/databases/vendored/alembic/alembic/runtime/migration.py#L274) `autocommit_block`. Commits the open transaction, switches the connection to AUTOCOMMIT for statements such as CREATE INDEX CONCURRENTLY, then restores the isolation level and opens a new transaction.
- Use it to: generate database migrations from SQLAlchemy models; alter a column in SQLite; handle branched migration history; run CREATE INDEX CONCURRENTLY in a migration
- Needs: SQLAlchemy; Mako
- Change: pip install alembic. Nothing needs lifting out; write env.py and revisions. Use batch_alter_table for SQLite and name your constraints.
- Watch out: No migration lock was seen in the code read, so two deploys can migrate at once: take your own advisory lock in env.py. autocommit_block commits earlier work, so a later failure leaves a half-applied revision. Temporary table names are cut to 50 characters, so very long names could collide. Postgres default comparison runs a query against the live database.

### sqlalchemy/sqlalchemy

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/databases/vendored/sqlalchemy/) · [upstream](https://github.com/sqlalchemy/sqlalchemy)

Python SQL toolkit and ORM. The local copy keeps the examples and event system; the engine, pool, ORM and compiler are upstream only.

- **Global query filter**: [`examples/extending_query/filter_public.py:32`](../../data-and-backend/databases/vendored/sqlalchemy/examples/extending_query/filter_public.py#L32) `_add_filtering_criteria`. Adds a WHERE rule to every ORM SELECT, including joins, through with_loader_criteria. Skips column refreshes and relationship loads because the option already travels with them, and allows an explicit opt-out. Right base for soft delete or tenant filters.
- **Connection pool**: [`lib/sqlalchemy/pool/impl.py:44`](../../data-and-backend/databases/vendored/sqlalchemy/lib/sqlalchemy/pool/impl.py#L44) `QueuePool`. Bounded pool with overflow and wait timeout. Reserves the overflow slot before connecting and gives it back if connecting fails, so errors do not leak capacity.
- **Flush ordering**: [`lib/sqlalchemy/orm/unitofwork.py:156`](../../data-and-backend/databases/vendored/sqlalchemy/lib/sqlalchemy/orm/unitofwork.py#L156) `UOWTransaction`. Sorts saves and deletes by dependency. When tables depend on each other in a cycle it breaks only those steps into per-row actions and re-sorts.
- **Query result cache**: [`examples/dogpile_caching/caching_query.py:31`](../../data-and-backend/databases/vendored/sqlalchemy/examples/dogpile_caching/caching_query.py#L31) `ORMCache`. Hooks ORM execution, builds the cache key from the compiled-statement key plus parameters, and merges frozen results back into the session without another query.
- Use it to: pool database connections in Python; add a soft delete filter to every ORM query; cache ORM query results in Redis or memory; order inserts and deletes by foreign key; keep old versions of rows
- Copy with it: `examples/dogpile_caching/environment.py`
- Needs: greenlet for async use; dogpile.cache for the cache example
- Change: pip install sqlalchemy; copy only the example recipes and swap in your own mixin and column. topological.py in lib/sqlalchemy/util is small enough to reuse as an idea for any dependency sort.
- Watch out: The local copy cannot be imported: only exc.py, event and a few top-level files are present under lib. The filter example does not cover raw SQL or Core statements, so it is not a security boundary by itself. The cache example has no automatic invalidation. pool_pre_ping is off unless you turn it on.

### sqlite/sqlite

**Reuse as is** · `Public-Domain` · [local copy](../../data-and-backend/databases/vendored/sqlite/) · [upstream](https://github.com/sqlite/sqlite)

The SQLite library and its tools. The local copy holds the tool folder, docs and build scripts, not the library source. The most liftable parts are standalone C tools that use only the public SQLite API.

- **Page-level sync of a live database**: [`tool/sqlite3_rsync.c:2819`](../../data-and-backend/databases/vendored/sqlite/tool/sqlite3_rsync.c#L2819) `replicaSide`. Compares hashes of page ranges first and only splits ranges that differ, so little is sent when little changed. Writes the replica in one transaction, keeps WAL mode, negotiates a protocol version and reports a page size mismatch instead of corrupting the copy.
- **Incremental online backup**: [`src/backup.c:158`](../../data-and-backend/databases/vendored/sqlite/src/backup.c#L158) `sqlite3_backup_step`. Copies a few pages per call so readers and writers can continue, returns busy when the source is being written, copes with different page sizes, and changes the schema version at the end so other connections reload the copy.
- **Database diff tool**: [`tool/sqldiff.c:488`](../../data-and-backend/databases/vendored/sqlite/tool/sqldiff.c#L488) `diff_one_table`. Emits INSERT, UPDATE and DELETE statements that turn one file into the other, pairing rows by primary key and handling added columns. The same file can also write a binary changeset.
- Use it to: copy a live SQLite database to another machine; online backup of a SQLite file; diff two SQLite databases into SQL; sync only changed database pages over ssh
- Copy with it: `tool/sqldiff.c`
- Needs: SQLite amalgamation (sqlite3.c, sqlite3.h) built with the dbpage virtual table for the rsync tool
- Change: Use the released amalgamation for the library and call sqlite3_backup_init, step and finish from your language binding. Fetch tool/sqlite3_rsync.c and build it against that amalgamation; it must be installed on both ends.
- Watch out: The local copy has no src folder, so the library cannot be built from it. The rsync tool needs the same page size on both sides and replaces the replica's content, so it is one-way only. Copying a live database file with plain file tools is still unsafe.

### supabase/supabase

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/databases/configs/supabase-docker/) · [core code](../../data-and-backend/databases/vendored/supabase/) · [upstream](https://github.com/supabase/supabase)

Postgres backend platform. The local copy is the self-hosting Docker setup, including the edge function router and the database webhook SQL. The Studio packages with SQL helpers and database checks are upstream only.

- **Edge function router**: [`docker/volumes/functions/main/index.ts:305`](../../data-and-backend/databases/configs/supabase-docker/docker/volumes/functions/main/index.ts#L305) `isValidHybridJWT`. Picks the check from the token's algorithm: HS256 goes only to the shared secret, ES256 and RS256 only to the public key set, anything else is refused. The router also retries up to 3 times when a worker retired before it got the request, and returns typed error codes without internal details.
- **Typed SQL quoting**: [`packages/pg-meta/src/pg-format/index.ts:376`](../../data-and-backend/databases/vendored/supabase/packages/pg-meta/src/pg-format/index.ts#L376) `safeSql`. A branded string type means only quoted or approved fragments can go into a query; plain strings fail type checking. ident quotes reserved words and embedded quotes, literal handles backslashes, arrays, JSON and infinities.
- **Database checks**: [`packages/pg-meta/src/sql/studio/advisor/lints.ts:27`](../../data-and-backend/databases/vendored/supabase/packages/pg-meta/src/sql/studio/advisor/lints.ts#L27) `getLintsSQL`. 28 named SQL checks, among them foreign keys without an index, tables without a primary key, row level security switched off or always true, and exposed security definer functions.
- **Webhook trigger**: [`docker/volumes/db/webhooks.sql:28`](../../data-and-backend/databases/configs/supabase-docker/docker/volumes/db/webhooks.sql#L28) `http_request`. Sends old and new row, operation and table name through pg_net, so the request does not hold up the write, and logs the request id. SECURITY DEFINER with a fixed search_path.
- Use it to: self-host Supabase with Docker Compose; send a webhook from a Postgres trigger; verify old and new Supabase JWTs in an edge function router; quote SQL identifiers and values safely in TypeScript; find missing indexes and open row level security
- Copy with it: `docker/docker-compose.yml`; `docker/volumes`; `docker/setup.sh`
- Needs: Docker Compose; pg_net extension for webhooks; jose and Supabase Edge Runtime for the router
- Change: For self-hosting use the docker folder as a whole and replace every example secret first. The webhook SQL can be lifted alone if pg_net is installed: change the schema and role names. The SQL quoting file needs its reserved word list.
- Watch out: The router checks tokens only when VERIFY_JWT is exactly 'true'. It passes all its environment variables, including any secrets set there, to every function, and checks no audience or issuer. The webhook has a 1 second default timeout, no retry and no signature in the code read. The type safety of safeSql is only at compile time: rawSql and acceptUntrustedSql are plain casts. Several checks assume Supabase's own schemas and roles.

### appwrite/appwrite

**Adapt** · `BSD-3-Clause` · [local copy](../../data-and-backend/databases/vendored/appwrite/) · [upstream](https://github.com/appwrite/appwrite)

Self-hosted backend in PHP on Swoole. The parts read verify ID tokens from login providers, route realtime events to websocket subscribers, and de-duplicate queue redeliveries.

- **ID token verification**: [`src/Appwrite/Auth/OIDC/IdTokenVerifier.php:45`](../../data-and-backend/databases/vendored/appwrite/src/Appwrite/Auth/OIDC/IdTokenVerifier.php#L45) `verify`. Fixes the algorithm to RS256 rather than trusting the token, requires kid, exp and sub, allows 60 seconds of clock skew, rejects a future iat, checks issuer and audience, and compares a raw or SHA-256 nonce with hash_equals.
- **JWKS cache**: [`src/Appwrite/Auth/OIDC/Jwks.php:39`](../../data-and-backend/databases/vendored/appwrite/src/Appwrite/Auth/OIDC/Jwks.php#L39) `getKey`. Caches keys for 6 hours, and an unknown kid triggers at most one refetch per URL per 60 seconds, so key rotation works but random kids cannot flood the provider. Builds the PEM from modulus and exponent itself.
- **Realtime subscriber lookup**: [`src/Appwrite/Messaging/Adapter/Realtime.php:694`](../../data-and-backend/databases/vendored/appwrite/src/Appwrite/Messaging/Adapter/Realtime.php#L694) `getSubscribers`. Finds connections by project, role and channel, then delivers only if the subscription's compiled query matches the payload. convertChannels rewrites 'account' to the caller's own id and drops other account channels.
- **Redelivery guard**: [`src/Appwrite/Event/Redelivery.php:25`](../../data-and-backend/databases/vendored/appwrite/src/Appwrite/Event/Redelivery.php#L25) `Redelivery`. Remembers which targets of an event were already handled for 7 days, and makes the caller decide what to assume when the cache is down.
- Use it to: verify an OIDC ID token in PHP; cache JWKS keys and survive key rotation; fan out realtime events by role and query; stop a redelivered queue message from sending twice
- Needs: PHP; utopia-php libraries (cache, client, database); ahc/jwt for the token verifier; Swoole and Redis for app/realtime.php
- Change: The two OIDC classes are the easiest to lift: swap Appwrite's Exception and Document and the Utopia cache and HTTP client for yours. For websockets read app/realtime.php (local) for the server loop and the adapter for routing.
- Watch out: Most of src/Appwrite is not in the local copy; app/ is. Only RSA signing keys are accepted, so ES256 providers fail. Realtime subscriptions live in the memory of one process, with Redis pub/sub between processes. Redelivery needs an eventId in the payload. The repo also contains Rust crates that were not read.

### ClickHouse/ClickHouse

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/ClickHouse/) · [upstream](https://github.com/ClickHouse/ClickHouse)

Column-store analytics database server in C++. Its codecs and shared helpers sit in separate files, but they still use the project's own exception, metrics and memory types.

- **Double-delta codec for steady integer series**: [`src/Compression/CompressionCodecDoubleDelta.cpp:283`](../../data-and-backend/databases/vendored/ClickHouse/src/Compression/CompressionCodecDoubleDelta.cpp#L283) `compressDataForType`. Stores one bit per value when the step stays the same and longer prefixed codes when it does not. Does the maths on unsigned types so overflow wraps safely, handles the smallest signed value, and the decoder checks output space before each write. The bit layout is written out in comments with examples.
- **Bandwidth throttle with a parent**: [`src/Common/Throttler.cpp:65`](../../data-and-backend/databases/vendored/ClickHouse/src/Common/Throttler.cpp#L65) `throttle`. Lets a caller overdraw its budget and then sleeps for exactly the debt, outside the lock. A throttle can have a parent, so per-query and server-wide limits both apply, and the wait can be capped.
- Use it to: compress timestamps and counters; limit bytes per second for reads or uploads; analytics database for events
- Needs: a ClickHouse server for the database itself
- Change: Run the server for analytics. To reuse the codec, port the two functions and a bit reader and writer to your own project and drop the codec registration around them.
- Watch out: Double delta suits steady sequences; random values grow because each needs a prefix. The throttle sleeps the calling thread, so it does not fit async code.

### debezium/debezium

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/debezium/) · [upstream](https://github.com/debezium/debezium)

Java change data capture: connectors read a database's log and emit one event per row change. The local copy has document, heartbeat and schema naming helpers, not the connectors, snapshot code or event pipeline.

- **Snapshot while streaming**: [`debezium-connector-common/src/main/java/io/debezium/pipeline/source/snapshot/incremental/AbstractIncrementalSnapshotChangeEventSource.java:123`](../../data-and-backend/databases/vendored/debezium/debezium-connector-common/src/main/java/io/debezium/pipeline/source/snapshot/incremental/AbstractIncrementalSnapshotChangeEventSource.java#L123) `readChunk`. Reads a table in key order in chunks between two marker rows written to the log. Rows that also changed in the log during that window are dropped from the chunk, so old values never overwrite new ones. It can pause, resume and continue after a restart.
- **Outbox event router**: [`debezium-connect-plugins/src/main/java/io/debezium/transforms/outbox/EventRouterDelegate.java:96`](../../data-and-backend/databases/vendored/debezium/debezium-connect-plugins/src/main/java/io/debezium/transforms/outbox/EventRouterDelegate.java#L96) `apply`. Turns inserts into an outbox table into messages routed by a column, with the event id as a header for removing duplicates. Ignores deletes, so rows can be removed after writing, and keeps the text payload if JSON parsing fails.
- **Bounded event queue**: [`debezium-connector-common/src/main/java/io/debezium/connector/base/ChangeEventQueue.java:225`](../../data-and-backend/databases/vendored/debezium/debezium-connector-common/src/main/java/io/debezium/connector/base/ChangeEventQueue.java#L225) `doEnqueue`. Blocks the reader when either the record count or the total bytes reach a limit, so a few huge rows cannot fill memory.
- **Heartbeat with a query**: [`debezium-connector-common/src/main/java/io/debezium/heartbeat/DatabaseHeartbeatImpl.java:54`](../../data-and-backend/databases/vendored/debezium/debezium-connector-common/src/main/java/io/debezium/heartbeat/DatabaseHeartbeatImpl.java#L54) `forcedBeat`. Runs a small statement on each beat, which gives a quiet database new log entries to confirm. A failed query is logged and does not stop the stream.
- Use it to: stream database changes to Kafka; transactional outbox pattern; snapshot a table while changes keep flowing; keep a replication slot moving on a quiet database
- Copy with it: `debezium-connector-common/src/main/java/io/debezium/heartbeat`
- Needs: Kafka Connect, or the Debezium embedded engine or server; Java
- Change: Run the released connector and set it up with configuration, including the outbox router. Copy only the outbox table shape and the marker-row method if you build your own reader.
- Watch out: If a chunk query fails, the incremental snapshot logs it, skips the rest of that table and goes on, so watch its notifications for gaps. Incremental snapshots need a primary or chosen key and, by default, write access to a signal table. Events can repeat after a restart, so consumers must handle duplicates.

### duckdb/duckdb

**Adapt** · `MIT` · [local copy](../../data-and-backend/databases/vendored/duckdb/) · [upstream](https://github.com/duckdb/duckdb)

In-process analytical SQL database in C++ that reads CSV, Parquet and its own file format. Its CSV reader works out the file's format by trying many candidates.

- **CSV format detection**: [`src/execution/operator/csv_scanner/sniffer/dialect_detection.cpp:232`](../../data-and-backend/databases/vendored/duckdb/src/execution/operator/csv_scanner/sniffer/dialect_detection.cpp#L232) `AnalyzeDialectCandidate`. Runs every mix of delimiter, quote, escape and comment character over a sample and scores them by how many rows agree on the column count. Copes with junk lines before the header, comment lines, short rows and a trailing delimiter, and prefers formats that really saw quotes.
- Use it to: detect CSV delimiter and quotes; query CSV and Parquet files with SQL; in-process analytics database
- Needs: DuckDB library or a language binding
- Change: Add DuckDB as a library and call its CSV reader or sniffer from SQL. Port only the scoring rules if you need detection in another language; the C++ depends on its scanner and buffer classes.
- Watch out: The scoring is a heuristic, so a single-column or very short file can be read wrongly; set the delimiter yourself when you know it. Only a sample is checked, so later rows can still fail.

### firebase/firebase-js-sdk

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/firebase-js-sdk/) · [upstream](https://github.com/firebase/firebase-js-sdk)

Client SDK for Firebase services. The parts read are the plumbing under Firestore and Auth: backoff, a serial task queue, storage selection and token refresh.

- **Connection backoff**: [`packages/firestore/src/remote/backoff.ts:21`](../../data-and-backend/databases/vendored/firebase-js-sdk/packages/firestore/src/remote/backoff.ts#L21) `ExponentialBackoff`. First attempt is immediate, delays are jittered up to 60 seconds, time already spent since the last attempt is subtracted, and resetToMax jumps to the longest delay when the server says it is overloaded.
- **Serial async queue**: [`packages/firestore/src/util/async_queue_impl.ts:30`](../../data-and-backend/databases/vendored/firebase-js-sdk/packages/firestore/src/util/async_queue_impl.ts#L30) `AsyncQueueImpl`. Runs tasks strictly one after another, stops for good after an unexpected failure, retries IndexedDB transaction errors with backoff and skips the wait when the tab becomes visible again.
- **Auth storage choice**: [`packages/auth/src/core/persistence/persistence_user_manager.ts:44`](../../data-and-backend/databases/vendored/firebase-js-sdk/packages/auth/src/core/persistence/persistence_user_manager.ts#L44) `PersistenceUserManager`. Looks for the user in several storages, moves it to the preferred one that works, and treats a storage that timed out as unreadable, not empty, so the user is not signed out by mistake.
- **Token refresh timer**: [`packages/auth/src/core/user/proactive_refresh.ts:31`](../../data-and-backend/databases/vendored/firebase-js-sdk/packages/auth/src/core/user/proactive_refresh.ts#L31) `ProactiveRefresh`. Refreshes 5 minutes before expiry, backs off from 30 seconds to 16 minutes, retries only network, quota, 429 and 5xx errors, and uses a run id so an old timer cannot fire after stop and start.
- Use it to: exponential backoff for a long-lived connection; serial async queue with retry in the browser; refresh an auth token before it expires; move a signed-in user between browser storages
- Needs: firebase npm package for normal use
- Change: Use the firebase package for Firebase itself. To reuse the pieces, start with backoff.ts: replace its AsyncQueue timer with setTimeout and drop the logger.
- Watch out: The local copy has only auth entry points and a demo, none of these files. In shutdown mode, work added to AsyncQueueImpl never settles, so do not await it. The classes depend on SDK-internal types.

### flyway/flyway

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/flyway/) · [upstream](https://github.com/flyway/flyway)

Java migration engine. It resolves versioned and repeatable scripts, takes a lock on the history table, applies pending migrations one at a time (or as one group), and records version, checksum, time and success for each.

- **Migration loop**: [`flyway-core/src/main/java/org/flywaydb/core/internal/command/DbMigrate.java:70`](../../data-and-backend/databases/vendored/flyway/flyway-core/src/main/java/org/flywaydb/core/internal/command/DbMigrate.java#L70) `migrateGroup`. Re-reads the pending list under the lock before every migration, so a second instance that waited sees what the first one applied. Refuses to continue after a failed row, flags out-of-order versions, and on databases without transactional DDL writes a failed row instead of claiming a rollback.
- **SQL script splitter**: [`flyway-core/src/main/java/org/flywaydb/core/internal/parser/Parser.java:146`](../../data-and-backend/databases/vendored/flyway/flyway-core/src/main/java/org/flywaydb/core/internal/parser/Parser.java#L146) `getNextStatement`. Ends a statement only when a delimiter appears at bracket depth 0 and block depth 0, handles delimiter changes, keeps line and column for errors, and works out per statement whether it can run inside a transaction or be batched.
- **Postgres migration lock**: [`flyway-database/flyway-database-postgresql/src/main/java/org/flywaydb/database/postgresql/PostgreSQLAdvisoryLockTemplate.java:37`](../../data-and-backend/databases/vendored/flyway/flyway-database/flyway-database-postgresql/src/main/java/org/flywaydb/database/postgresql/PostgreSQLAdvisoryLockTemplate.java#L37) `PostgreSQLAdvisoryLockTemplate`. Polls pg_try_advisory_lock with a configurable retry count instead of blocking, offers a transaction-scoped lock as the alternative, and logs rather than throws an unlock failure when the migration itself already failed, so the real error is not hidden.
- **File checksum**: [`flyway-core/src/main/java/org/flywaydb/core/internal/resolver/ChecksumCalculator.java:41`](../../data-and-backend/databases/vendored/flyway/flyway-core/src/main/java/org/flywaydb/core/internal/resolver/ChecksumCalculator.java#L41) `calculate`. CRC32 over lines without their endings and without the BOM, so a CRLF/LF change in git does not look like an edited migration.
- Use it to: run versioned SQL migrations in Java; split a SQL script into statements; stop two deploys migrating at once with a Postgres advisory lock; checksum migration files to detect edits
- Needs: Java, JDBC driver for your database
- Change: Use the flyway-core dependency plus the database module rather than copying: these classes lean on Configuration, Database, Connection and the plugin register. For another language, copy the design: lock, refresh pending list, apply one, record, repeat.
- Watch out: The local copy is mainly documentation, Docker scripts and build files, not the engine. CRC32 detects accidents, not tampering. With group on and a database that lacks transactional DDL, the code itself only logs that behaviour is undefined. No tests were found in the upstream file list searched.

### neondatabase/neon

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/neon/) · [upstream](https://github.com/neondatabase/neon)

Rust storage engine that splits Postgres storage from compute. Page servers keep history as layer files indexed by key and log position; safekeepers store WAL. Several small async utilities stand alone well.

- **Fair leaky-bucket limiter**: [`libs/utils/src/leaky_bucket.rs:133`](../../data-and-backend/databases/vendored/neon/libs/utils/src/leaky_bucket.rs#L133) `RateLimiter`. Stores one timestamp instead of a token counter, so no refill task. Waiters queue through a Notify so a big request is not starved, and a drop guard wakes the next one if a caller is cancelled. Has paused-clock tests.
- **Resettable async once-cell**: [`libs/utils/src/sync/heavier_once_cell.rs:15`](../../data-and-backend/databases/vendored/neon/libs/utils/src/sync/heavier_once_cell.rs#L15) `OnceCell`. One task initialises while others wait; if it fails or is cancelled the next waiter takes over. The value can be taken out and initialised again, which the usual once-cell does not allow.
- **WAL stream decoder**: [`libs/postgres_ffi/src/waldecoder_handler.rs:21`](../../data-and-backend/databases/vendored/neon/libs/postgres_ffi/src/waldecoder_handler.rs#L21) `WalStreamDecoderHandler`. Rebuilds WAL records from arbitrary byte chunks: checks page headers and continuation lengths, joins records across pages, verifies CRC32C, and skips padding after a segment switch.
- **Time-travel layer index**: [`pageserver/src/tenant/layer_map/historic_layer_coverage.rs:62`](../../data-and-backend/databases/vendored/neon/pageserver/src/tenant/layer_map/historic_layer_coverage.rs#L62) `HistoricLayerCoverage`. Keeps a persistent tree version per log position, so finding the file for a key at any past moment is two ordered lookups. Out-of-order inserts must go through the buffered wrapper that rebuilds.
- Use it to: decode the Postgres WAL stream in Rust; async rate limiter with fair queueing in Rust; initialise an async value once and allow resetting it; find which storage file covers a key at a point in time
- Copy with it: `libs/postgres_ffi/src/lib.rs`; `libs/postgres_ffi/src/xlog_utils.rs`
- Needs: tokio; tokio-util; tracing; crc32c
- Change: Take leaky_bucket.rs and heavier_once_cell.rs as single files; drop the ElapsedAccum helper from the latter. The WAL decoder needs the postgres_ffi crate, whose types are generated from Postgres headers for each major version.
- Watch out: The local copy has libs/postgres_ffi, pageserver_api and vm_monitor but not the page server, safekeeper, proxy or utils. libs/utils/src/backoff.rs has no jitter and its first retry waits zero seconds, so do not copy that one for shared services. HistoricLayerCoverage panics on an out-of-order insert.

### nhost/nhost

**Adapt** · `MIT` · [local copy](../../data-and-backend/databases/vendored/nhost/) · [upstream](https://github.com/nhost/nhost)

Backend platform around Postgres and GraphQL, mostly Go services plus a TypeScript client. The parts read are a migration wrapper over golang-migrate, the auth service's token checks and the client's session refresh.

- **Migrations that can go down**: [`internal/lib/pgmigrate/catalog.go:194`](../../data-and-backend/databases/vendored/nhost/internal/lib/pgmigrate/catalog.go#L194) `reconcile`. Stores each migration's up and down SQL with SHA-256 hashes in the database, so an older release can undo migrations it does not ship. Refuses when an applied migration differs from the local file, and archives rather than deletes unapplied ones that changed.
- **Locked, preflighted run**: [`internal/lib/pgmigrate/pgmigrate.go:213`](../../data-and-backend/databases/vendored/nhost/internal/lib/pgmigrate/pgmigrate.go#L213) `migrateUnderLock`. Works under an advisory lock and reads every migration body on the path to the target before running the first one. The clean-up around it uses its own 5 second timeout even if the caller cancelled, rolls back, unlocks and runs DISCARD ALL before the connection returns to the pool.
- **Session refresh across tabs**: [`packages/nhost-js/src/session/refreshSession.ts:75`](../../data-and-backend/databases/vendored/nhost/packages/nhost-js/src/session/refreshSession.ts#L75) `_refreshSession`. Checks under a shared browser lock, then takes the exclusive lock and checks again, so tabs do not spend the same refresh token twice. If the refresh fails while the old token is still valid, it keeps using the old session.
- **Token purpose check**: [`services/auth/go/controller/jwt.go:472`](../../data-and-backend/databases/vendored/nhost/services/auth/go/controller/jwt.go#L472) `Validate`. Pins the signing algorithm, issuer and expiry, then checks the typ header and audience against the expected purpose, so an OAuth2 or provider-state token cannot pass as a session.
- Use it to: roll a Postgres schema back when an older release is deployed; refresh a login session once across browser tabs; keep different JWT types from being used for each other
- Needs: Go, golang-migrate v4, a *sql.DB with at least 2 connections (pgmigrate); navigator.locks in the browser (refreshSession)
- Change: pgmigrate is the cleanest piece: take the whole folder and check its internal imports. For refreshSession.ts supply your own storage and refresh call.
- Watch out: The local copy holds only email templates and configs, none of this. Without navigator.locks the refresh falls back to no locking at all. Tokens without an aud claim are accepted on purpose for older tokens. The advisory lock waits with no limit of its own, so pass a context with a timeout. Down SQL is required for every migration.

### patroni/patroni

**Adapt** · `MIT` · [local copy](../../data-and-backend/databases/vendored/patroni/) · [upstream](https://github.com/patroni/patroni)

Python agent beside each Postgres node. It keeps a leader key in etcd, Consul, ZooKeeper or Kubernetes, decides who may promote by comparing WAL position and timeline over a REST API, and reboots a stuck primary through a watchdog device.

- **Quorum transition planner**: [`patroni/quorum.py:68`](../../data-and-backend/databases/vendored/patroni/patroni/quorum.py#L68) `QuorumStateResolver`. Yields the ordered steps for changing synchronous_standby_names and the shared /sync record so voters and sync nodes always overlap. Resumes from half-finished states and pauses when a stricter setting has not been confirmed by standbys. Pure logic, no I/O.
- **Leader eligibility check**: [`patroni/ha.py:1530`](../../data-and-backend/databases/vendored/patroni/patroni/ha.py#L1530) `_is_healthiest_node`. Refuses promotion if lagging, on an old timeline, or any peer still reports itself primary. Ignores a peer that is ahead only on a diverged timeline, counts quorum votes, and applies site and priority tie-breaks.
- **Hardware watchdog wrapper**: [`patroni/watchdog/linux.py:124`](../../data-and-backend/databases/vendored/patroni/patroni/watchdog/linux.py#L124) `LinuxWatchdogDevice`. Talks to /dev/watchdog with raw ioctls and no library: sets and reads back the timeout and writes the magic V before closing so a clean stop does not reboot the host.
- **Retry with deadline**: [`patroni/utils.py:683`](../../data-and-backend/databases/vendored/patroni/patroni/utils.py#L683) `Retry`. Exponential delay plus jitter bounded by a total deadline on the monotonic clock. Gives up before sleeping past the deadline, and an exception can carry its own sleeptime.
- Use it to: automatic Postgres failover; change synchronous replication quorum safely; keep a Linux watchdog alive so a stuck leader reboots; retry with an overall deadline in Python
- Copy with it: `patroni/collections.py`; `patroni/exceptions.py`; `patroni/watchdog/base.py`
- Needs: PostgreSQL; etcd, Consul, ZooKeeper or Kubernetes; psycopg; urllib3
- Change: Run Patroni as a service for real failover. To lift parts: quorum.py needs only CaseInsensitiveSet and PatroniException; linux.py needs WatchdogBase and WatchdogError from base.py; Retry needs PatroniException.
- Watch out: The local copy lacks ha.py, the dcs backends and the postgresql package, so it cannot run. ha.py is about 3,000 lines and tied to the rest. The planner uses assert for some invariants, which python -O removes. No tests in the local copy.

### pgadmin-org/pgadmin4

**Adapt** · `PostgreSQL` · [local copy](../../data-and-backend/databases/vendored/pgadmin4/) · [upstream](https://github.com/pgadmin-org/pgadmin4)

Flask and React admin tool for Postgres. The most reusable code is upstream: its AI assistant runs model-written SQL inside a read-only transaction and forces the single-statement wire protocol.

- **Read-only SQL runner for LLMs**: [`web/pgadmin/llm/tools/database.py:224`](../../data-and-backend/databases/vendored/pgadmin4/web/pgadmin/llm/tools/database.py#L224) `_execute_readonly_query`. Opens BEGIN TRANSACTION READ ONLY, sends the query as a prepared statement so the server itself rejects a second statement such as a smuggled COMMIT, and always rolls back. The comments explain why parsing the SQL in Python is not enough.
- **Statement pre-filter**: [`web/pgadmin/llm/tools/database.py:209`](../../data-and-backend/databases/vendored/pgadmin4/web/pgadmin/llm/tools/database.py#L209) `_validate_readonly_query`. Rejects empty input, more than one statement, or a first keyword outside SELECT, WITH, EXPLAIN, SHOW, VALUES, TABLE, looking past comments and opening brackets. Labelled as a fast filter, not the security boundary.
- **Session hardening**: [`web/pgadmin/llm/tools/database.py:119`](../../data-and-backend/databases/vendored/pgadmin4/web/pgadmin/llm/tools/database.py#L119) `_connect_readonly`. Sets psycopg prepare_threshold to 0, because prepare=True is ignored when the threshold is None, and names the session so these queries are visible in pg_stat_activity.
- Use it to: let an AI agent query Postgres read-only; block multi-statement SQL injection from an LLM; compact chat history to a token budget; compare two Postgres schemas
- Needs: psycopg 3; sqlparse; Flask (for the rest of pgAdmin)
- Change: Replace get_driver and the connection manager with your own psycopg connection, keeping the three safeguards together. Also connect as a role with only SELECT rights and set statement_timeout.
- Watch out: The local copy holds config, packaging, Helm and a few SQL templates, not the features. A read-only transaction does not stop slow queries or reading sensitive tables, and no statement timeout is set in the code read. The row cap is only added to text starting with SELECT that lacks the word LIMIT anywhere, so WITH queries are fetched in full before trimming; wrapping a query that ends in a semicolon would be a syntax error. Schema diff builds DDL through per-node view classes and a module-level counter, so it is not liftable.

### pgbackrest/pgbackrest

**Adapt** · `MIT` · [local copy](../../data-and-backend/databases/vendored/pgbackrest/) · [upstream](https://github.com/pgbackrest/pgbackrest)

C tool that backs up Postgres clusters and archives WAL to local or object storage. Work is spread over worker processes with an async protocol. The local copy has the storage, database, protocol and info layers, not the backup, restore and archive commands.

- **Backup start checks and standby wait**: [`src/db/db.c:536`](../../data-and-backend/databases/vendored/pgbackrest/src/db/db.c#L536) `dbReplayWait`. Waits for the standby to replay past the backup start point, resets the timer while progress is made, forces a checkpoint, then checks the timeline still matches the primary. dbBackupStart in the same file switches the function name and arguments for Postgres 15 and later.
- **WAL push to several repositories**: [`src/command/archive/push/file.c:139`](../../data-and-backend/databases/vendored/pgbackrest/src/command/archive/push/file.c#L139) `archivePushFile`. Checks the WAL header against the expected system id, stores the SHA-1 in the file name, skips a segment that is already there with the same hash, and refuses to overwrite one with a different hash. Reads the source once for all repositories and records errors per repository.
- **Block incremental filter**: [`src/command/backup/blockIncr.c:75`](../../data-and-backend/databases/vendored/pgbackrest/src/command/backup/blockIncr.c#L75) `blockIncrProcess`. Hashes fixed-size blocks, stores only changed ones grouped into larger compressed units, and writes a map that points unchanged blocks at older backups.
- **Parallel worker loop**: [`src/protocol/parallel.c:93`](../../data-and-backend/databases/vendored/pgbackrest/src/protocol/parallel.c#L93) `protocolParallelProcess`. Waits on all workers with select, turns a worker error into a failed job instead of stopping everything, and asks a callback for the next job per worker.
- Use it to: back up Postgres with point-in-time restore; archive WAL to several repositories; block-level incremental backup; back up from a standby safely
- Copy with it: `src/db`; `src/protocol`; `src/storage`; `src/postgres`
- Needs: PostgreSQL server; libpq; OpenSSL; libxml2; a C compiler and meson
- Change: Install and configure the tool; do not lift the C. It relies on its own memory contexts, exceptions and logging macros. Port the checks from dbBackupStart, dbReplayWait and archivePushFile if you write your own backup job.
- Watch out: The local copy cannot be built: src/common and most of src/command are absent. The parallel loop uses select, which limits file descriptor numbers. SQL is built by string formatting with internal values only.

### pgbouncer/pgbouncer

**Adapt** · `ISC` · [local copy](../../data-and-backend/databases/vendored/pgbouncer/) · [upstream](https://github.com/pgbouncer/pgbouncer)

Single-process, event-driven Postgres proxy in C. Clients borrow server connections per session, transaction or statement. It speaks the wire protocol, including SCRAM login, TLS and named prepared statements.

- **Prepared statements across pooled connections**: [`src/prepare.c:277`](../../data-and-backend/databases/vendored/pgbouncer/src/prepare.c#L277) `ensure_statement_is_prepared_on_server`. Gives each distinct query one server-side name, sends a hidden Parse when this server connection has not seen it and marks the reply to be skipped. Keeps a per-connection LRU and closes the oldest.
- **Safe return of a connection to the pool**: [`src/objects.c:1213`](../../data-and-backend/databases/vendored/pgbouncer/src/objects.c#L1213) `release_server`. Closes the connection instead of reusing it when replies are still outstanding, its lifetime is over or a close was requested; holds it back while a cancel request is in flight; runs the reset query when needed.
- **Rules for opening a new connection**: [`src/objects.c:891`](../../data-and-backend/databases/vendored/pgbouncer/src/objects.c#L891) `launch_new_connection`. One login at a time per pool, a wait after failed logins, a reserve pool after a delay, extra room for cancel requests, and eviction of idle connections before database or user limits block.
- **SCRAM server side**: [`src/scram.c:913`](../../data-and-backend/databases/vendored/pgbouncer/src/scram.c#L913) `build_server_first_message`. Gives unknown users a stable fake salt so logins do not reveal which names exist, and caches derived keys so each login does not repeat the slow hash.
- Use it to: pool Postgres connections; prepared statements through a transaction pooler; SCRAM-SHA-256 server login; when to open a new database connection
- Copy with it: `include`; `src/sbuf.c`; `src/pktbuf.c`; `src/proto.c`; `src/varcache.c`; `src/server.c`; `src/client.c`
- Needs: libevent; OpenSSL (TLS); c-ares (optional DNS)
- Change: Run it as a service in front of Postgres. To reuse the ideas in your own pooler, port release_server and the prepared statement mapping; the C depends on its own socket and list types.
- Watch out: The local copy cannot be built: the libusual library under lib is a submodule and is absent, and scram.c includes common/scram-common.h. The fake SCRAM salt secret is random per process, so a restart changes it for unknown users only. Only one connection per pool is opened at a time, which slows warm-up. The changelog lists a fixed double free in prepared statement handling, so use a current release.

### postgres/postgres

**Adapt** · `PostgreSQL` · [local copy](../../data-and-backend/databases/vendored/postgres/) · [upstream](https://github.com/postgres/postgres)

The PostgreSQL server source. The local copy holds only front-end helper code, a few contrib modules and headers. Those helpers are self-contained enough to learn from or port; the server itself is meant to be run, not copied.

- **Shell and connection string quoting**: [`src/fe_utils/string_utils.c:582`](../../data-and-backend/databases/vendored/postgres/src/fe_utils/string_utils.c#L582) `appendShellStringNoError`. Handles both layers on Windows (caret escapes for cmd.exe, doubled backslashes before quotes), and rejects newlines, which cannot be quoted there. The same file quotes identifiers and breaks invalid multibyte characters so they cannot hide a quote.
- **Parallel query slots**: [`src/fe_utils/parallel_slot.c:339`](../../data-and-backend/databases/vendored/postgres/src/fe_utils/parallel_slot.c#L339) `ParallelSlotsGetIdle`. Reuses an idle connection to the right database, opens one if a slot is free, else waits on all sockets. Supports cancel and checks the select() descriptor limit.
- **SCRAM server exchange**: [`src/backend/libpq/auth-scram.c:109`](../../data-and-backend/databases/vendored/postgres/src/backend/libpq/auth-scram.c#L109) `scram_exchange`. Runs the full proof check even for users that do not exist, to hide timing differences, and checks message length and nonce first. scram_verify_plain_password in the same file checks a plain password with a constant-time compare.
- Use it to: escape shell arguments on Windows and Unix; quote SQL identifiers safely in C; run queries over several connections in parallel; SCRAM password verification; typed hash table in C
- Copy with it: `src/include`
- Needs: libpq
- Change: Port rather than link: these files use PQExpBuffer, pg_log and palloc. In application code use libpq's own PQescapeIdentifier and PQescapeLiteral for SQL, and copy only the Windows shell quoting.
- Watch out: The local copy lacks the server, libpq and src/common, so nothing here builds alone. Connection slots exit the whole process when a descriptor is too large for select().

### prisma/prisma

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/orm/) · [core code](../../data-and-backend/databases/vendored/prisma/) · [upstream](https://github.com/prisma/orm)

TypeScript ORM. The upstream code read is the new TypeScript-only layout: it diffs schema trees, orders the changes and applies them to Postgres with checks around every step.

- **Schema tree diff**: [`packages/1-framework/1-core/framework-components/src/control/schema-diff.ts:168`](../../data-and-backend/databases/vendored/prisma/packages/1-framework/1-core/framework-components/src/control/schema-diff.ts#L168) `diffSchemas`. Compares any two trees of nodes that offer an id, a kind, isEqualTo and children, and reports missing, extra and changed items with their path. Rejects duplicate siblings instead of matching the wrong pair.
- **Change ordering**: [`packages/1-framework/1-core/framework-components/src/control/order-issues-by-dependencies.ts:69`](../../data-and-backend/databases/vendored/prisma/packages/1-framework/1-core/framework-components/src/control/order-issues-by-dependencies.ts#L69) `orderIssuesByDependencies`. Creates things after what they depend on and drops them before it, breaks ties by path so the output is the same every time, and names the nodes when there is a cycle.
- **Checked Postgres runner**: [`packages/3-targets/postgres/1-target/src/core/migrations/runner.ts:256`](../../data-and-backend/databases/vendored/prisma/packages/3-targets/postgres/1-target/src/core/migrations/runner.ts#L256) `applyPlan`. Skips a step whose postcheck already holds, otherwise runs precheck, change and postcheck. The caller wraps everything in one transaction and lock and compares the resulting schema with the expected one before commit.
- **Canonical stringify**: [`packages/1-framework/0-foundation/utils/src/canonical-stringify.ts:46`](../../data-and-backend/databases/vendored/prisma/packages/1-framework/0-foundation/utils/src/canonical-stringify.ts#L46) `canonicalStringify`. Sorts keys and keeps undefined, NaN, -0, bigint, dates and bytes distinct, and throws on cycles, functions and class instances instead of dropping them silently.
- Use it to: diff two database schemas; order schema changes by dependency; make a migration step safe to run again; stable JSON string for cache keys
- Needs: TypeScript; small helpers from @internal/utils; a Postgres driver for the runner
- Change: canonical-stringify.ts and the diff plus ordering pair can be lifted with a few helpers (ifDefined, InvariantError). You must write the nodes that describe your schema. Treat the runner as a design to copy: it is tied to Prisma's contracts.
- Watch out: The local copy holds only example apps. These packages are internal, so expect them to change. Because the runner uses one transaction, statements such as CREATE INDEX CONCURRENTLY cannot run through the path read. The ordering step scans its ready list each time, which is slow for very large schemas.

### rustfs/rustfs

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/rustfs/) · [upstream](https://github.com/rustfs/rustfs)

S3-compatible object storage server in Rust. The parts read are standalone crates around it: proxy header validation, an IAM policy evaluator, a SigV4 signer and an in-process lock table. The storage engine itself was not read.

- **Trusted proxy chain check**: [`crates/trusted-proxies/src/proxy/chain.rs:162`](../../data-and-backend/databases/vendored/rustfs/crates/trusted-proxies/src/proxy/chain.rs#L162) `analyze_hop_by_hop`. Walks the forwarded chain from the right and takes the first address that is not a trusted proxy as the client, so a spoofed left-most X-Forwarded-For entry is ignored. analyze_chain also caps the number of hops and rejects invalid addresses.
- **SigV4 signer**: [`crates/signer/src/request_signature_v4.rs:682`](https://github.com/rustfs/rustfs/blob/8d2f88e354d2b1bce21334bd66cbed44a600d598/crates/signer/src/request_signature_v4.rs#L682) (upstream) `try_sign_v4`. Trims and comma-joins repeated headers for the canonical request and returns typed errors for a missing host or bad header value instead of panicking. The file has tests against AWS examples and a test that secrets are not logged. try_pre_sign_v4 does presigned URLs.
- **IAM policy evaluator**: [`crates/policy/src/policy/policy.rs:69`](../../data-and-backend/databases/vendored/rustfs/crates/policy/src/policy/policy.rs#L69) `is_allowed`. Evaluates Deny statements first, then the owner bypass, then Allow, and defaults to false, so an owner is still stopped by an explicit Deny. Handles conditions, NotAction, NotResource and policy variables, with many tests in the same file.
- **Object read/write lock**: [`crates/lock/src/fast_lock/shard.rs:89`](../../data-and-backend/databases/vendored/rustfs/crates/lock/src/fast_lock/shard.rs#L89) `LockShard`. Atomic fast path, then a queued slow path with a time budget. A drop guard removes readers whose task was cancelled while waiting, and tests cover writer starvation and aborted waiters.
- Use it to: find the real client IP behind trusted proxies in Rust; evaluate S3/IAM JSON policies; sign or presign S3 requests with AWS SigV4; fair in-process read/write object locks
- Needs: Rust; each crate's own Cargo.toml lists its dependencies
- Change: Take one crate at a time from upstream and replace its workspace dependencies. Prefer the try_ functions in the signer; sign_v4 and pre_sign_v4 are older variants that do not return errors. Validate headers through ProxyValidator in crates/trusted-proxies/src/proxy/validator.rs, which ignores them unless the socket peer is trusted.
- Watch out: The local copy holds only examples and benches, none of these crates. The signer sorts query parameters by key only, so repeated keys may be signed in the wrong order. ProxyValidator reports 0.0.0.0 when the peer address is missing. LockShard protects one process, not a cluster.

### sqlc-dev/sqlc

**Adapt** · `MIT` · [local copy](../../data-and-backend/databases/vendored/sqlc/) · [upstream](https://github.com/sqlc-dev/sqlc)

Command line tool in Go that reads a schema and SQL queries, works out parameter and result types, and writes typed Go code. The local copy has the compiler package and many examples, not the parsers, catalog or code generators it calls.

- **Result columns of a query**: [`internal/compiler/output_columns.go:55`](../../data-and-backend/databases/vendored/sqlc/internal/compiler/output_columns.go#L55) `outputColumns`. Resolves tables, subqueries, lateral joins, set-returning functions and RETURNING lists to typed columns, and errors on unknown or ambiguous names.
- **Parameter types from context**: [`internal/compiler/resolve.go:24`](../../data-and-backend/databases/vendored/sqlc/internal/compiler/resolve.go#L24) `resolveCatalogRefs`. Gives each placeholder the type and null rule of the column it is compared with or written to, using the scope it appears in, and names it after that column.
- **Star expansion**: [`internal/compiler/expand.go:113`](../../data-and-backend/databases/vendored/sqlc/internal/compiler/expand.go#L113) `expandStmt`. Replaces * with real column names in the query text, quoting reserved or mixed-case names and prefixing duplicates with the table, so a later schema change does not shift results.
- Use it to: generate typed code from SQL queries; find the output columns of a SQL query; expand SELECT star into columns; check SQL against a schema at build time
- Copy with it: `internal/compiler`
- Needs: the sqlc program
- Change: Install sqlc and run it in your build; commit the generated code. The compiler package is under internal, so other Go modules cannot import it.
- Watch out: The local compiler package cannot build alone. Comments say type inference fails on complex expressions, where a parameter becomes 'any' unless you add a cast. The identifier quoting does not escape a quote inside a name. It handles fixed queries only, not ones built at run time.

### tursodatabase/libsql

**Adapt** · `MIT` · [local copy](../../data-and-backend/databases/vendored/libsql/) · [upstream](https://github.com/tursodatabase/libsql)

A SQLite fork with a Rust client and an HTTP/gRPC server. The client can keep a local replica by pulling WAL frames, or write locally and push frames later. The local copy has the client and top-level server files, not the replication crate or the C source.

- **Offline sync loop**: [`libsql/src/sync.rs:955`](../../data-and-backend/databases/vendored/libsql/libsql/src/sync.rs#L955) `try_pull`. Applies WAL frames one by one and moves its saved position only on a commit frame, so an interrupted pull never records half a transaction. Handles the server moving to a new log generation.
- **Crash-safe metadata file**: [`libsql/src/sync.rs:781`](../../data-and-backend/databases/vendored/libsql/libsql/src/sync.rs#L781) `atomic_write`. Writes to a temp file, flushes it to disk and renames it over the old one. The metadata it stores carries a CRC and version that are checked on load.
- **Replica state machine**: [`libsql-replication/src/replicator.rs:253`](../../data-and-backend/databases/vendored/libsql/libsql-replication/src/replicator.rs#L253) `try_replicate_step`. Moves between handshake, frames and snapshot states, falls back to a snapshot when the log no longer reaches back far enough, and rolls back the injector on error.
- Use it to: embedded SQLite replica synced from a server; push local WAL frames to a remote; crash-safe metadata file; replicate SQLite over the network
- Copy with it: `libsql/src`; `libsql/Cargo.toml`
- Needs: tokio; hyper; serde; crc32fast; libsql-sys
- Change: Add the libsql crate and use its replica or offline sync builder. Copy only atomic_write and the frame position logic if you build your own sync.
- Watch out: sync_offline hides network errors and returns success with no frames, so callers cannot tell offline from up to date. try_pull reports one synced frame whatever the real number. Network failures are not retried, only 5xx replies on push. Page size is fixed at 4096. A conflict returns an error with no merge. A code comment says the checkpoint between generations is not crash-proof, and atomic_write does not flush the folder.

### typeorm/typeorm

**Adapt** · `MIT` · [local copy](../../data-and-backend/databases/vendored/typeorm/) · [upstream](https://github.com/typeorm/typeorm)

Decorator-based ORM for TypeScript. The parts read decide the order in which entities are written, run migration classes, and provide a small dependency graph helper.

- **Insert and delete ordering**: [`packages/typeorm/src/persistence/SubjectTopologicalSorter.ts:9`](../../data-and-backend/databases/vendored/typeorm/packages/typeorm/src/persistence/SubjectTopologicalSorter.ts#L9) `SubjectTopologicalSorter`. Sorts by required foreign keys first and optional ones second, so rows with mandatory parents always follow them. Deletes junction rows first and reverses the order for inserts.
- **Migration runner**: [`packages/typeorm/src/migration/MigrationExecutor.ts:14`](../../data-and-backend/databases/vendored/typeorm/packages/typeorm/src/migration/MigrationExecutor.ts#L14) `MigrationExecutor`. Offers all, each or no transaction, lets one migration opt out, and refuses up front if an override conflicts with 'all'. Fake mode records a migration without running it.
- **Dependency graph**: [`packages/typeorm/src/util/DepGraph.ts:49`](../../data-and-backend/databases/vendored/typeorm/packages/typeorm/src/util/DepGraph.ts#L49) `DepGraph`. Depth-first ordering that reports the full path of a cycle (a -> b -> a), which is more useful than a bare 'cyclic dependency' error.
- Use it to: order inserts and deletes by foreign key; run class-based migrations with a transaction mode per migration; find a dependency cycle in a graph
- Needs: typeorm npm package; a database driver
- Change: Use the npm package for the ORM. DepGraph.ts can be lifted alone: replace TypeORMError with Error. The sorter needs TypeORM's entity metadata, so copy the two-pass idea.
- Watch out: MigrationExecutor.ts contains no lock and no checksum, so two instances can run the same migration and edited files go unnoticed. The sorter throws on a cycle of required foreign keys, and also on a cycle of optional ones between different tables. DepGraph is typed as any throughout. Most of the ORM, including the first two files, is not in the local copy.

### valkey-io/valkey

**Adapt** · `BSD-3-Clause` · [local copy](../../data-and-backend/databases/vendored/valkey/) · [upstream](https://github.com/valkey-io/valkey)

In-memory data store in C, a fork of Redis under a BSD licence. The local copy has the Lua engine module, sample modules, utilities and docs, but none of the core src C files.

- **Hash table with safe scanning during resize**: [`src/hashtable.c:1594`](../../data-and-backend/databases/vendored/valkey/src/hashtable.c#L1594) `hashtableScanDefrag`. Buckets fill one 64-byte cache line with a one-byte tag per entry, checked with SIMD. Resizes step by step across two tables, and its scan cursor still visits every entry that stays present while the table grows or shrinks.
- **Lua sandbox**: [`src/modules/lua/script_lua.c:1641`](../../data-and-backend/databases/vendored/valkey/src/modules/lua/script_lua.c#L1641) `luaSetTableProtectionRecursively`. Makes globals, library tables and their metatables read-only and removes globals that are not on an allow list. The same file stops long scripts from a count hook in a way pcall cannot swallow.
- **Time-boxed expiry cycle**: [`src/expire.c:206`](../../data-and-backend/databases/vendored/valkey/src/expire.c#L206) `activeExpireCycleJob`. Samples keys with a time limit, continues while many samples are expired, and remembers where it stopped so every database gets its turn.
- **Sampled eviction pool**: [`src/evict.c:115`](../../data-and-backend/databases/vendored/valkey/src/evict.c#L115) `evictionPoolPopulate`. Keeps the best eviction candidates from several small random samples, which approximates LRU, LFU or nearest expiry without an ordered list.
- Use it to: cache-friendly hash table in C; sandbox user Lua scripts; approximate LRU eviction; expire keys without blocking
- Copy with it: `src/modules/lua`
- Needs: patched Lua 5.1 from the project's deps folder (for the sandbox)
- Change: Run it as a service for caching. To lift the hash table, take src/hashtable.c and .h with siphash.c, mt19937-64.c, monotonic.c and the allocator and assert shims, then set the hash seed at start.
- Watch out: The local copy has no server source. The hash table is not thread safe and its seed starts at zero, so untrusted keys can be made to collide until you set one. The Lua sandbox needs a Lua build with a read-only table call that stock Lua lacks.

### vitessio/vitess

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/vitess/) · [upstream](https://github.com/vitessio/vitess)

Sharding and connection layer for MySQL, written in Go. The local copy holds example setups, Docker files and one small network package; the server, SQL parser and schema tools are absent.

- **Schema diff to ALTER TABLE**: [`go/vt/schemadiff/table.go:1139`](../../data-and-backend/databases/vendored/vitess/go/vt/schemadiff/table.go#L1139) `TableDiff`. Compares two CREATE TABLE statements and builds one ALTER for columns, keys, constraints, partitions and options. Finds the fewest column moves, can treat a drop plus add in the same place as a rename, and splits off changes MySQL cannot combine.
- **Request buffer for failover**: [`go/vt/vtgate/buffer/shard_buffer.go:157`](../../data-and-backend/databases/vendored/vitess/go/vt/vtgate/buffer/shard_buffer.go#L157) `waitForFailoverEnd`. Holds requests when the primary goes away and releases them once a new one is ready. The normal path takes no lock, the queue is bounded and drops the oldest first, waits have a time limit, and it will not start again right after a recent failover.
- **Deadline on every read and write**: [`go/netutil/conn.go:24`](../../data-and-backend/databases/vendored/vitess/go/netutil/conn.go#L24) `ConnWithTimeouts`. Wraps a connection so each read and write gets a fresh deadline, which catches a stalled peer without limiting the whole session.
- Use it to: generate ALTER TABLE from two schemas; hold requests during a database failover; shard MySQL; compare MySQL schemas in Go
- Copy with it: `go/netutil/conn.go`
- Needs: vitess.io/vitess (Go module); github.com/yudai/golcs
- Change: Import vitess.io/vitess/go/vt/schemadiff for schema comparison. Run Vitess itself only when one MySQL server is no longer enough. Port the buffer's states and rules to your own proxy; it depends on Vitess health events.
- Watch out: The module is large and brings many dependencies. Rename detection is a guess and is off unless you choose it; without it a rename becomes drop and add, which loses data. ConnWithTimeouts panics if you call SetDeadline on it.

### convex/convex-backend

**Reference only** · `FSL-1.1` · link only · [upstream](https://github.com/convex/convex-backend)

Reactive database with a TypeScript client. The server commits transactions through one committer that checks read sets for conflicts; the client keeps query results live over a websocket and replays optimistic updates on top.

- **Optimistic update replay**: [`npm-packages/convex/src/browser/sync/optimistic_updates_impl.ts:172`](https://github.com/convex/convex-backend/blob/0d9c81f39f7a694daddbd7cbdcac35b0dbe40395/npm-packages/convex/src/browser/sync/optimistic_updates_impl.ts#L172) (upstream) `ingestQueryResultsFromServer`. Starts again from fresh server results, drops the mutations the server has confirmed and replays the rest on top, so local guesses never pile up on stale data. Returns only the queries whose result changed.
- **Read-set conflict check**: [`crates/database/src/committer.rs:1130`](https://github.com/convex/convex-backend/blob/0d9c81f39f7a694daddbd7cbdcac35b0dbe40395/crates/database/src/committer.rs#L1130) (upstream) `commit_has_conflict`. Compares what a transaction read with both the committed write log and writes still being persisted, which a version check against committed data alone would miss.
- Use it to: detect write conflicts with read sets; keep optimistic updates correct when server data arrives; push query results to clients when data changes
- Needs: Convex backend or cloud service; convex npm client
- Change: FSL licence: do not copy. Use the convex npm client with a Convex deployment as a dependency, or write your own from the idea: rebuild from server state, then replay unconfirmed mutations.
- Watch out: The repo is FSL-1.1; whether the npm-packages folder has its own licence was not checked. A single committer orders all writes in the code read. Nothing here works without the Convex server.

### Deuxfleurs/garage

**Reference only** · `AGPL-3.0` · link only · [upstream](https://git.deuxfleurs.fr/Deuxfleurs/garage)

S3-compatible object store in Rust that spreads replicas over nodes in different zones. It has no leader: requests go to several nodes and finish when a quorum answers.

- **Quorum calls**: [`src/rpc/rpc_helper.rs:464`](https://git.deuxfleurs.fr/Deuxfleurs/garage/src/commit/d6ae3c216bbf584c617bd2afc8e48a3abf173b71/src/rpc/rpc_helper.rs#L464) (upstream) `try_write_many_sets_inner`. Sends a write to every node, returns once each layout version has its quorum, and lets the slower requests finish in the background. Stops early when too many failed. The read path in the same file asks only as many nodes as needed, nearest first, and replaces failures.
- **Data placement**: [`src/rpc/layout/version.rs:314`](https://git.deuxfleurs.fr/Deuxfleurs/garage/src/commit/d6ae3c216bbf584c617bd2afc8e48a3abf173b71/src/rpc/layout/version.rs#L314) (upstream) `calculate_partition_assignment`. Computes placement as a flow problem: largest usable capacity first, then the least data moved from the previous layout, while keeping replicas in enough zones.
- Use it to: self-hosted S3 storage across sites; quorum reads and writes; assign data to nodes with minimal movement; replicated object store
- Needs: a running Garage cluster; any S3 client
- Change: Run it as a service and talk to it with a normal S3 client. Its AGPL licence rules out copying code into a closed product; use these files to understand the design.
- Watch out: AGPL-3.0. A failed quorum write drops its remaining requests, so some nodes may already hold the data. A comment notes that slow reads do not trigger an extra request to another node.

### liquibase/liquibase

**Reference only** · `FSL-1.1` · link only · [upstream](https://github.com/liquibase/liquibase)

Java changelog migration tool. The code read covers its table-based lock and its checksums: a single lock row is claimed with an UPDATE and the affected row count decides who won.

- **Lock-table mutex**: [`liquibase-standard/src/main/java/liquibase/lockservice/StandardLockService.java:262`](https://github.com/liquibase/liquibase/blob/977f2075679bbf9b89dc07f309a067f504118fd6/liquibase-standard/src/main/java/liquibase/lockservice/StandardLockService.java#L262) (upstream) `acquireLock`. Works on any SQL database: creates and seeds the lock table with up to 10 randomly delayed retries when instances race, treats 0 updated rows as "someone else won" and more than 1 as corruption, and handles SQL Server NOCOUNT hiding the row count. waitForLock reports who holds the lock and since when.
- **Versioned checksum**: [`liquibase-standard/src/main/java/liquibase/change/CheckSum.java:30`](https://github.com/liquibase/liquibase/blob/977f2075679bbf9b89dc07f309a067f504118fd6/liquibase-standard/src/main/java/liquibase/change/CheckSum.java#L30) (upstream) `CheckSum`. Stores the algorithm version in front of the hash (version:hash), so old rows can be recognised after the hashing rules change. Normalises line endings and Unicode form before hashing.
- Use it to: lock a database during migrations with a lock table; version checksums so the algorithm can change; portable migration lock without advisory locks
- Needs: Java, JDBC driver
- Change: FSL licence: do not copy. Run it as a tool or dependency if the licence suits you, or write your own from the idea: UPDATE the lock row and trust only the row count.
- Watch out: The lock is a plain row with no expiry in the code read, so a killed process leaves it locked until someone releases it. Checksums use MD5. The CRLF-normalising stream returns a second CR or LF recursively and only overrides single-byte read().

### MariaDB/server

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/MariaDB/server)

MySQL-compatible SQL server in C and C++. It has a built-in vector index: a layered neighbour graph (HNSW) kept in an ordinary table and cached in memory.

- **Vector graph search**: [`sql/vector_mhnsw.cc:394`](https://github.com/MariaDB/server/blob/d38f9793b941160ef7b32c26fc8de3ad2c280b55/sql/vector_mhnsw.cc#L394) (upstream) `search_layer`. Walks the graph through deleted rows but leaves them out of results, checks eight neighbours at once against a filter of visited nodes, and widens its stop limit slightly so it does not give up in a poor local area. Skips full distance work when a partial distance is already too large.
- **Neighbour choice**: [`sql/vector_mhnsw.cc:1170`](https://github.com/MariaDB/server/blob/d38f9793b941160ef7b32c26fc8de3ad2c280b55/sql/vector_mhnsw.cc#L1170) (upstream) `select_neighbors`. Keeps a link only if the candidate is closer to the new node than to links already kept, then fills free slots with the rejected ones, so the graph stays connected and spread out.
- Use it to: vector search inside a SQL database; nearest neighbour index stored in tables; MySQL-compatible database server
- Needs: a MariaDB server and a client library
- Change: Run MariaDB as a service and create a vector index in SQL. Do not copy the source into a closed product: it is GPL-2.0.
- Watch out: GPL-2.0. Several constants are tuned by hand and marked as heuristics. Results are approximate; a larger search setting trades speed for accuracy.

### mongodb/mongo

**Reference only** · `SSPL-1.0` · link only · [upstream](https://github.com/mongodb/mongo)

Document database server in C++. Its admission code limits request rates with a token bucket that can hold a set number of callers in a queue.

- **Token bucket with a bounded queue**: [`src/mongo/db/admission/rate_limiter.cpp:242`](https://github.com/mongodb/mongo/blob/88e3a2078193f78e4a55bd47d3032497b3df78e2/src/mongo/db/admission/rate_limiter.cpp#L242) (upstream) `acquireToken`. Borrows a future token, tells the caller how long to wait, and rejects at once when the queue is full. A cancelled or dropped wait gives its token and queue slot back, and the wait is shortened by time already spent elsewhere.
- Use it to: rate limiter with a bounded wait queue; reject or delay requests under load; document database
- Needs: a MongoDB server and a driver
- Change: Run MongoDB as a service through a driver. Its licence is SSPL, so rebuild the limiter idea in your own code and do not copy it.
- Watch out: SSPL-1.0 puts conditions on offering MongoDB as a service. The limiter works inside one process only.

### mysql/mysql-server

**Reference only** · `GPL-2.0 / Commercial` · link only · [upstream](https://github.com/mysql/mysql-server)

MySQL server source in C++. For replication it labels each transaction with the last earlier one it depends on, so a replica knows which can run at the same time.

- **Dependencies from changed rows**: [`sql/rpl_trx_tracking.cc:227`](https://github.com/mysql/mysql-server/blob/4573da3722ad8cb3395b032b06f990226dd2db4d/sql/rpl_trx_tracking.cc#L227) (upstream) `Writeset_trx_dependency_tracker::get_dependency`. Remembers the last transaction to touch each row hash and picks the newest conflict as the parent. Falls back to commit order for schema changes, foreign keys, missing keys, non-row logging or an oversized transaction, and clears its bounded history safely.
- Use it to: apply replicated transactions in parallel; find which transactions depend on each other; relational database server
- Needs: a MySQL server and a client library
- Change: Run MySQL as a service. The source is GPL-2.0 or a paid Oracle licence, so reuse the idea in your own code, for example to run queued jobs in parallel when they touch different rows.
- Watch out: GPL-2.0. Two rows whose hashes collide only cost parallelism, but a row set that misses a key would let conflicting work run together.

### percona/percona-xtrabackup

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/percona/percona-xtrabackup)

Backup tool in C++ that copies InnoDB files from a running MySQL server along with the redo log. A companion program streams the backup to S3, Swift, Azure or Google storage.

- **Retry of parallel uploads**: [`storage/innobase/xtrabackup/src/xbcloud/http.cc:342`](https://github.com/percona/percona-xtrabackup/blob/9b916f74d16580c239a14016ae5cd00f53e84d7d/storage/innobase/xtrabackup/src/xbcloud/http.cc#L342) (upstream) `schedule_retry`. Waits with a timer on the event loop so one failing upload does not stall the others, and keeps the failed request's slot so load does not rise during an outage. The callback in the same file re-signs the request before each retry, since old signatures expire.
- Use it to: back up a running MySQL server; stream a backup to S3; retry many uploads without blocking; hot physical backup
- Needs: the xtrabackup and xbcloud programs matching your MySQL version
- Change: Install the programs and call them from a script. The code is GPL-2.0, so do not copy it into a closed product.
- Watch out: GPL-2.0. An option turns off TLS certificate checks; leave it off in production. The program must match the MySQL server version, so check support before you upgrade MySQL.

### redis/redis

**Reference only** · `RSALv2 / SSPLv1 / AGPLv3` · link only · [upstream](https://github.com/redis/redis)

In-memory data store in C. Newer versions add an expiry index for fields inside hashes, so expired fields can be found without sampling.

- **Expiry index**: [`src/ebuckets.c:24`](https://github.com/redis/redis/blob/dfc81be58dcf18a7d9558c19f718589077d23587/src/ebuckets.c#L24) (upstream) `ebExpire`. Groups items by due time and visits only groups that are due. Small sets stay a plain list inside the items; larger ones switch to a radix tree of 16-item segments. The callback may drop an item or give it a new time.
- Use it to: expire millions of items cheaply; timer index by due time; in-memory cache and queue server
- Needs: a Redis server and a client library
- Change: Run Redis as a separate service and use a client library. Do not copy its source. If you need code you can copy, Valkey keeps the BSD licence.
- Watch out: Offered under RSALv2, SSPLv1 or AGPLv3 at your choice; each limits what you may host or keep closed. Items must reserve space for the index's own metadata.

---
[← Databases, ORMs & Backend-as-a-Service](./README.md) · [All best parts](../../BEST-PARTS.md)
