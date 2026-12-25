# Best Parts: Data Pipelines & ETL

What to reuse from each project, found by reading its code. 10 projects: 1 reuse as is, 8 adapt, 1 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Load nested JSON from an API into SQL tables | **dlt-hub/dlt** [`dlt/common/normalizers/json/relational.py:59`](../../data-and-backend/data-pipelines/vendored/dlt/dlt/common/normalizers/json/relational.py#L59) | Splits nested lists into linked child tables with stable row ids, and has pagination, incremental cursors and merge SQL in the same package. | To run existing Singer connectors, use meltano/meltano. |
| Keep history of changing rows (SCD type 2) | **dbt-labs/dbt** [`crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/helpers.sql:50`](https://github.com/dbt-labs/dbt/blob/296d1136b9b1232dc5ba5db851103dc2433e5b74/crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/helpers.sql#L50) (upstream) | Null-safe change checks and a choice of what to do with deleted rows, in SQL you can read. | For Go code that builds the SQL see bruin-data/bruin, but its column comparison misses changes to or from null. |
| Write a multi-server task scheduler on SQL | **apache/airflow** [`airflow-core/src/airflow/jobs/scheduler_job_runner.py:1477`](../../data-and-backend/data-pipelines/vendored/airflow/airflow-core/src/airflow/jobs/scheduler_job_runner.py#L1477) | Row locks, state re-check and starvation handling for priorities and limits. | For a single process running a DAG in memory, bruin-data/bruin has a far smaller scheduler. |
| Limit concurrency across workers with a database | **PrefectHQ/prefect** [`src/prefect/server/models/concurrency_limits_v2.py:254`](../../data-and-backend/data-pipelines/vendored/prefect/src/prefect/server/models/concurrency_limits_v2.py#L254) | Takes slots with one conditional UPDATE and supports decay for rate limits. | For limits by run tag inside a queue daemon, see dagster-io/dagster. |
| Track which daily or hourly partitions are done | **dagster-io/dagster** [`python_modules/dagster/dagster/_core/definitions/partitions/subset/time_window.py:74`](../../data-and-backend/data-pipelines/vendored/dagster/python_modules/dagster/dagster/_core/definitions/partitions/subset/time_window.py#L74) | Stores merged time ranges and supports union, intersection and difference. | To map partitions between daily, weekly and monthly data, see apache/airflow. |
| Detect odd values in pipeline metrics | **bruin-data/bruin** [`pkg/anomaly/detector.go:291`](../../data-and-backend/data-pipelines/vendored/bruin/pkg/anomaly/detector.go#L291) | Twelve or so methods behind one function, each scoring a point only from earlier points. | No other project read here has a comparable detector. |
| Persist fast-changing state so it survives a crash | **apache/nifi** [`nifi-commons/nifi-write-ahead-log/src/main/java/org/apache/nifi/wali/SequentialAccessWriteAheadLog.java:66`](../../data-and-backend/data-pipelines/vendored/nifi/nifi-commons/nifi-write-ahead-log/src/main/java/org/apache/nifi/wali/SequentialAccessWriteAheadLog.java#L66) | Append-only journal plus snapshots, with whole-transaction recovery. | If a database is already present, use its transactions instead. |

## Every project

### dlt-hub/dlt

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/dlt/) · [upstream](https://github.com/dlt-hub/dlt)

Python library that extracts data, infers and evolves a schema, splits nested JSON into tables and loads it to many destinations. The local copy has the query layer over loaded data; extract, normalise and load are upstream.

- **Nested JSON to tables**: [`dlt/common/normalizers/json/relational.py:59`](../../data-and-backend/data-pipelines/vendored/dlt/dlt/common/normalizers/json/relational.py#L59) `DataItemNormalizer`. Flattens objects into columns and lists into child tables, with parent ids and list positions. Child ids are derived from the parent, so reloading the same root row gives the same keys, and a depth limit stops endless nesting.
- **Merge SQL generator**: [`dlt/destinations/sql_jobs.py:189`](../../data-and-backend/data-pipelines/vendored/dlt/dlt/destinations/sql_jobs.py#L189) `SqlMergeFollowupJob`. Writes delete-insert, upsert and SCD2 SQL for a root table and all its child tables, with deduplication, hard deletes and statements that are safe to run again.
- **Incremental cursor filter**: [`dlt/extract/incremental/transform.py:176`](../../data-and-backend/data-pipelines/vendored/dlt/dlt/extract/incremental/transform.py#L176) `JsonIncremental`. Keeps rows equal to the last cursor value but removes those already loaded by hash, so ties at the boundary are neither lost nor doubled. Handles missing cursors and time zone mismatch.
- **REST pagination client**: [`dlt/sources/helpers/rest_client/client.py:55`](../../data-and-backend/data-pipelines/vendored/dlt/dlt/sources/helpers/rest_client/client.py#L55) `RESTClient`. One paginate loop over link, cursor, offset and page number styles, which can guess the style and the data path from the first response.
- Use it to: load nested JSON into relational tables; incremental API extraction with a cursor; paginate a REST API; merge or SCD2 load into SQL
- Needs: dlt; sqlglot (dataset queries)
- Change: Install dlt and write a source; there is little reason to copy. The local dlt/dataset/_join.py can join parent and child tables from the schema if you query the result.
- Watch out: Merge without a primary or merge key just appends. SCD2 closes every active row missing from the batch unless a merge key or scope limits it. At debug log level the REST client logs headers, parameters and body, which may hold secrets. Guessed pagination can be wrong, and the library itself advises setting it explicitly.

### apache/airflow

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/airflow/) · [upstream](https://github.com/apache/airflow)

Workflow scheduler for Python DAGs backed by a SQL database. The scheduler picks runnable task rows under pool, run, task and executor limits, and several schedulers can share one database.

- **Task picker under concurrency limits**: [`airflow-core/src/airflow/jobs/scheduler_job_runner.py:1477`](../../data-and-backend/data-pipelines/vendored/airflow/airflow-core/src/airflow/jobs/scheduler_job_runner.py#L1477) `_select_task_instances_to_queue`. Locks candidate rows with SKIP LOCKED, re-checks their state after the lock, counts slots in memory, and re-queries without starved pools, runs or tasks, so one full pool with high priority tasks cannot block everything else.
- **Candidate query**: [`airflow-core/src/airflow/jobs/scheduler_job_runner.py:1802`](../../data-and-backend/data-pipelines/vendored/airflow/airflow-core/src/airflow/jobs/scheduler_job_runner.py#L1802) `_build_schedulable_tis_query`. Ranks waiting tasks per run with a window function so one large run cannot fill the batch, and ranks ids only before joining back, which avoids sorting full rows.
- **Time partition mapper**: [`airflow-core/src/airflow/partition_mappers/temporal.py:47`](../../data-and-backend/data-pipelines/vendored/airflow/airflow-core/src/airflow/partition_mappers/temporal.py#L47) `_compile_output_format_regex`. Turns a date format such as %Y-Q{quarter} into an anchored regex, so a partition key can be parsed back to its start. Rejects repeated or ambiguous placeholders when it is built rather than in the scheduler loop.
- Use it to: schedule tasks with priorities and pool limits; run several schedulers against one database; map time partitions between datasets; parse a formatted date key back
- Needs: SQLAlchemy; PostgreSQL or MySQL for row locks
- Change: Run Airflow as a service. To write your own picker, port the loop: take a lock, read free slots, select with SKIP LOCKED, filter, re-query with exclusions, mark queued, commit. The regex helper is plain Python and lifts out alone.
- Watch out: The picker depends on Airflow models and assumes the caller already holds the pool lock and commits afterwards. It stops after a fixed number of refill queries, so a cycle can queue fewer tasks than there are slots. Locale directives such as %b are treated as literal text by the regex helper. Local copy lacks the jobs, models, serialization and timetables folders.

### apache/nifi

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/nifi/) · [upstream](https://github.com/apache/nifi)

Java dataflow server where processors pass data through persistent queues. Queue state is protected by a small write-ahead log module; database polling keeps the highest value seen per column.

- **Write-ahead log with snapshots**: [`nifi-commons/nifi-write-ahead-log/src/main/java/org/apache/nifi/wali/SequentialAccessWriteAheadLog.java:66`](../../data-and-backend/data-pipelines/vendored/nifi/nifi-commons/nifi-write-ahead-log/src/main/java/org/apache/nifi/wali/SequentialAccessWriteAheadLog.java#L66) `SequentialAccessWriteAheadLog`. Updates go to a journal first. A checkpoint switches journals under a short write lock and writes the snapshot outside it, then deletes old journals. Recovery loads the snapshot and replays newer journals.
- **Journal file format**: [`nifi-commons/nifi-write-ahead-log/src/main/java/org/apache/nifi/wali/LengthDelimitedJournal.java:53`](../../data-and-backend/data-pipelines/vendored/nifi/nifi-commons/nifi-write-ahead-log/src/main/java/org/apache/nifi/wali/LengthDelimitedJournal.java#L53) `LengthDelimitedJournal`. Applies a transaction only after reading all of it, so a half-written tail is dropped. After any write error it refuses more writes, so later records never follow a damaged one, and very large updates go to a synced side file.
- **Incremental table fetch**: [`nifi-extension-bundles/nifi-standard-bundle/nifi-standard-processors/src/main/java/org/apache/nifi/processors/standard/AbstractQueryDatabaseTable.java:74`](../../data-and-backend/data-pipelines/vendored/nifi/nifi-extension-bundles/nifi-standard-bundle/nifi-standard-processors/src/main/java/org/apache/nifi/processors/standard/AbstractQueryDatabaseTable.java#L74) `AbstractQueryDatabaseTable`. Keeps maximum values in shared state and moves them forward only after the result set was read without error. Can start from the current maximum and split results into batches.
- Use it to: write-ahead log for in-memory state; recover state after a crash; incremental fetch from a database table; visual dataflow with queues
- Copy with it: `nifi-commons/nifi-write-ahead-log/src/main/java`
- Needs: slf4j
- Change: Copy the nifi-write-ahead-log module and implement SerDe for your record type. The table fetch is tied to the processor API, so port the logic.
- Watch out: An update is only guaranteed on disk when forceSync is true. The snapshot keeps every record in a memory map. If a fetch fails after some batches were committed, those rows are read again, so consumers must tolerate repeats. The table fetch uses > on the first maximum column, so rows added later with the same value as the maximum are missed. Local copy has the old org.wali interfaces but not this implementation.

### bruin-data/bruin

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/bruin/) · [upstream](https://github.com/bruin-data/bruin)

Go command-line tool that runs SQL and Python assets as a dependency graph. It builds warehouse-specific load SQL, runs checks and includes a time series anomaly detector.

- **Anomaly detector**: [`pkg/anomaly/detector.go:291`](../../data-and-backend/data-pipelines/vendored/bruin/pkg/anomaly/detector.go#L291) `Detect`. Scores each point only from earlier points, so results match live monitoring. Offers many methods behind one function, learns the season as history grows, and supports minimum change and direction filters.
- **Snowflake load SQL builder**: [`pkg/snowflake/materialization.go:576`](../../data-and-backend/data-pipelines/vendored/bruin/pkg/snowflake/materialization.go#L576) `buildSCD2ByColumnQuery`. Covers replace, append, delete plus insert, merge, time window and two SCD2 modes. Checks required keys and rejects reserved column names before building SQL.
- **In-memory DAG scheduler**: [`pkg/scheduler/scheduler.go:335`](../../data-and-backend/data-pipelines/vendored/bruin/pkg/scheduler/scheduler.go#L335) `Scheduler`. Queues tasks whose parents succeeded, limits tasks per connection, marks children of a failure, and on cancel waits up to 30 seconds for running work so the summary is right.
- Use it to: generate Snowflake merge and SCD2 SQL; run a DAG of tasks with connection limits; detect anomalies in a metric series; check pipeline data quality
- Copy with it: `pkg/anomaly`
- Needs: Go
- Change: pkg/anomaly is the easiest to lift: copy the whole folder. The SQL builder and scheduler take Bruin pipeline and asset types, so define your own small structs. Add null-safe comparison to the SCD2 query.
- Watch out: SCD2 by column compares with !=, so a change to or from null is not seen as a change. SCD2 also closes any current row missing from the source, so feed it full data. The time window delete includes both ends. The delete plus insert SQL creates a temp table inside its transaction; Snowflake commits an open transaction on DDL, so check that it is atomic. Table and column names are placed in SQL unescaped.

### dagster-io/dagster

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/dagster/) · [upstream](https://github.com/dagster-io/dagster)

Data orchestrator built around assets, partitions and runs. A daemon takes queued runs and applies global, per-tag and per-pool limits; partition status is stored as merged time ranges.

- **Run queue daemon**: [`python_modules/dagster/dagster/_daemon/run_coordinator/queued_run_coordinator_daemon.py:196`](../../data-and-backend/data-pipelines/vendored/dagster/python_modules/dagster/dagster/_daemon/run_coordinator/queued_run_coordinator_daemon.py#L196) `_get_runs_to_dequeue`. Pages through the queue so memory stays bounded, keeps first-in order within a priority, and applies tag and pool limits. Pauses a code location that is unreachable instead of failing its runs at once.
- **Compact set of time partitions**: [`python_modules/dagster/dagster/_core/definitions/partitions/subset/time_window.py:74`](../../data-and-backend/data-pipelines/vendored/dagster/python_modules/dagster/dagster/_core/definitions/partitions/subset/time_window.py#L74) `TimeWindowPartitionsSubset`. Stores finished partitions as a short list of merged ranges, with union, intersection, difference and serialization. New ranges are joined to neighbours, even across excluded dates.
- **Crash-safe automatic retry**: [`python_modules/dagster/dagster/_daemon/auto_run_reexecution/auto_run_reexecution.py:149`](../../data-and-backend/data-pipelines/vendored/dagster/python_modules/dagster/dagster/_daemon/auto_run_reexecution/auto_run_reexecution.py#L149) `retry_run`. Looks for a retry already created for the failed run before making one, and submits it if the daemon died in between, so a restart does not start two retries.
- Use it to: dequeue jobs by priority and tag limits; track which time partitions are done; retry failed runs once after a crash; run data assets with partitions
- Needs: dagster
- Change: Use the dagster package for the whole system. For your own queue, port the page, sort, filter, truncate loop and the look-before-create retry. The partition set needs its partitions definition for time arithmetic.
- Watch out: The daemon counts runs in progress without a lock in the code read, so treat it as a single active process. If the pool limit counter fails to load, it logs and stops enforcing pool limits for that pass. Runs from a paused location are added to the tag counters before they are removed, so they can briefly hold back others. The local copy has Helm charts, docs and examples, not the Python core.

### dbt-labs/dbt

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/dbt/) · [upstream](https://github.com/dbt-labs/dbt)

SQL transformation tool, here the Rust version 2 codebase, which still ships its table logic as Jinja SQL macros. Those macros hold the snapshot, merge and schema change patterns and can be read without the Rust engine.

- **Snapshot staging query (SCD type 2)**: [`crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/helpers.sql:50`](https://github.com/dbt-labs/dbt/blob/296d1136b9b1232dc5ba5db851103dc2433e5b74/crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/helpers.sql#L50) (upstream) `default__snapshot_staging_table`. Builds inserts, closes changed rows and handles deleted source rows in one query. Deletes can be ignored, close the row, or add a deleted marker row, and a returning key is reopened.
- **Change detection strategies**: [`crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/strategies.sql:154`](https://github.com/dbt-labs/dbt/blob/296d1136b9b1232dc5ba5db851103dc2433e5b74/crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/strategies.sql#L154) (upstream) `snapshot_check_strategy`. Two ways to detect change: a newer timestamp, or a null-safe comparison of columns. A newly added column counts as a change.
- **Incremental merge SQL**: [`crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/models/incremental/merge.sql:19`](../../data-and-backend/data-pipelines/vendored/dbt/crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/models/incremental/merge.sql#L19) `default__get_merge_sql`. Generates merge, delete plus insert, and overwrite statements with composite keys, chosen update columns and extra predicates that limit the scan of the target.
- **Bounded retry loop**: [`crates/dbt-adapter-engine/src/retry/mod.rs:150`](../../data-and-backend/data-pipelines/vendored/dbt/crates/dbt-adapter-engine/src/retry/mod.rs#L150) `retry_loop`. Small generic Rust loop with a retry count, a total time budget checked before each sleep, and state passed from the error to the next attempt.
- Use it to: keep history of changing rows (SCD type 2); incremental upsert into a warehouse table; handle new columns in incremental loads; retry warehouse connections
- Copy with it: `crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/snapshot_merge.sql`; `crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/models/incremental/on_schema_change.sql`
- Needs: a SQL warehouse with MERGE; Jinja
- Change: Use dbt itself, or render the macros by hand once and keep the SQL. If you copy macros, replace adapter.dispatch, config.get and api.Relation. Apply the staging result with snapshot_merge.sql.
- Watch out: Merge needs a unique key that is unique in the source and not null, or rows are duplicated or the statement fails. sync_all_columns drops target columns that are missing from the source. The default hash uses md5 and turns null into an empty string, so null and empty keys collide. Local copy has only Jinja examples and config; the core crates are upstream.

### mage-ai/mage-ai

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/mage-ai/) · [upstream](https://github.com/mage-ai/mage-ai)

Python web app for building and scheduling pipelines from code blocks. The local copy has the Tornado server, kernel and terminal parts; scheduling and data code are upstream.

- **Authenticated web terminal**: [`mage_ai/server/terminal_server.py:55`](../../data-and-backend/data-pipelines/vendored/mage-ai/mage_ai/server/terminal_server.py#L55) `TerminalWebsocketServer`. Checks token and role before attaching to a shell or replaying its buffer, and again for output and input with a 5 second cache, so a revoked user is cut off quickly. Keeps the working folder inside the project.
- **Process job queue**: [`mage_ai/orchestration/queue/process_queue.py:46`](../../data-and-backend/data-pipelines/vendored/mage-ai/mage_ai/orchestration/queue/process_queue.py#L46) `ProcessQueue`. Queue on multiprocessing with kill by job id, a worker pool that restarts if it dies with jobs waiting, and optional Redis keys so other replicas can see a job.
- **Pipeline run scheduler**: [`mage_ai/orchestration/pipeline_scheduler_original.py:78`](../../data-and-backend/data-pipelines/vendored/mage-ai/mage_ai/orchestration/pipeline_scheduler_original.py#L78) `PipelineScheduler`. Takes a lock per run, finds steps marked running whose job no longer exists, and resets them only if still unfinished, so a crash does not leave a run stuck.
- Use it to: browser terminal over WebSocket with auth; local process job queue; reset jobs whose process died; notebook-style pipeline editor
- Needs: tornado; terminado; psutil; redis (optional)
- Change: The terminal needs terminado and Tornado: replace the OAuth lookup and role check with yours. The queue needs its config object, Redis helper and Sentry/New Relic calls removed.
- Watch out: The terminal accepts any browser origin and allows everyone when REQUIRE_USER_AUTHENTICATION is off, which gives a shell to anyone who can reach the port. The queue checks for a job and then sets its Redis key in two steps, so two replicas can enqueue the same job. Killing uses SIGKILL, so jobs get no clean-up, and a reused process id can look alive.

### meltano/meltano

**Adapt** · `MIT` · [local copy](../../data-and-backend/data-pipelines/vendored/meltano/) · [upstream](https://github.com/meltano/meltano)

Command-line ELT runner that connects Singer taps to targets through process pipes, edits the tap catalog from select patterns, and keeps incremental state in a database, files or cloud storage.

- **Extract-load process supervisor**: [`src/meltano/core/block/extract_load.py:694`](../../data-and-backend/data-pipelines/vendored/meltano/src/meltano/core/block/extract_load.py#L694) `ELBExecutionManager`. Handles the awkward exits in a process chain: loader dies first (stop the extractor), extractor ends first (drain output, then close the next stdin), a middle step fails, or one output line is too long. Raises output handler errors before the loader can commit a partial load.
- **Catalog selection rules**: [`src/meltano/core/plugin/singer/catalog.py:204`](../../data-and-backend/data-pipelines/vendored/meltano/src/meltano/core/plugin/singer/catalog.py#L204) `select_metadata_rules`. Turns patterns such as users.* or !orders.id into ordered rules. Exclusions always win, and choosing a nested field also selects its parents.
- **State store over files or buckets**: [`src/meltano/core/state_store/filesystem.py:52`](../../data-and-backend/data-pipelines/vendored/meltano/src/meltano/core/state_store/filesystem.py#L52) `BaseFilesystemStateStoreManager`. One base class for local disk and cloud storage through smart_open, with lock files that expire after a timeout.
- Use it to: pipe an extractor process into a loader process; run Singer taps and targets; select tables and columns with patterns; store pipeline state in files or cloud buckets
- Needs: structlog; smart_open (state store)
- Change: Use the meltano CLI to run connectors. To supervise your own process pipe, port ELBExecutionManager with its IOBlock interface. The catalog code works on plain Singer catalog dictionaries.
- Watch out: The file lock checks for a lock and then writes one as two steps, so two processes can both get it; use a conditional write if runs can overlap. The lock is deleted on exit without checking who owns it. Local copy has docs, database migrations and schemas but not src/meltano/core.

### PrefectHQ/prefect

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/prefect/) · [upstream](https://github.com/PrefectHQ/prefect)

Python workflow engine with an API server and workers. The parts read are its database concurrency slots, the Postgres query that hands runs to workers, and a transaction object for task results and side effects.

- **Atomic concurrency slots**: [`src/prefect/server/models/concurrency_limits_v2.py:254`](../../data-and-backend/data-pipelines/vendored/prefect/src/prefect/server/models/concurrency_limits_v2.py#L254) `bulk_increment_active_slots`. A single conditional UPDATE takes slots only if they fit, with no read first. Slots can decay per second, so the same table works as a semaphore or a rate limit.
- **Worker queue claim query**: [`src/prefect/server/database/sql/postgres/get-runs-from-worker-queues.sql.jinja`](../../data-and-backend/data-pipelines/vendored/prefect/src/prefect/server/database/sql/postgres/get-runs-from-worker-queues.sql.jinja). Uses lateral joins to give each pool and each queue its own limit based on free slots, orders by queue priority then start time, and locks rows with SKIP LOCKED.
- **Result transactions**: [`src/prefect/transactions.py:259`](../../data-and-backend/data-pipelines/vendored/prefect/src/prefect/transactions.py#L259) `Transaction`. Nested transactions for side effects: children commit with the parent, rollback hooks run in reverse order, and an existing result for the same key marks the work as already done.
- Use it to: shared concurrency limits in a database; rate limit with decaying slots; work queue with per-queue and per-pool limits; roll back side effects when a task fails
- Needs: SQLAlchemy; PostgreSQL (claim query)
- Change: The slot table and the claim SQL port to any app: rename tables and pass limits in. When taking several limits at once, roll back unless the row count equals the number asked for. transactions.py needs the Prefect ResultStore, so replace it with your own store and lock.
- Watch out: bulk_increment_active_slots can update some rows and return False; the function does not undo that, the caller must. A holder that crashes keeps its slots unless leases or decay free them. In the claim query the running counts are read without a lock, so two workers polling together may exceed a limit. Transaction locks apply only at the SERIALIZABLE isolation level. Local copy is mostly docs, examples and config.

### apache/hop

**Reference only** · `Apache-2.0` · [local copy](../../data-and-backend/data-pipelines/vendored/hop/) · [upstream](https://github.com/apache/hop)

Java visual data integration tool, successor to Kettle. The dimension step looks up or updates versioned rows in a warehouse table one input row at a time.

- **Slowly changing dimension step**: [`plugins/transforms/dimensionlookup/src/main/java/org/apache/hop/pipeline/transforms/dimensionlookup/DimensionLookup.java:246`](https://github.com/apache/hop/blob/5eb1b4b3e844a4e30bc068d37cb40280077bde83/plugins/transforms/dimensionlookup/src/main/java/org/apache/hop/pipeline/transforms/dimensionlookup/DimensionLookup.java#L246) (upstream) `lookupValues`. Each column can choose its own behaviour: add a new version, overwrite the current version, or overwrite all versions. Supports auto-increment, sequence, table maximum, UUID and input field keys, and keeps the cache in step with writes.
- **Date range cache**: [`plugins/transforms/dimensionlookup/src/main/java/org/apache/hop/pipeline/transforms/dimensionlookup/DimensionCache.java:55`](https://github.com/apache/hop/blob/5eb1b4b3e844a4e30bc068d37cb40280077bde83/plugins/transforms/dimensionlookup/src/main/java/org/apache/hop/pipeline/transforms/dimensionlookup/DimensionCache.java#L55) (upstream) `DimensionCache`. Finds the version valid at a date by binary search inside one key's rows, treats null ends as open, and checks for bad or zero-length ranges before sorting.
- Use it to: load a slowly changing dimension row by row; cache versioned rows by date; visual ETL on the JVM
- Needs: Java; Apache Hop engine
- Change: Run Hop for visual ETL. For your own code, borrow the per-column update rules and the range search; the classes depend on Hop row metadata and its database layer.
- Watch out: The step works row by row, so it is slow against a remote warehouse compared with one MERGE. Table maximum keys are a read then an insert, so avoid them with parallel writers. The local copy has only configs, Helm files and tool scripts, so all Java is upstream.

---
[← Data Pipelines & ETL](./README.md) · [All best parts](../../BEST-PARTS.md)
