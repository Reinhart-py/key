# Best Parts: Realtime & Platform Infrastructure

What to reuse from each project, found by reading its code. 8 projects: 3 reuse as is, 3 adapt, 2 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Run background jobs in Node.js | **taskforcesh/bullmq** [`src/commands/moveToFinished-14.lua:64`](../../data-and-backend/realtime-and-platform/vendored/bullmq/src/commands/moveToFinished-14.lua#L64) | State changes are atomic, workers hold renewable locks and stalled jobs are recovered. | Use the scheduler in hookdeck/outpost for a small delayed queue in Go. |
| Add rate limits | **supabase/realtime** [`lib/realtime/token_bucket.ex:72`](../../data-and-backend/realtime-and-platform/vendored/realtime/lib/realtime/token_bucket.ex#L72) | Small token bucket with no dependencies that is easy to port. It counts on one server only. | Use Kong/kong when limits must be shared across servers through Redis. |
| Send live updates and check who may listen | **supabase/realtime** [`lib/realtime/tenants/authorization.ex:80`](../../data-and-backend/realtime-and-platform/vendored/realtime/lib/realtime/tenants/authorization.ex#L80) | Reuses Postgres row security to decide access instead of a second set of rules. | Run soketi/soketi as a service if you want the Pusher protocol, noting its AGPL licence. Use partykit/partykit on Cloudflare. |
| Store collaborative documents | **partykit/partykit** [`packages/y-partykit/src/storage.ts:415`](../../data-and-backend/realtime-and-platform/vendored/partykit/packages/y-partykit/src/storage.ts#L415) | Saves Yjs updates as they arrive and merges them later, within Durable Object size limits. | It is tied to Cloudflare. No other project read here stores shared documents. |
| Retry and spread calls between services in Go | **grpc/grpc-go** [`internal/backoff/backoff.go:86`](../../data-and-backend/realtime-and-platform/vendored/grpc-go/internal/backoff/backoff.go#L86) | Short loop with jitter, a cap, reset and context support. | Use the consistent hashing in Kong/kong when the same key must reach the same server. |
| Run a scheduled job on only one server | **Unleash/unleash** [`src/lib/features/scheduler/job-store.ts:77`](https://github.com/Unleash/unleash/blob/5b3c5bd8831933cb144ec67714296e51221b5461/src/lib/features/scheduler/job-store.ts#L77) (upstream) | Shows a simple table design with a lease and an attempt limit. AGPL, so write your own version. | Use taskforcesh/bullmq job schedulers if you already run Redis and need code you can reuse. |
| Translate an app | **i18next/i18next** [`src/Interpolator.js:139`](../../data-and-backend/realtime-and-platform/vendored/i18next/src/Interpolator.js#L139) | Covers variables, plurals, language fallback and loading, and can be installed as a package. | No other project read here does translation. |

## Every project

### grpc/grpc-go

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/realtime-and-platform/vendored/grpc-go/) · [upstream](https://github.com/grpc/grpc-go)

The Go implementation of gRPC. Besides being a library to import, it holds small, clear helpers for backoff, ordered callbacks, weighted picking and connection flow control.

- **Backoff loop**: [`internal/backoff/backoff.go:86`](../../data-and-backend/realtime-and-platform/vendored/grpc-go/internal/backoff/backoff.go#L86) `RunF`. Exponential delay with jitter and a cap. The called function can ask for a reset, and the loop ends when the context ends.
- **Ordered callback runner**: [`internal/grpcsync/callback_serializer.go:38`](../../data-and-backend/realtime-and-platform/vendored/grpc-go/internal/grpcsync/callback_serializer.go#L38) `CallbackSerializer`. Runs callbacks one at a time in order on one goroutine and finishes those already queued when cancelled.
- **Lock-free weighted picker**: [`balancer/weightedroundrobin/scheduler.go:97`](../../data-and-backend/realtime-and-platform/vendored/grpc-go/balancer/weightedroundrobin/scheduler.go#L97) `edfScheduler`. Picks by weight from one atomic counter, with no lock or heap. Backends with no weight yet get the average.
- **Outgoing frame queue with flood protection**: [`internal/transport/controlbuf.go:435`](../../data-and-backend/realtime-and-platform/vendored/grpc-go/internal/transport/controlbuf.go#L435) `controlBuffer`. Swaps whole batches between producer and writer, and slows down a peer that triggers too many replies such as pings or resets.
- Use it to: call services with gRPC in Go; retry loop with backoff in Go; run callbacks in order in Go; weighted load balancing in Go; stop peers flooding a connection
- Copy with it: `internal/buffer/unbounded.go`
- Needs: Go standard library for the helpers; golang.org/x/net/http2 (transport)
- Change: Import the module for gRPC itself. The helpers are in internal packages, which Go does not let other modules import, so copy those files and keep the licence header.
- Watch out: The controlBuffer is tied to the HTTP/2 transport and is best read as a pattern.

### i18next/i18next

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/realtime-and-platform/vendored/i18next/) · [upstream](https://github.com/i18next/i18next)

JavaScript translation library. It looks up keys, fills in variables, picks plural forms and loads language files through a backend plugin.

- **Variable filling**: [`src/Interpolator.js:139`](../../data-and-backend/realtime-and-platform/vendored/i18next/src/Interpolator.js#L139) `interpolate`. Replaces by position rather than by string search, so a value that contains placeholder text is not mixed up. The nesting pattern is written to avoid slow regex backtracking.
- **Loading queue**: [`src/BackendConnector.js:236`](../../data-and-backend/realtime-and-platform/vendored/i18next/src/BackendConnector.js#L236) `queueLoad`. Joins callers asking for the same file into one load, limits parallel reads, and retries with a doubling wait when the backend says it is worth it.
- **Language matching**: [`src/LanguageUtils.js:88`](../../data-and-backend/realtime-and-platform/vendored/i18next/src/LanguageUtils.js#L88) `getBestMatchFromCodes`. Normalises codes, then tries exact, script, language and sibling region before the fallback language.
- **Plural forms**: [`src/PluralResolver.js:85`](../../data-and-backend/realtime-and-platform/vendored/i18next/src/PluralResolver.js#L85) `getSuffix`. Under 100 lines. Uses the built-in Intl.PluralRules, caches rules with a size limit and accepts BigInt counts.
- Use it to: translate a web app; fill variables into translated text; plural forms in any language; pick the best language for a user; load translation files with retry
- Copy with it: `src/logger.js`; `src/utils.js`
- Needs: No runtime packages seen in the files read; needs Intl.PluralRules
- Change: Install the package and set the languages, fallback and backend. Copy PluralResolver or LanguageUtils alone only if you need just that part.
- Watch out: Values written with the unescape marker, or with escapeValue set to false, go into the text raw, so only use that for trusted values or in frameworks that escape. If all retries fail, the namespace is marked failed and only a reload tries it again.

### taskforcesh/bullmq

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/realtime-and-platform/vendored/bullmq/) · [upstream](https://github.com/taskforcesh/bullmq)

Job queue for Node.js on Redis, with a Postgres backend in the source too. Lua scripts make each job state change atomic, and workers hold a renewable lock on each job.

- **Finish a job and fetch the next**: [`src/commands/moveToFinished-14.lua:64`](../../data-and-backend/realtime-and-platform/vendored/bullmq/src/commands/moveToFinished-14.lua#L64) `fetchNextJob`. In one atomic step it checks the lock token, moves the job, updates its parent, trims old jobs, emits events and returns the next job, saving a round trip.
- **Stalled job recovery**: [`src/commands/moveStalledJobsToWait-9.lua:33`](../../data-and-backend/realtime-and-platform/vendored/bullmq/src/commands/moveStalledJobsToWait-9.lua#L33) `stalledCheckKey`. Marks active jobs on one pass and recovers only those with no lock on the next, so slow workers are not mistaken for dead ones. Only one worker checks at a time.
- **Batch lock renewal**: [`src/classes/lock-manager.ts:17`](../../data-and-backend/realtime-and-platform/vendored/bullmq/src/classes/lock-manager.ts#L17) `LockManager`. One timer renews all job locks together and each job gets its own abort signal.
- **Startup migrations for Postgres**: [`src/postgres/migrator.ts:243`](../../data-and-backend/realtime-and-platform/vendored/bullmq/src/postgres/migrator.ts#L243) `runMigrations`. Runs all steps in one transaction under an advisory lock, so several servers can start at once, and refuses clients that are too old.
- Use it to: background job queue in Node.js; recover jobs from crashed workers; retry failed jobs with backoff; run database migrations safely at startup; job queue on Redis
- Needs: ioredis and Redis; pg and PostgreSQL (Postgres backend)
- Change: Install the package rather than copying the scripts. The migrator can be copied: replace the migration list and schema name.
- Watch out: The Lua files use an include step at build time and will not run as they are. Built-in exponential backoff has no maximum delay. The migrator cannot run CREATE INDEX CONCURRENTLY because it uses a transaction. The SQL of the Postgres backend was not read.

### Kong/kong

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/realtime-and-platform/vendored/kong/) · [upstream](https://github.com/Kong/kong)

API gateway written in Lua on OpenResty. The parts read are its rate-limit counters, HMAC request signing check and consistent-hash load balancer.

- **Rate limits with batched Redis sync**: [`kong/plugins/rate-limiting/policies/init.lua:223`](../../data-and-backend/realtime-and-platform/vendored/kong/kong/plugins/rate-limiting/policies/init.lua#L223) `rate_limited_sync`. Counts locally and pushes differences to Redis on a timer, trading a little accuracy for far fewer Redis calls. A Lua script does the direct-to-Redis counting atomically.
- **Consistent hashing with health checks**: [`kong/runloop/balancer/consistent_hashing.lua:135`](../../data-and-backend/realtime-and-platform/vendored/kong/kong/runloop/balancer/consistent_hashing.lua#L135) `getPeer`. Sorts hosts so every node builds the same ring, places points by weight, and walks past unhealthy addresses.
- **HMAC request check**: [`kong/plugins/hmac-auth/access.lua:169`](../../data-and-backend/realtime-and-platform/vendored/kong/kong/plugins/hmac-auth/access.lua#L169) `validate_signature`. Can require certain headers to be signed, limits algorithms, checks clock skew and verifies a digest of the body.
- Use it to: API gateway rate limiting; rate limit across servers with Redis; consistent hashing load balancer; verify HMAC signed requests
- Needs: OpenResty; lua-resty-redis; xxhash (hashing); Kong plugin development kit
- Change: Inside Kong, just enable the plugins. Elsewhere, port the logic and replace kong.* and ngx.* calls. Use a constant-time comparison for signatures.
- Watch out: Counters use fixed windows, so up to twice the limit can pass around a window boundary. If the Redis sync fails, local counts for that batch are dropped. The HMAC check compares signatures with plain ==.

### partykit/partykit

**Adapt** · `MIT` · [local copy](../../data-and-backend/realtime-and-platform/vendored/partykit/) · [upstream](https://github.com/partykit/partykit)

Toolkit for real-time rooms on Cloudflare Durable Objects. The parts read store Yjs documents in Durable Object storage, split large messages, and keep connection details through hibernation.

- **Yjs storage on Durable Objects**: [`packages/y-partykit/src/storage.ts:415`](../../data-and-backend/realtime-and-platform/vendored/partykit/packages/y-partykit/src/storage.ts#L415) `YPartyKitStorage`. Appends small updates, splits big values into 128 KB pieces, and merges everything into one update when the log grows.
- **Chunked binary messages**: [`packages/y-partykit/src/chunking.ts:87`](../../data-and-backend/realtime-and-platform/vendored/partykit/packages/y-partykit/src/chunking.ts#L87) `handleChunked`. Splits messages above 1 MB with start and end markers, then checks id, count and size before joining them.
- **Hibernation-safe connections**: [`packages/partykit/facade/connection.ts:67`](../../data-and-backend/realtime-and-platform/vendored/partykit/packages/partykit/facade/connection.ts#L67) `createLazyConnection`. Keeps id, URL and user state in the socket attachment, so they are still there after the object sleeps and wakes.
- Use it to: save Yjs documents on Cloudflare; collaborative editing backend; send large WebSocket messages in chunks; keep WebSocket state through hibernation
- Needs: yjs; lib0; Cloudflare Durable Objects
- Change: Take the storage and chunking files together with your own Durable Object class. Set a limit on total chunked message size.
- Watch out: Chunk keys are padded to three digits, so a value above 1000 chunks would sort wrongly. The delete after merging is not awaited. Chunking has no total size limit and assumes no other binary message arrives in between.

### supabase/realtime

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/realtime-and-platform/vendored/realtime/) · [upstream](https://github.com/supabase/realtime)

Elixir server that sends database changes, broadcasts and presence to WebSocket clients. It asks Postgres row-level security who may join a topic and reads changes through logical replication.

- **Lock-free token bucket**: [`lib/realtime/token_bucket.ex:72`](../../data-and-backend/realtime-and-platform/vendored/realtime/lib/realtime/token_bucket.ex#L72) `take`. About 100 lines with no dependencies. Keeps the whole bucket in one atomic integer, updates it with compare-and-exchange, uses monotonic time and can report the wait time.
- **Channel authorization through RLS**: [`lib/realtime/tenants/authorization.ex:80`](../../data-and-backend/realtime-and-platform/vendored/realtime/lib/realtime/tenants/authorization.ex#L80) `get_read_authorizations`. Lets existing SQL policies decide by probing as the user inside a transaction that is always rolled back. Keeps denied separate from not checked.
- **Logical replication client**: [`lib/realtime/tenants/replication_connection.ex:230`](../../data-and-backend/realtime-and-platform/vendored/realtime/lib/realtime/tenants/replication_connection.ex#L230) `handle_result`. A step-by-step state machine that checks the slot, validates or recreates the publication, creates a temporary slot and names the error when Postgres runs out of WAL senders.
- **Rolling event counter**: [`lib/realtime/rate_counter/rate_counter.ex:1`](../../data-and-backend/realtime-and-platform/vendored/realtime/lib/realtime/rate_counter/rate_counter.ex#L1) `Realtime.RateCounter`. One process per key keeps 60 buckets for a moving average and stops itself when idle.
- Use it to: rate limiter in Elixir; check channel access with Postgres row security; stream Postgres changes; broadcast to WebSocket clients
- Needs: Elixir and OTP; Postgrex; Ecto; Phoenix; Cachex (rate counter)
- Change: Copy the token bucket as is. For authorization, create your own topic table and policies and replace the tenant structs. For replication, set your own table and publication names.
- Watch out: The replication connection has auto-reconnect off, so a supervisor must restart it. A temporary slot is lost on disconnect, so changes made meanwhile are missed. Replication SQL is built by string interpolation; keep those names fixed.

### soketi/soketi

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/soketi/soketi)

TypeScript WebSocket server that speaks the Pusher protocol. Nodes share work through a pub/sub adapter and it can send webhooks about channel events.

- **Request and reply across nodes**: [`src/adapters/horizontal-adapter.ts:286`](https://github.com/soketi/soketi/blob/5d188786beaf683aca2115a6247dcdc15c29ac77/src/adapters/horizontal-adapter.ts#L286) (upstream) `sendRequest`. Counts the listening nodes first, gathers their answers by request id, and returns partial results on timeout instead of failing the caller.
- **Private channel signature check**: [`src/channels/private-channel-manager.ts:15`](https://github.com/soketi/soketi/blob/5d188786beaf683aca2115a6247dcdc15c29ac77/src/channels/private-channel-manager.ts#L15) (upstream) `signatureIsValid`. Shows exactly which string the Pusher protocol signs for private channels.
- Use it to: scale WebSockets across servers; ask every node a question over pub/sub; Pusher-compatible WebSocket server
- Needs: uWebSockets.js; Redis or NATS for more than one node
- Change: Do not copy: AGPL. Run it unmodified as a separate service and connect with a Pusher client library, or rewrite the request and reply pattern yourself.
- Watch out: The channel signature is compared with plain ===, not in constant time. In webhook-sender.ts the per-webhook filtered event list is computed but the unfiltered payload is what gets sent, and failed webhooks are not retried.

### Unleash/unleash

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/Unleash/unleash)

Feature flag server in TypeScript with a Postgres store. The parts read are a table that lets only one server run each scheduled job, and the cache that sends clients just the changes they missed.

- **One server runs each scheduled job**: [`src/lib/features/scheduler/job-store.ts:77`](https://github.com/Unleash/unleash/blob/5b3c5bd8831933cb144ec67714296e51221b5461/src/lib/features/scheduler/job-store.ts#L77) (upstream) `acquireBucketAt`. Inserts a row per job name and time slot and ignores conflicts, so one server wins. A lease and attempt count let another server take over after a crash, up to a limit.
- **Change feed with full fallback**: [`src/lib/features/client-feature-toggles/delta/delta-cache.ts:8`](https://github.com/Unleash/unleash/blob/5b3c5bd8831933cb144ec67714296e51221b5461/src/lib/features/client-feature-toggles/delta/delta-cache.ts#L8) (upstream) `DeltaCache`. Keeps a short list of recent changes plus an up-to-date full copy, and tells callers when their version is too old so they need the full copy.
- Use it to: feature flags for your app; run a scheduled job once across servers; send only changed flags to clients
- Needs: Node.js; PostgreSQL; knex
- Change: Do not copy: AGPL. Run the server as a separate service and use its client SDK in your app, or write the insert-on-conflict job lock yourself.
- Watch out: acquireBucket never retries a slot whose server crashed; only acquireBucketAt does. Lease times come from the app server clock, so clocks must agree. Flag evaluation itself lives in the client SDK, which was not read.

---
[← Realtime & Platform Infrastructure](./README.md) · [All best parts](../../BEST-PARTS.md)
