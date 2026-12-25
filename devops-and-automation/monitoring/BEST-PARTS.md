# Best Parts: Monitoring, Incidents & Backups

What to reuse from each project, found by reading its code. 13 projects: 8 adapt, 5 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Decide when an alert starts, continues and ends | **prometheus/prometheus** [`rules/alerting.go:399`](../../devops-and-automation/monitoring/vendored/prometheus/rules/alerting.go#L399) | Full state machine for alerts from metric queries, under a licence that allows copying. | For simple up or down checks use glitchtip/glitchtip-backend (_next_state). To reduce flapping, study the growing delays in netdata/netdata. |
| Send alerts once and retry failed deliveries | **prometheus/alertmanager** [`notify/dedup_stage.go:50`](../../devops-and-automation/monitoring/vendored/alertmanager/notify/dedup_stage.go#L50) | Separates the decision to notify again from delivery and retries, so each part can be reused. | For limited batching of alerts inside one service use SigNoz/signoz. |
| Monitor websites and show uptime | **louislam/uptime-kuma** [`server/uptime-calculator.js:10`](../../devops-and-automation/monitoring/vendored/uptime-kuma/server/uptime-calculator.js#L10) | Ready to run, and its uptime maths handles maintenance periods and restarts. | In a Python or Django app take the outage check from glitchtip/glitchtip-backend. |
| Collect and group application errors | **glitchtip/glitchtip-backend** [`apps/event_ingest/process_event.py:650`](../../devops-and-automation/monitoring/vendored/glitchtip-backend/apps/event_ingest/process_event.py#L650) | MIT licence and accepts Sentry SDK events, with issue creation that is safe under load. | Choose getsentry/sentry when you need its full product and accept its licence; study its message grouping. |
| Keep passwords and card numbers out of logs and error reports | **glitchtip/glitchtip-backend** [`apps/event_ingest/pii_scrubber.py:266`](../../devops-and-automation/monitoring/vendored/glitchtip-backend/apps/event_ingest/pii_scrubber.py#L266) | One file with no outside packages that you can copy. | No other project read here offers a copyable scrubber. |
| Collect traces, metrics and logs and forward them | **open-telemetry/opentelemetry-collector** [`exporter/exporterhelper/internal/queue/persistent_queue.go:63`](../../devops-and-automation/monitoring/vendored/opentelemetry-collector/exporter/exporterhelper/internal/queue/persistent_queue.go#L63) | Works with many vendors and keeps unsent data on disk. | For storing and viewing traces use jaegertracing/jaeger; for one product with logs, metrics and traces use SigNoz/signoz. |
| Back up data and delete old backups by rule | **restic/restic** [`internal/data/snapshot_policy.go:189`](../../devops-and-automation/monitoring/vendored/restic/internal/data/snapshot_policy.go#L189) | The only backup tool in this category, with clear keep-daily, weekly and monthly rules. | No alternative in this category. |
| Run an on-call rota | **grafana-cold-storage/oncall** [`engine/apps/schedules/models/on_call_schedule.py:818`](https://github.com/grafana-cold-storage/oncall/blob/af0fbd40558c9a63bcf438589894c440fc434a54/engine/apps/schedules/models/on_call_schedule.py#L818) (upstream) | The only project here that works out who is on call, with overrides and priorities. | It is archived and AGPL, so use it for ideas only. If you only need routing by time of day use prometheus/alertmanager. |

## Every project

### glitchtip/glitchtip-backend

**Adapt** · `MIT` · [local copy](../../devops-and-automation/monitoring/vendored/glitchtip-backend/) · [upstream](https://gitlab.com/glitchtip/glitchtip-backend)

Django error tracker that accepts Sentry SDK events. The local copy holds event intake, scrubbing, alerts, organizations and Stripe billing; uptime checks and the SSRF guard are upstream.

- **SSRF-safe HTTP client**: [`glitchtip/ssrf_protection.py:224`](../../devops-and-automation/monitoring/vendored/glitchtip-backend/glitchtip/ssrf_protection.py#L224) `request_with_validated_redirects`. Checks the address at the moment of connecting, so DNS rebinding cannot swap it, and checks every redirect including raw IP addresses. Drops credentials when a redirect leaves the origin, allows a configured proxy, and applies one timeout to the whole chain.
- **Sensitive data scrubber**: [`apps/event_ingest/pii_scrubber.py:266`](../../devops-and-automation/monitoring/vendored/glitchtip-backend/apps/event_ingest/pii_scrubber.py#L266) `Scrubber`. Splits keys into words so auth_token is caught but author is not, checks card numbers with Luhn, redacts private keys even when cut off, handles [key, value] pairs, limits nesting depth, and inserts the placeholder literally so it cannot act as a regex reference. Uses only the standard library.
- **Outage confirmation**: [`apps/uptime/tasks.py:95`](../../devops-and-automation/monitoring/vendored/glitchtip-backend/apps/uptime/tasks.py#L95) `_next_state`. Goes down only after N failed checks in a row and recovers on the first success; keeps the counter capped and separates a real change from re-setting a lost baseline.
- **Create an issue once under load**: [`apps/event_ingest/process_event.py:650`](../../devops-and-automation/monitoring/vendored/glitchtip-backend/apps/event_ingest/process_event.py#L650) `_create_issue_and_hash`. Relies on a unique hash per project: the loser of a race catches the integrity error and reads the winner's id. Keeps the transaction inside one synchronous call so async tasks sharing a connection cannot break it.
- Use it to: block SSRF in outbound webhooks in Python; redact passwords and card numbers from logs; confirm an outage before alerting; group errors into issues without duplicates; self-hosted Sentry-compatible errors
- Copy with it: `glitchtip/url_validation.py`; `apps/alerts/webhooks.py`
- Needs: Django; aiohttp; PostgreSQL; gt_rust extension for the intake path; Valkey or Redis (optional)
- Change: The scrubber file can be copied alone. For the SSRF guard take both glitchtip files and replace the two Django settings. The issue code depends on this project's partitioned tables, so copy the pattern, not the SQL.
- Watch out: Below 48 levels of nesting the scrubber leaves data unredacted. Behind an HTTP proxy the connect-time address check covers only the proxy. Email redaction is off unless enabled. The short id counter leaves gaps when a race is lost.

### jaegertracing/jaeger

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/monitoring/vendored/jaeger/) · [upstream](https://github.com/jaegertracing/jaeger)

Distributed tracing backend in Go built on the OpenTelemetry collector. The local copy holds small trace helpers; the trace clean-up steps, adaptive sampling and storage are upstream.

- **Clock skew correction**: [`cmd/jaeger/internal/extension/jaegerquery/internal/adjuster/clockskew.go:39`](../../devops-and-automation/monitoring/vendored/jaeger/cmd/jaeger/internal/extension/jaegerquery/internal/adjuster/clockskew.go#L39) `CorrectClockSkew`. Shifts child spans from other hosts to fit inside the parent, splitting spare time evenly as network delay. Leaves async children alone, refuses shifts above a set maximum, walks without recursion so very deep traces cannot crash the process, and notes each change on the span.
- **Adaptive sampling**: [`internal/sampling/samplingstrategy/adaptive/post_aggregator.go:62`](../../devops-and-automation/monitoring/vendored/jaeger/internal/sampling/samplingstrategy/adaptive/post_aggregator.go#L62) `PostAggregator`. Works out a sampling rate per service and operation to hit a target per second, weighting recent traffic, ignoring small drift, doubling the rate when nothing is seen, and leaving services that do not follow the advice alone. Only the leader calculates.
- **Trace assembly with size limit**: [`internal/jptrace/aggregator.go:26`](../../devops-and-automation/monitoring/vendored/jaeger/internal/jptrace/aggregator.go#L26) `AggregateTracesWithLimit`. Joins consecutive batches of the same trace from a stream, stops at a span limit and marks the trace as cut, and avoids copying when a batch already fits.
- Use it to: correct clock skew between services in traces; adaptive trace sampling per endpoint; fix duplicate span IDs; limit trace size when reading spans
- Copy with it: `internal/jptrace/traces.go`; `internal/jptrace/warning.go`; `internal/jptrace/attributes.go`
- Needs: Go; go.opentelemetry.io/collector/pdata
- Change: Run Jaeger as a service. To lift the adjusters, copy the adjuster folder with internal/jptrace; both work on OpenTelemetry ptrace data. Adaptive sampling also needs its storage and leader-election interfaces.
- Watch out: Local code is mainly helpers, not the tracing backend. Clock skew treats spans with no host attribute as different hosts, so they may be shifted. AggregateTraces needs batches of one trace to arrive together.

### louislam/uptime-kuma

**Adapt** · `MIT` · [local copy](../../devops-and-automation/monitoring/vendored/uptime-kuma/) · [upstream](https://github.com/louislam/uptime-kuma)

Self-hosted uptime monitor in Node and Vue. The local server folder has the main server, uptime maths and settings; the monitor loop, check types and notification senders are upstream.

- **Uptime statistics**: [`server/uptime-calculator.js:10`](../../devops-and-automation/monitoring/vendored/uptime-kuma/server/uptime-calculator.js#L10) `UptimeCalculator`. Keeps minute, hour and day buckets with up, down and maintenance counts and running average, minimum and maximum ping. Reloads the current bucket after a restart so counts are not overwritten, and prunes old rows at most once an hour.
- **Sandboxed JSON query**: [`server/jsonata-sandbox.js:40`](../../devops-and-automation/monitoring/vendored/uptime-kuma/server/jsonata-sandbox.js#L40) `jsonataSandbox`. Runs user JSONata in a separate context with code generation off, time, stack and sequence limits, and passes data in and out only as JSON text, because the library itself lets expressions reach host functions.
- **Notification rules**: [`server/model/monitor.js:1044`](../../devops-and-automation/monitoring/vendored/uptime-kuma/server/model/monitor.js#L1044) `isImportantForNotification`. Table of every status change that should alert: a failed check goes to pending while retries remain, entering or leaving maintenance is silent unless the site is down, and the first result always counts.
- Use it to: calculate uptime percentage for a status page; run user JSON queries safely; decide when a status change needs a notification; monitor websites with alerts
- Copy with it: `server/utils/limit-queue.js`; `src/util.ts`; `server/notification.js`
- Needs: Node.js; jsonata; dayjs; redbean-node (database layer); SQLite or MariaDB
- Change: Run the app for monitoring. jsonata-sandbox.js copies out alone. For the calculator, replace the redbean-node queries with your own store. Copy the status rules as two small pure functions.
- Watch out: The Node vm module separates contexts but is not a full security boundary. UptimeCalculator writes three rows on each check and keeps a static list in memory, so it suits one process. The monitor file is about 2,300 lines and mixes checks, storage and sending. Because the first result always counts, a new healthy monitor also passes the notification test.

### open-telemetry/opentelemetry-collector

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/monitoring/vendored/opentelemetry-collector/) · [upstream](https://github.com/open-telemetry/opentelemetry-collector)

Pipeline that receives, processes and exports logs, metrics and traces. The local copy holds only the service start/stop code and component interfaces; the queue, retry, config and TLS code are upstream.

- **Persistent queue**: [`exporter/exporterhelper/internal/queue/persistent_queue.go:63`](../../devops-and-automation/monitoring/vendored/opentelemetry-collector/exporter/exporterhelper/internal/queue/persistent_queue.go#L63) `persistentQueue`. Stores items plus read and write indexes in any key-value store and updates them in one batch. Remembers items handed to workers and puts them back after a crash, keeps items whose send was cut off by shutdown, skips unreadable entries, and can either block or refuse when full.
- **Retry sender**: [`exporter/exporterhelper/internal/retry_sender.go:48`](../../devops-and-automation/monitoring/vendored/opentelemetry-collector/exporter/exporterhelper/internal/retry_sender.go#L48) `retrySender`. Jittered back-off that caps a server-requested delay at the configured maximum, drops permanent errors at once, gives up early if the next try would pass the deadline, can resend only the failed part, and stops on shutdown.
- **Config reference expansion**: [`confmap/expand.go:29`](../../devops-and-automation/monitoring/vendored/opentelemetry-collector/confmap/expand.go#L29) `expandValueRecursively`. Expands ${env:X} and ${file:x} anywhere in nested config with a limit against loops and $$ escaping, keeps the original text so "0123" stays a string where a string is wanted, and avoids printing secrets in errors.
- **CA file reload**: [`config/configtls/clientcasfilereloader.go:22`](../../devops-and-automation/monitoring/vendored/opentelemetry-collector/config/configtls/clientcasfilereloader.go#L22) `clientCAsFileReloader`. Checks the file hash at most once a second during handshakes, so it works with Kubernetes secret symlink swaps that file watchers miss, and keeps the old certificates if the new file is broken.
- Use it to: crash-safe persistent queue in Go; retry sender with server-requested delay; expand env and file references in config; reload client CA file without restart; collect and forward telemetry
- Copy with it: `component/component.go`
- Needs: Go; github.com/cenkalti/backoff/v5; protobuf; a storage extension for the persistent queue
- Change: Use the collector as a binary, or import exporterhelper when writing an exporter. The queue and retry code is in internal packages: copy it and replace request.Request, the storage client and the protobuf metadata.
- Watch out: The local copy has none of the four best parts. The queue delivers at least once, so receivers must tolerate repeats. Start-up recovery deletes the in-flight entries in a separate batch before adding them back, so a crash at that moment could lose them.

### prometheus/alertmanager

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/monitoring/vendored/alertmanager/) · [upstream](https://github.com/prometheus/alertmanager)

Alert router in Go. Alerts are grouped by route labels, then pass through a chain of stages (cluster wait, inhibition, silences, dedup against a notification log, retry) before an integration sends them.

- **Decide whether to notify again**: [`notify/dedup_stage.go:50`](../../devops-and-automation/monitoring/vendored/alertmanager/notify/dedup_stage.go#L50) `needsUpdate`. Compares the current firing and resolved sets with the last logged notification and returns a named reason. Skips groups that fired and resolved between two flushes, and still clears the log on full resolution when resolved messages are off.
- **Delivery retry loop**: [`notify/retry_stage.go:31`](../../devops-and-automation/monitoring/vendored/alertmanager/notify/retry_stage.go#L31) `RetryStage`. Exponential back-off until the context ends, waits the longer of back-off and the delay the receiver asked for, measures the wait from the end of a slow attempt, stops on unrecoverable errors, and reports the last real error instead of just "timeout".
- **Retry-After parser**: [`notify/util.go:249`](../../devops-and-automation/monitoring/vendored/alertmanager/notify/util.go#L249) `ParseRetryAfter`. Accepts seconds or an HTTP date, and for a date compares against the server's own Date header so local clock skew does not distort the wait. Never returns a negative delay.
- **Mute time windows**: [`timeinterval/timeinterval.go:58`](../../devops-and-automation/monitoring/vendored/alertmanager/timeinterval/timeinterval.go#L58) `ContainsTime`. Handles time zones, negative days of month such as last day, months of different length, and ranges that wrap past the end of a week or year.
- Use it to: deduplicate alert notifications; group alerts before notifying; retry webhook with Retry-After; mute alerts by time window; suppress alerts when a parent alert fires
- Copy with it: `nflog/nflog.go`; `dispatch/dispatch.go`; `inhibit/inhibit.go`
- Needs: Go; github.com/cenkalti/backoff/v5; github.com/prometheus/common
- Change: Easiest is to run it and POST alerts to its v2 API. To lift code, the retry parser and timeinterval package come out most cleanly; the stages need your own alert type and a store for the last notification per group.
- Watch out: The local copy has the API, app start-up, config and templates but not the dispatcher, notify stages, inhibition, silences or time intervals. RetryStage has no attempt limit of its own, so the caller must set a deadline. The default Retrier only retries 5xx; 429 must be added through RetryCodes.

### prometheus/prometheus

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/monitoring/vendored/prometheus/) · [upstream](https://github.com/prometheus/prometheus)

Metrics server in Go. The local rules package turns query results into alerts with pending, firing and inactive states; upstream packages hold the time-series database, query engine, scraper and the queue that ships alerts to Alertmanager.

- **Alert state machine**: [`rules/alerting.go:399`](../../devops-and-automation/monitoring/vendored/prometheus/rules/alerting.go#L399) `Eval`. Tracks each alert by label hash; waits out a hold time before firing, can keep firing through short gaps, moves a firing alert back to pending if the hold time was raised, rejects duplicate label sets, and keeps resolved alerts 15 minutes so the resolved message survives a network or receiver outage.
- **Bounded notification queue**: [`notifier/sendloop.go:30`](../../devops-and-automation/monitoring/vendored/prometheus/notifier/sendloop.go#L30) `sendLoop`. One queue per receiver URL: drops the oldest alerts when full and counts them, batches sends, signals work through a one-slot channel so producers never block, and can drain on shutdown.
- **Config checksum for auto-reload**: [`config/reload.go:33`](../../devops-and-automation/monitoring/vendored/prometheus/config/reload.go#L33) `GenerateChecksum`. Hashes the main YAML plus every file matched by its rule and scrape-config globs, with path and separator bytes included, so renames and moved content are noticed as well as edits.
- Use it to: alert pending firing resolved state machine; bounded in-memory notification queue in Go; detect config file changes by checksum; evaluate alerting rules on a schedule
- Copy with it: `rules/rule.go`; `rules/group.go`; `rules/manager.go`; `template/template.go`; `config/config.go`
- Needs: Go; github.com/prometheus/common; YAML parser
- Change: Run Prometheus as a service for metrics. To reuse the alert logic in your own app, copy the state transitions in Eval and replace promql.Vector, labels and the template expander with your own types.
- Watch out: The send loop does not retry: a batch that fails is counted as dropped, and it relies on the rule being evaluated and sent again. GenerateChecksum covers only rule_files and scrape_config_files, not TLS or credential files. Active alerts live in a map in memory, so your own version needs its own restart recovery.

### restic/restic

**Adapt** · `BSD-2-Clause` · [local copy](../../devops-and-automation/monitoring/vendored/restic/) · [upstream](https://github.com/restic/restic)

Encrypted, deduplicating backup tool in Go. The local copy has the archiver, snapshot data, retention policy and restorer; the repository, encryption and storage backends are upstream only.

- **Retention policy**: [`internal/data/snapshot_policy.go:189`](../../devops-and-automation/monitoring/vendored/restic/internal/data/snapshot_policy.go#L189) `ApplyPolicy`. Applies last, hourly, daily, weekly (ISO week), monthly and yearly counts plus "within" durations and tags in one pass. Also keeps the oldest item while a count is unused, ignores future-dated snapshots when finding the newest, and returns the reason each one was kept.
- **Repository lock with refresh**: [`internal/repository/lock.go:47`](../../devops-and-automation/monitoring/vendored/restic/internal/repository/lock.go#L47) `LockRepo`. Lock held in plain storage: waits with back-off, refreshes every 5 minutes, and cancels the caller's context before the lock can be seen as stale. Uses wall-clock polling so a laptop waking from sleep notices, and freezes the backend while recovering.
- **Storage retry wrapper**: [`internal/backend/retry/backend_retry.go:19`](../../devops-and-automation/monitoring/vendored/restic/internal/backend/retry/backend_retry.go#L19) `Backend`. Wraps any backend: rewinds the body before each upload, deletes partial files unless the backend replaces atomically, gives known-flaky servers five tries on permanent errors, and blocks a file for an hour once its retries run out.
- **Stalled transfer watchdog**: [`internal/backend/watchdog_roundtriper.go:21`](../../devops-and-automation/monitoring/vendored/restic/internal/backend/watchdog_roundtriper.go#L21) `watchdogRoundtripper`. HTTP round tripper that resets its timer on each chunk of progress, so long uploads can continue but a stuck connection is cancelled; a plain client timeout cannot do that.
- Use it to: backup retention policy keep daily weekly monthly; lock an object storage bucket between clients; retry S3 operations with circuit breaker; cancel stalled uploads and downloads; restore files in parallel from packs
- Copy with it: `internal/data/duration.go`; `internal/data/snapshot.go`; `internal/data/tag_list.go`
- Needs: Go; github.com/cenkalti/backoff; an S3, SFTP, local or other storage backend
- Change: Run the restic binary for backups; the packages are under internal/ so Go will not import them. For retention only, copy ApplyPolicy and swap Snapshot for your own type with a time and tags, and drop the debug.Log calls.
- Watch out: The local copy lacks the repository, crypto and backend code, so it cannot do a backup alone. The circuit breaker and permanent-error handling are behind a feature flag. The encryption (AES-CTR with Poly1305) panics on additional data and is its own construction, so use a standard AEAD elsewhere.

### SigNoz/signoz

**Adapt** · `MIT` · [local copy](../../devops-and-automation/monitoring/vendored/signoz/) · [upstream](https://github.com/SigNoz/signoz)

Observability product in Go and React that stores OpenTelemetry data in ClickHouse. The local copy has the schema-diff package, telemetry metadata lookup and set-up code; the query builder, rules and alert manager are upstream.

- **Schema diff across databases**: [`pkg/sqlschema/operator.go:44`](../../devops-and-automation/monitoring/vendored/signoz/pkg/sqlschema/operator.go#L44) `AlterTable`. Compares two table definitions and emits SQL in a safe order (drop constraints, drop, add and change columns, rename, add constraints). Where the database cannot alter columns or constraints, as in SQLite, it rebuilds the table through a temporary copy, and it fills new NOT NULL columns first.
- **Filter text to SQL**: [`pkg/parser/filterquery/sqlcompiler/compiler.go:39`](../../devops-and-automation/monitoring/vendored/signoz/pkg/parser/filterquery/sqlcompiler/compiler.go#L39) `Compile`. Parses a search such as key = value AND NOT (...) with a real grammar and returns a WHERE clause with bound arguments. A resolver you supply decides which keys exist, so unknown columns cannot get through.
- **Bounded alert batcher**: [`pkg/alertmanager/alertmanagerbatcher/batcher.go:13`](../../devops-and-automation/monitoring/vendored/signoz/pkg/alertmanager/alertmanagerbatcher/batcher.go#L13) `Batcher`. Small standalone queue: drops the oldest when full, sends fixed-size batches on a channel and empties the queue on stop.
- Use it to: generate ALTER TABLE for SQLite and Postgres; turn a filter text query into safe SQL; batch alerts in a bounded queue; rotate session tokens; logs traces and metrics on ClickHouse
- Copy with it: `pkg/sqlschema/table.go`; `pkg/sqlschema/column.go`; `pkg/sqlschema/constraint.go`; `pkg/sqlschema/index.go`; `pkg/sqlschema/formatter.go`; `pkg/sqlschema/normalizer.go`; `pkg/sqlschema/sqlschema.go`; `pkg/sqlschema/operator_test.go`
- Needs: Go; github.com/antlr4-go/antlr/v4; github.com/huandu/go-sqlbuilder; ClickHouse for the product itself
- Change: Copy pkg/sqlschema as a whole folder and supply a formatter for your database. For the filter compiler, also take the generated grammar and write a FieldResolver for your columns.
- Watch out: AlterTable changes the old table object in place. It turns existing unique constraints into unique indexes, and DiffIndices reads the new index list by the old index position, which can go out of range or pick the wrong index when the lists differ. A comment in CreateConstraint calls the primary key drop a hack. The batcher blocks on stop if nothing reads its channel. Check folder licences upstream before copying anything marked enterprise.

### getsentry/sentry

**Reference only** · `FSL-1.1` · link only · [upstream](https://github.com/getsentry/sentry)

Error and performance tracker in Django. Before hashing a message it swaps variable parts for placeholders; shared helpers cover Redis rate limits and circuit breaking.

- **Message normaliser for grouping**: [`src/sentry/grouping/parameterization.py:569`](https://github.com/getsentry/sentry/blob/de17df9872c9d8aeb1d2996a2413b22355032bb9/src/sentry/grouping/parameterization.py#L569) (upstream) `Parameterizer`. Runs one combined regex for speed and falls back to checking patterns one by one when a match turns out to be false, so a rejected guess does not hide a later valid match. Skips very long input.
- **Shared circuit breaker**: [`src/sentry/utils/circuit_breaker2.py:322`](https://github.com/getsentry/sentry/blob/de17df9872c9d8aeb1d2996a2413b22355032bb9/src/sentry/utils/circuit_breaker2.py#L322) (upstream) `CircuitBreaker`. Keeps all state in Redis so every process agrees. After the blocked period it enters a recovery phase with a much stricter error limit (10 times by default), and extends that phase when the settings would re-trip on old errors.
- Use it to: group similar error messages; circuit breaker shared through Redis; leaky bucket rate limiter in Python
- Needs: Python; Django; Redis; PostgreSQL
- Change: The FSL licence bars competing use, so do not copy. Run Sentry, or use its client SDKs with GlitchTip. Rebuild the grouping and breaker ideas yourself.
- Watch out: The breaker file says it is still a replacement in progress for an older one. The leaky bucket limiter lets requests through when Redis fails unless told otherwise.

### grafana-cold-storage/oncall

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/grafana-cold-storage/oncall)

On-call schedules and alert escalation in Django. The repository is archived.

- **Work out who is on call**: [`engine/apps/schedules/models/on_call_schedule.py:818`](https://github.com/grafana-cold-storage/oncall/blob/af0fbd40558c9a63bcf438589894c440fc434a54/engine/apps/schedules/models/on_call_schedule.py#L818) (upstream) `_resolve_schedule`. Sorts shifts so overrides come first, then higher priority, and fills time slots in that order, cutting or splitting any shift that overlaps a slot already taken. The same class scores a rota for gaps and for how evenly hours are shared.
- **Escalation runner**: [`engine/apps/alerts/escalation_snapshot/snapshot_classes/escalation_snapshot.py:100`](https://github.com/grafana-cold-storage/oncall/blob/af0fbd40558c9a63bcf438589894c440fc434a54/engine/apps/alerts/escalation_snapshot/snapshot_classes/escalation_snapshot.py#L100) (upstream) `execute_actual_escalation_step`. Copies the escalation chain onto each alert group, so editing the chain does not change incidents already running. Runs one step, stores when the next is due, and supports pause, repeat and stop.
- Use it to: on-call rota with overrides; alert escalation steps; score how fair a rota is
- Needs: Python; Django; Celery
- Change: AGPL and archived: use it as a design to learn from, not a service to start new work on. Rebuild the rota logic from this description.
- Watch out: No more updates from the original owner. The rota resolver re-inserts split shifts with a linear search, which its own notes say should become a binary search or heap.

### grafana/grafana

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/grafana/grafana)

Dashboard and alerting server in Go and TypeScript. The alert scheduler works from a fixed tick and gives each rule a stable offset; the secrets service encrypts with data keys that are themselves encrypted by a provider.

- **Tick scheduler with stable jitter**: [`pkg/services/ngalert/schedule/schedule.go:307`](https://github.com/grafana/grafana/blob/c9cbc00bec70495d54a607bc89855d2960adddcf/pkg/services/ngalert/schedule/schedule.go#L307) (upstream) `processTick`. Every tick compares the stored rules with those running, starts, updates, restarts or stops them, and runs each at a hash-based offset so rules with one interval do not all fire together. Also spreads starts within a tick and measures how far behind it is.
- **Envelope encryption manager**: [`pkg/registry/apis/secret/encryption/manager/manager.go:32`](https://github.com/grafana/grafana/blob/c9cbc00bec70495d54a607bc89855d2960adddcf/pkg/registry/apis/secret/encryption/manager/manager.go#L32) (upstream) `EncryptionManager`. One data key per namespace and provider, created under a lock so only one appears, cached only in encrypted form, and not cached inside a transaction that might roll back.
- Use it to: spread scheduled jobs evenly over an interval; envelope encryption with rotating data keys; dashboards for metrics
- Needs: Go; PostgreSQL, MySQL or SQLite
- Change: AGPL: run Grafana as a separate service and connect through its HTTP API, provisioning files or data source plugins. Do not copy code; write your own version of the ideas.
- Watch out: Rule intervals must be an exact multiple of the base interval or the rule is skipped with a warning. The lock around data key creation is per process, so several servers could each create one unless the store prevents it (not checked).

### grafana/loki

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/grafana/loki)

Log store in Go that indexes labels and keeps compressed chunks. It also finds log patterns by clustering lines with the Drain algorithm.

- **Log pattern detection**: [`pkg/pattern/drain/drain.go:200`](https://github.com/grafana/loki/blob/15cd7ac5ecb0f53bedd140025ed40c940311b497/pkg/pattern/drain/drain.go#L200) (upstream) `Drain`. Groups lines by word count and leading words in a prefix tree, replaces varying words with a placeholder, and stays bounded: a capped number of patterns with least-recently-used removal, a brake when patterns churn too fast, and separate tokenizers for JSON, logfmt and plain text.
- **Replay with back-pressure**: [`pkg/ingester/replay_controller.go:43`](https://github.com/grafana/loki/blob/15cd7ac5ecb0f53bedd140025ed40c940311b497/pkg/ingester/replay_controller.go#L43) (upstream) `replayController`. At 90% of the memory limit during recovery it makes all workers share one flush, and fails with a clear error if a flush frees nothing instead of looping forever.
- Use it to: group log lines into patterns; limit memory while replaying a write-ahead log; store and search logs
- Needs: Go; object storage for production use
- Change: AGPL: run Loki as a service and send logs over its HTTP push API. For pattern detection in your own product, write it from the published Drain paper that the code cites.
- Watch out: Lines with fewer than 4 or more than 80 tokens are skipped by pattern detection. The placeholder is assumed to be three characters long in the de-duplication helper.

### netdata/netdata

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/netdata/netdata)

Host monitoring agent in C and C++. It trains small models per metric to flag unusual values and has its own alert loop.

- **Anomaly check per metric**: [`src/ml/ml.cc:1115`](https://github.com/netdata/netdata/blob/14a1ba51faee33f0ae9530049db7b47e26c6de6b/src/ml/ml.cc#L1115) (upstream) `ml_dimension_predict`. Smooths the last few values and scores them against several stored k-means models; the value counts as unusual only if every model that can judge it agrees, and it stops at the first model that finds it normal. Goes quiet for a metric that raises too many flags.
- **Alert loop with growing delays**: [`src/health/health_event_loop.c:681`](https://github.com/netdata/netdata/blob/14a1ba51faee33f0ae9530049db7b47e26c6de6b/src/health/health_event_loop.c#L681) (upstream) `health_delay_apply_multiplier`. If a status changes again before the last delay ends, the next notification delay is multiplied up to a limit, with separate delays for getting worse and getting better. Reminders are collected in limited batches and sent after the lock is released.
- Use it to: spot unusual metric values without setting thresholds; stop alerts from flapping; watch a server every second
- Needs: C and C++ toolchain
- Change: GPL: run the agent as a separate program and read it through its HTTP API or exporters. Write your own version of the ideas.
- Watch out: The anomaly check returns no result when it cannot get its lock or lacks history. The alert file notes that a reminder can be delayed by one interval if the host goes offline during sending.

---
[← Monitoring, Incidents & Backups](./README.md) · [All best parts](../../BEST-PARTS.md)
