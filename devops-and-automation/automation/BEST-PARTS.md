# Best Parts: Workflow Automation & Orchestration

What to reuse from each project, found by reading its code. 27 projects: 9 reuse as is, 7 adapt, 11 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Job queue in Python on Redis | **rq/rq** [`rq/scripts.py:213`](../../devops-and-automation/automation/vendored/rq/rq/scripts.py#L213) | Smallest code to understand and embed, with atomic scripts and a recovery path for jobs lost between pop and start. | celery/celery when you need several brokers, chains and chords; Bogdanp/dramatiq only as a dependency because of its licence. |
| Job queue in Go | **hibiken/asynq** [`internal/rdb/rdb.go:337`](../../devops-and-automation/automation/vendored/asynq/internal/rdb/rdb.go#L337) | Permissive licence and all state changes are in one file of Redis scripts, with leases and recovery of dead workers. | riverqueue/river when jobs must commit with your Postgres transaction; use it as a dependency only. |
| Job queue in Node.js without Redis | **timgit/pg-boss** [`src/plans.ts:2747`](../../devops-and-automation/automation/vendored/pg-boss/src/plans.ts#L2747) | The whole queue is SQL in one file, including SKIP LOCKED fetch, so it needs only Postgres. | triggerdotdev/trigger.dev's SimpleQueue if you already run Redis and want one small file. |
| Durable workflows that survive a crash | **dbos-inc/dbos-transact-py** [`dbos/_core.py:2932`](../../devops-and-automation/automation/vendored/dbos-transact-py/dbos/_core.py#L2932) | A library plus Postgres; no separate server to run. | temporalio/samples-python for patterns if you can run a Temporal server; hatchet-dev/hatchet for a task server on Postgres. |
| Scheduled jobs inside one Go process | **go-co-op/gocron** [`job.go:1315`](../../devops-and-automation/automation/vendored/gocron/job.go#L1315) | Covers cron, interval, daily and monthly times with overlap limits and hooks for locks across servers. | celery/celery's schedules.py for Python; kestra-io/kestra's Schedule trigger for missed runs and backfill ideas. |
| Control a browser from code | **puppeteer/puppeteer** [`packages/puppeteer-core/src/api/locators/locators.ts:134`](../../devops-and-automation/automation/vendored/puppeteer/packages/puppeteer-core/src/api/locators/locators.ts#L134) | Waits for a stable, enabled element before acting and cleans up browser processes. | OpenAdaptAI/OpenAdapt's resolver for desktop apps or screens where no DOM is available. |
| Visual automation builder | **node-red/node-red** [`packages/node_modules/@node-red/runtime/lib/flows/Flow.js:598`](../../devops-and-automation/automation/vendored/node-red/packages/node_modules/@node-red/runtime/lib/flows/Flow.js#L598) | Permissive, can be embedded in an Express app, with error routing and partial deploys. | activepieces/activepieces for Zapier-style app connectors with isolated code steps; n8n only to study. |
| Compute the next tasks of a DAG | **kestra-io/kestra** [`core/src/main/java/io/kestra/core/runners/FlowableUtils.java:285`](../../devops-and-automation/automation/vendored/kestra/core/src/main/java/io/kestra/core/runners/FlowableUtils.java#L285) | Next tasks are computed from saved state in mostly static functions, so the logic can be ported and tested alone. | Netflix/conductor's DeciderService if you also need retries and timeouts in the same decision; it is no longer maintained. |

## Every project

### celery/celery

**Reuse as is** · `BSD-3-Clause` · [local copy](../../devops-and-automation/automation/vendored/celery/) · [upstream](https://github.com/celery/celery)

Python task queue over RabbitMQ, Redis and other brokers. The local files hold the worker request logic, the beat scheduler and cron maths; app, canvas and result backends are only upstream.

- **What to do when a task fails or its worker dies**: [`celery/worker/request.py:723`](../../devops-and-automation/automation/vendored/celery/celery/worker/request.py#L723) `on_failure`. Separates revoked, rejected, timed-out and killed tasks; if the child stored SUCCESS and then died it acknowledges instead of rerunning, and it can count a lost worker as a retry with a limit.
- **Cron maths**: [`celery/schedules.py:354`](../../devops-and-automation/automation/vendored/celery/celery/schedules.py#L354) `crontab`. Works in the schedule's own time zone, skips dates that do not exist, stops after 2,000 rollovers on impossible specs, and can skip runs that are too late (beat_cron_starting_deadline).
- **Callback after a group (chord) on Redis**: [`celery/backends/redis.py:969`](../../devops-and-automation/automation/vendored/celery/celery/backends/redis.py#L969) `on_chord_part_return`. Counts finished parts in a Lua script and gives one worker a short-lived claim token to publish the callback, extending it just before publishing so duplicate deliveries or crashes do not fire it twice.
- **Retry delay helper**: [`celery/utils/time.py:543`](../../devops-and-automation/automation/vendored/celery/celery/utils/time.py#L543) `get_exponential_backoff_interval`. Capped exponential delay with full jitter in a few lines; add_autoretry_behaviour in celery/app/autoretry.py uses it with allow and deny exception lists.
- Use it to: Python distributed task queue; work out the next cron run in Python; run a callback after a group of tasks finishes; handle worker killed mid-task; exponential backoff with jitter in Python
- Needs: RabbitMQ or Redis; kombu; billiard; vine
- Change: pip install celery rather than copying. Set acks_late and reject_on_worker_lost on purpose; the failure path depends on both. Only the backoff helper and, with some work, the crontab class lift out.
- Watch out: The local copy cannot run: celery/app, canvas and backends are missing. on_chord_part_return notes that with no join timeout the claim can expire and the callback may be sent twice.

### dbos-inc/dbos-transact-py

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/automation/vendored/dbos-transact-py/) · [upstream](https://github.com/dbos-inc/dbos-transact-py)

Python library that saves each workflow step's result in Postgres (or SQLite). On rerun, finished steps return the saved result, so a crashed workflow continues where it stopped.

- **Step replay**: [`dbos/_core.py:2932`](../../devops-and-automation/automation/vendored/dbos-transact-py/dbos/_core.py#L2932) `invoke_step`. Looks up the saved result by workflow id and step number, returns it or re-raises the saved error, otherwise runs with retries and saves. A cancelled step is deliberately not saved so it can rerun.
- **Atomic dequeue with limits**: [`dbos/_sys_db.py:6219`](../../devops-and-automation/automation/vendored/dbos-transact-py/dbos/_sys_db.py#L6219) `start_queued_workflows`. Applies worker, global and per-partition concurrency plus rolling rate limits in one transaction, serialising claims with an advisory lock (SERIALIZABLE on CockroachDB) only when a shared budget exists, and only picks work for its own app version.
- **Queue polling loop**: [`dbos/_queue.py:676`](../../devops-and-automation/automation/vendored/dbos-transact-py/dbos/_queue.py#L676) `queue_worker_thread`. Jittered polling that backs off on conflicts and speeds up again, visits partitions in random order, and after a lost database reply looks up what its claim token already owns.
- **Crash recovery**: [`dbos/_recovery.py:17`](../../devops-and-automation/automation/vendored/dbos-transact-py/dbos/_recovery.py#L17) `_recover_workflows`. Puts pending workflows back on a queue instead of running them directly, so duplicate recovery requests still give one runner.
- Use it to: durable workflows in Python with only Postgres; resume a workflow after a crash; rate limit and concurrency limit a queue in Postgres; debounce a workflow
- Copy with it: `dbos/_context.py`; `dbos/_migration.py`; `dbos/_schemas`; `dbos/_serialization.py`
- Needs: PostgreSQL or SQLite; SQLAlchemy
- Change: pip install dbos. The pieces share one schema and context object, so copying single files is not practical; use _sys_db.py as the model for a step-result table.
- Watch out: Local copy lacks _core.py and _sys_db.py, the two most important files. Steps run at least once: a crash after the side effect but before the save repeats it. Changing step order in a running workflow raises an unexpected-step error.

### go-co-op/gocron

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/automation/vendored/gocron/) · [upstream](https://github.com/go-co-op/gocron)

In-process Go scheduler for cron, interval, daily, weekly, monthly and one-time jobs, with interfaces for a leader check or a per-job lock across servers.

- **Daylight-saving safe next run**: [`job.go:1315`](../../devops-and-automation/automation/vendored/gocron/job.go#L1315) `daylightSavingsTimeGapAdjust`. Handles wall-clock times that do not exist in spring (skip or run after the change, including gaps at midnight); cronJob.next in the same file also drops the repeated hour in autumn and respects a TZ prefix.
- **Run gate for several servers**: [`executor.go:436`](../../devops-and-automation/automation/vendored/gocron/executor.go#L436) `runJob`. Asks the elector or takes the lock before running, reschedules when refused, and releases the lock with a context that is not cancelled along with the job.
- **Safe catch-up after a delay**: [`scheduler.go:442`](../../devops-and-automation/automation/vendored/gocron/scheduler.go#L442) `advanceNextPastDuplicates`. Moves past times already scheduled and stops if the schedule fails to move forward, which would otherwise spin the scheduler loop.
- **Lock and leader interfaces**: [`distributed.go:36`](../../devops-and-automation/automation/vendored/gocron/distributed.go#L36) `Locker`. Two tiny interfaces to implement with your own Redis or Postgres; the comments spell out clock-skew limits.
- Use it to: schedule jobs inside a Go program; cron that survives daylight saving changes; run a scheduled job on only one server; prevent overlapping runs
- Copy with it: `util.go`; `errors.go`; `logger.go`; `monitor.go`; `scheduler_monitor.go`
- Needs: github.com/robfig/cron/v3; github.com/google/uuid; github.com/jonboulle/clockwork
- Change: Import github.com/go-co-op/gocron/v2. Supply your own Locker or Elector; no implementation is in this repo's files. Name each job, because the lock key defaults to the Go function name.
- Watch out: Nothing is saved: schedules and missed runs are lost on restart. The lock is held only while the job runs, so a server with a slow clock can run the same tick again after a short job.

### hibiken/asynq

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/automation/vendored/asynq/) · [upstream](https://github.com/hibiken/asynq)

Go task queue on Redis. Each queue operation is a Lua script over pending, active and lease keys; background goroutines extend leases, move due tasks and recover expired ones.

- **Queue operations as Lua scripts**: [`internal/rdb/rdb.go:337`](../../devops-and-automation/automation/vendored/asynq/internal/rdb/rdb.go#L337) `dequeueCmd`. One script checks for a paused queue, moves the id to the active list, sets state and records a lease expiry together. Keys share a {queue} hash tag so scripts work on Redis Cluster. enqueueUniqueCmd in the same file tells a duplicate lock apart from a duplicate id.
- **Worker loop with lease and deadline**: [`processor.go:170`](../../devops-and-automation/automation/vendored/asynq/processor.go#L170) `exec`. Limits concurrency with a semaphore and, while the handler runs, also watches for shutdown, lost lease and deadline; shutdown requeues, the others go through failure handling. Polling is jittered.
- **Expired lease recovery**: [`recoverer.go:89`](../../devops-and-automation/automation/vendored/asynq/recoverer.go#L89) `recoverLeaseExpiredTasks`. Waits 30 extra seconds for clock skew, then counts the crash as a failed try: retries with the normal delay function or archives when retries are used up.
- **Database-driven cron sync**: [`periodic_task_manager.go:19`](../../devops-and-automation/automation/vendored/asynq/periodic_task_manager.go#L19) `PeriodicTaskManager`. Hashes each config (cron, type, payload, sorted options) and only adds or removes what changed, so schedules can be edited without a restart.
- Use it to: Redis task queue in Go; unique tasks with a lock TTL; recover tasks after a worker crash; sync cron jobs from a database; limit concurrency across servers
- Copy with it: `internal/base`; `internal/errors`; `internal/timeutil`; `internal/context`
- Needs: Redis; github.com/redis/go-redis/v9; robfig/cron
- Change: Import github.com/hibiken/asynq. If copying only the Redis scripts, take internal/rdb with internal/base, internal/errors and internal/timeutil. The x/rate semaphore is a small extra for cluster-wide concurrency.
- Watch out: It polls instead of using blocking pops; a code comment admits this adds significant Redis load. If a deadline passes, the handler goroutine keeps running unless it watches its context. Running two schedulers enqueues periodic tasks twice unless tasks are unique (inferred from the design, not tested).

### node-red/node-red

**Reuse as is** · `Apache-2.0` · [local copy](../../devops-and-automation/automation/vendored/node-red/) · [upstream](https://github.com/node-red/node-red)

Browser-edited automation runtime. A flow is JSON; the runtime creates node objects, passes cloned messages between them, and routes errors, status and completion events to listening nodes.

- **Flow runtime with error routing**: [`packages/node_modules/@node-red/runtime/lib/flows/Flow.js:598`](../../devops-and-automation/automation/vendored/node-red/packages/node_modules/@node-red/runtime/lib/flows/Flow.js#L598) `handleError`. Picks catch nodes by nesting distance and scope, gives 'uncaught' ones only what nobody else handled, and breaks error loops after 10 rounds from the same node.
- **Property path parser**: [`packages/node_modules/@node-red/util/lib/util.js:225`](../../devops-and-automation/automation/vendored/node-red/packages/node_modules/@node-red/util/lib/util.js#L225) `normalisePropertyExpression`. Parses msg.a["b"][msg.key] style paths including nested references, with exact positions in errors. setObjectProperty in the same file refuses __proto__, constructor and prototype keys.
- **Deploy diff**: [`packages/node_modules/@node-red/runtime/lib/flows/util.js:473`](../../devops-and-automation/automation/vendored/node-red/packages/node_modules/@node-red/runtime/lib/flows/util.js#L473) `diffConfigs`. Compares old and new flow JSON to list added, changed, removed and rewired nodes, so a deploy can restart only what it must.
- **User code node**: [`packages/node_modules/@node-red/nodes/core/function/10-function.js:93`](../../devops-and-automation/automation/vendored/node-red/packages/node_modules/@node-red/nodes/core/function/10-function.js#L93) `FunctionNode`. Wraps user JavaScript in an async function, parses the code to see whether it signals completion itself, and tracks timers so they can be cleared.
- Use it to: flow-based automation engine in Node.js; set a nested property by path safely; redeploy only the changed parts of a workflow; route errors to catch handlers in a flow
- Copy with it: `packages/node_modules/@node-red/util/lib/hooks.js`; `packages/node_modules/@node-red/runtime/lib/flows/Subflow.js`
- Needs: Node.js; jsonata; acorn
- Change: Embed Node-RED as a library in an Express app rather than copying the runtime. util.js can be lifted for path handling (it also pulls in JSONata and other packages).
- Watch out: The function node uses Node's vm module, which is not a security sandbox; treat flow authors as trusted. Default message passing is in memory, so messages in flight are lost on restart. Local copy lacks runtime/lib/nodes and storage, so it cannot start.

### puppeteer/puppeteer

**Reuse as is** · `Apache-2.0` · [local copy](../../devops-and-automation/automation/vendored/puppeteer/) · [upstream](https://github.com/puppeteer/puppeteer)

Node library driving Chrome and Firefox over DevTools or WebDriver BiDi. The browsers package downloads and starts browsers; puppeteer-core holds the page, locator and network code.

- **Ready-to-act element locator**: [`packages/puppeteer-core/src/api/locators/locators.ts:134`](../../devops-and-automation/automation/vendored/puppeteer/packages/puppeteer-core/src/api/locators/locators.ts#L134) `Locator`. Before acting it waits until the element is visible, in view, enabled (including inside a disabled fieldset) and not moving between two animation frames, retries the whole chain, and keeps the last failure as the timeout's cause.
- **Browser process manager**: [`packages/browsers/src/launch.ts:225`](../../devops-and-automation/automation/vendored/puppeteer/packages/browsers/src/launch.ts#L225) `Process`. Kills the whole tree (taskkill /T on Windows, process group elsewhere) with fallbacks, runs the exit hook once, shares signal listeners between many browsers and keeps the last 1,000 log lines for launch errors.
- **Navigation wait logic**: [`packages/puppeteer-core/src/cdp/LifecycleWatcher.ts:66`](../../devops-and-automation/automation/vendored/puppeteer/packages/puppeteer-core/src/cdp/LifecycleWatcher.ts#L66) `LifecycleWatcher`. Tracks same-page navigation, new documents, frame swaps and back-forward cache restores, and requires child frames that started loading to finish too.
- Use it to: control Chrome from Node.js; click an element only when it is ready; start and reliably kill a browser process; wait for a page to finish loading
- Needs: Node.js; Chrome or Firefox
- Change: npm install puppeteer. packages/browsers can be used alone (@puppeteer/browsers) to download and launch browsers. The locators need RxJS and the handle classes, so do not lift them out alone.
- Watch out: The local copy has only configs, examples and tools; no src code from either main package. SIGINT handling calls process.exit(130) by default, which ends your whole Node program; set handleSIGINT to false in servers.

### robotframework/robotframework

**Reuse as is** · `Apache-2.0` · [local copy](../../devops-and-automation/automation/vendored/robotframework/) · [upstream](https://github.com/robotframework/robotframework)

Python engine that runs plain-text test or RPA files. Steps are looked up as keywords in the suite, resource files and libraries, then run through body runners for loops, if, try and groups.

- **Keyword lookup and tie-breaking**: [`src/robot/running/namespace.py:260`](../../devops-and-automation/automation/vendored/robotframework/src/robot/running/namespace.py#L260) `KeywordStore`. Resolves names in a fixed order (suite file, explicit Library.Keyword, resources, libraries), handles Given/When/Then in several languages, prefers exact over embedded-argument matches and suggests close names when nothing fits.
- **While loop with safe limits**: [`src/robot/running/bodyrunner.py:800`](../../devops-and-automation/automation/vendored/robotframework/src/robot/running/bodyrunner.py#L800) `WhileLimit`. Default iteration cap, limits as count or time, choice to pass or fail when hit, and it collects failures that are allowed to continue. The same file holds for, if and try runners.
- **Function timeout for Windows and Unix**: [`src/robot/running/timeouts/runner.py:22`](../../devops-and-automation/automation/vendored/robotframework/src/robot/running/timeouts/runner.py#L22) `Runner`. Picks a platform version; the Windows one also waits for a timeout that fires just as the function returns, and can be paused during output writing so files are not cut off.
- Use it to: readable keyword-driven automation in Python; match plain-text step names to functions; loop limits for a small automation language; stop a Python function after a timeout on Windows
- Copy with it: `src/robot/errors.py`; `src/robot/running/context.py`
- Needs: Python
- Change: pip install robotframework and write a Python library with your keywords. Desktop or browser control comes from separate libraries, not this repo.
- Watch out: The Windows timeout raises an exception inside the thread, so it cannot stop a blocking C call. Lookup and runners depend on a global execution context, so they do not lift out alone. The local copy lacks arguments, timeouts, parsing, variables, utils and libraries, so it cannot run.

### rq/rq

**Reuse as is** · `BSD-2-Clause` · [local copy](../../devops-and-automation/automation/vendored/rq/) · [upstream](https://github.com/rq/rq)

Python job queue on Redis. Workers pull job ids from lists, track running executions in sorted-set registries, and use Lua scripts for unique jobs, locks and per-key concurrency.

- **Per-key concurrency limit**: [`rq/rate_limit.py:37`](../../devops-and-automation/automation/vendored/rq/rq/rate_limit.py#L37) `ACQUIRE_AND_ENQUEUE_SCRIPT`. Holds waiting jobs in a sorted set and promotes the oldest as slots free up, in one Lua script; drops stale entries, and a separate release path refuses to free a slot while the job still has a live execution.
- **Owner-checked Redis lock**: [`rq/scripts.py:213`](../../devops-and-automation/automation/vendored/rq/rq/scripts.py#L213) `acquire_or_refresh_lock`. Tells acquired, refreshed and taken apart in one atomic step; release_lock deletes only if the token still matches, avoiding deletion of another owner's lock.
- **Lost-in-transit job cleanup**: [`rq/intermediate_queue.py:15`](../../devops-and-automation/automation/vendored/rq/rq/intermediate_queue.py#L15) `IntermediateQueue`. Catches jobs popped by a worker that died before marking them started: notes when each was first seen and fails it only after a minute.
- **Job timeouts**: [`rq/timeouts.py:28`](../../devops-and-automation/automation/vendored/rq/rq/timeouts.py#L28) `BaseDeathPenalty`. Context manager with a SIGALRM version and a thread-timer version for platforms without it; ignores an alarm that fires just as the job ends.
- Use it to: simple Python job queue on Redis; Redis lock with owner token; limit how many jobs of one kind run at once; kill a Python job after a timeout; recover jobs lost between dequeue and start
- Copy with it: `rq/job.py`; `rq/queue.py`; `rq/registry.py`; `rq/worker`
- Needs: Redis; redis-py
- Change: pip install rq for the whole queue. rq/timeouts.py lifts out alone; the lock functions need only a redis client.
- Watch out: TimerDeathPenalty rewrites the exception class's __init__ with the timeout text, so parallel timers share the last message. The scheduler reads due jobs and removes them in separate steps (a TODO in the code says so). The rate limit is a concurrency cap, not requests per second. The SIGALRM version only works in the main thread.

### timgit/pg-boss

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/automation/vendored/pg-boss/) · [upstream](https://github.com/timgit/pg-boss)

Node.js job queue stored in Postgres. All SQL is built by functions in plans.ts; the timekeeper evaluates cron and rrule schedules against database time and files each run under a unique slot.

- **Job claim query builder**: [`src/plans.ts:2747`](../../devops-and-automation/automation/vendored/pg-boss/src/plans.ts#L2747) `fetchNextJob`. SKIP LOCKED claim that also handles a paused queue, delayed start, blocked jobs, per-group limits, singleton keys and strict order per key, with a separate form for CockroachDB. Retry count goes up only when the job had started before.
- **Fail, retry or dead-letter SQL**: [`src/plans.ts:4036`](../../devops-and-automation/automation/vendored/pg-boss/src/plans.ts#L4036) `failJobsBody`. Deletes and re-inserts the job in one statement, choosing retry or failed from the retry count and carrying over backoff, group, dependency and source fields.
- **Cron pass**: [`src/timekeeper.ts:475`](../../devops-and-automation/automation/vendored/pg-boss/src/timekeeper.ts#L475) `cron`. Judges all schedules against one database timestamp, detects a gap since the last pass so missed runs can follow a policy, and skips a broken schedule with one warning instead of stopping the rest.
- **Throttle slot for no duplicates**: [`src/timekeeper.ts:144`](../../devops-and-automation/automation/vendored/pg-boss/src/timekeeper.ts#L144) `throttleSlot`. Rounds an occurrence to a fixed UTC slot used as a unique key, so several instances firing the same minute create one job.
- Use it to: Postgres job queue for Node.js; limit concurrency per tenant or group; FIFO queue per key in Postgres; cron jobs in Postgres without duplicates; claim jobs with SKIP LOCKED
- Copy with it: `src/manager.ts`; `src/attorney.ts`; `src/contractor.ts`
- Needs: PostgreSQL; pg; cron-parser
- Change: Install pg-boss from npm. Copying just the SQL is hard: the functions are tied to its schema, job_now() function and named indexes. Use fetchNextJob as a model for your own table.
- Watch out: plans.ts is about 7,000 lines and is very interlinked. Queue and state names are placed directly into SQL text, so do not call these builders with unchecked names. Local copy lacks plans.ts and manager.ts, so it cannot be imported as is.

### activepieces/activepieces

**Adapt** · `MIT` · [local copy](../../devops-and-automation/automation/vendored/activepieces/) · [upstream](https://github.com/activepieces/activepieces)

Automation app with a flow engine that walks linked actions, each handled by a small executor, and passes an updated run state forward.

- **Flow walker**: [`packages/server/engine/src/lib/handler/flow-executor.ts:34`](../../devops-and-automation/automation/vendored/activepieces/packages/server/engine/src/lib/handler/flow-executor.ts#L34) `flowExecutor`. Short loop over linked actions with one executor per type, success and failure branches, progress updates after each step and a limit on run data size.
- **Input resolver with censored copy**: [`packages/server/engine/src/lib/variables/props-resolver.ts:34`](../../devops-and-automation/automation/vendored/activepieces/packages/server/engine/src/lib/variables/props-resolver.ts#L34) `createPropsResolver`. Resolves each input twice, once with real values and once with connections censored, so the log copy is made at the same moment. A lone token keeps its original type.
- **User code isolate**: [`packages/server/engine/src/lib/core/code/v8-isolate-code-sandbox.ts:21`](../../devops-and-automation/automation/vendored/activepieces/packages/server/engine/src/lib/core/code/v8-isolate-code-sandbox.ts#L21) `v8IsolateCodeSandbox`. Runs code in a separate V8 isolate with a 128 MB limit and copied inputs, without require, and always disposes it.
- Use it to: Zapier-style automation builder in TypeScript; run user code steps in an isolate; fill step inputs from earlier outputs; hide secrets in run logs
- Copy with it: `packages/server/engine/src/lib/handler/base-executor.ts`; `packages/server/engine/src/lib/handler/context`
- Needs: Node.js; isolated-vm; Redis and PostgreSQL (server)
- Change: Lift the executor pattern and resolver; both expect the shared packages for types. For the isolate, add isolated-vm and pass your own timeout.
- Watch out: No timeout is passed when the isolate runs, so an endless loop must be stopped from outside. In UNSANDBOXED and SANDBOX_PROCESS modes code does not use the isolate. packages/ee and the server's ee folder are under a separate commercial licence. The local copy lacks the engine and most of the server.

### hatchet-dev/hatchet

**Adapt** · `MIT` · [local copy](../../devops-and-automation/automation/vendored/hatchet/) · [upstream](https://github.com/hatchet-dev/hatchet)

Go server that queues tasks in Postgres and assigns them to connected workers. Each scheduler holds leases on queues and workers, plans in memory, and confirms assignments in the database.

- **Per-key concurrency in SQL**: [`pkg/repository/sqlcv1/concurrency.sql`](../../devops-and-automation/automation/vendored/hatchet/pkg/repository/sqlcv1/concurrency.sql). RunGroupRoundRobin fills up to N slots for every key with a lateral join, locks rows in a fixed order and, in the same statement, times out tasks that waited too long. Other queries cancel running, newest or queued runs.
- **Lease table**: [`pkg/repository/sqlcv1/lease.sql`](../../devops-and-automation/automation/vendored/hatchet/pkg/repository/sqlcv1/lease.sql). One upsert takes a lease only if it expired or you already hold it, which is a simple base for sharing work between servers without another service.
- **Worker choice**: [`pkg/scheduling/v1/scheduler.go:1485`](../../devops-and-automation/automation/vendored/hatchet/pkg/scheduling/v1/scheduler.go#L1485) `rankWorkerIds`. Applies hard and soft sticky workers and label weights, then spreads equal matches. selectSlotsFromPools takes all needed slot types from one worker or none.
- **Buffered rate limiter**: [`pkg/scheduling/v1/rate_limit.go:28`](../../devops-and-automation/automation/vendored/hatchet/pkg/scheduling/v1/rate_limit.go#L28) `rateLimiter`. Works from a database snapshot minus unconfirmed and unsaved use, with confirm or give-back per task, so each task does not need its own query.
- Use it to: durable task queue on Postgres; fair scheduling between tenants or keys; leases so several schedulers share the work; match tasks to workers by labels and free slots
- Needs: PostgreSQL; Go; pgx and sqlc
- Change: Run Hatchet as a service with its SDK, or lift the SQL into your own schema. The Go scheduler depends on its repository types and message queue.
- Watch out: The lease upsert defaults to 30 seconds, so a stalled server can delay its queues that long. ListActiveWorkers ignores workers with no heartbeat for 5 seconds. Scheduling state is spread over many large files. Local copy has SDK, docs and examples, not the engine.

### huginn/huginn

**Adapt** · `MIT` · [local copy](../../business-operations/marketing-and-social/vendored/huginn/) · [upstream](https://github.com/huginn/huginn)

Rails app where each Agent is a database record with JSON options and memory. A scheduler runs agents, new events are matched to receiving agents by links, and jobs run through Delayed Job.

- **Event propagation**: [`app/models/agent.rb:459`](../../business-operations/marketing-and-social/vendored/huginn/app/models/agent.rb#L459) `receive!`. Under an advisory lock and transaction it finds events newer than each agent's last seen id and newer than the link itself, skips disabled agents and other users' agents, moves the marker and queues the ids.
- **Template options with event context**: [`app/concerns/liquid_interpolatable.rb:53`](../../business-operations/marketing-and-social/vendored/huginn/app/concerns/liquid_interpolatable.rb#L53) `interpolate_with`. Fills Liquid templates through nested hashes and arrays, with the current event on top of a context stack that is always popped, and lets a template return a real object rather than text.
- **Forced outbound proxy**: [`lib/outbound_proxy.rb:9`](../../business-operations/marketing-and-social/vendored/huginn/lib/outbound_proxy.rb#L9) `OutboundProxy`. Routes every HTTP library in the app through one proxy, so user-made agents can be kept away from internal addresses; rejects bad proxy URLs at start.
- **Shared HTTP client options**: [`app/concerns/web_request_concern.rb:3`](../../business-operations/marketing-and-social/vendored/huginn/app/concerns/web_request_concern.rb#L3) `WebRequestConcern`. One place for encoding repair, basic auth, redirects, timeouts and http-only checks used by the web agents.
- Use it to: self-hosted IFTTT in Ruby; agents that watch websites and react; fill templates in user-defined options; pass events between automation steps
- Needs: Ruby on Rails; MySQL or PostgreSQL; delayed_job; liquid; faraday
- Change: Run the whole app and add your own Agent subclass, or lift the propagation query. The concerns expect an ActiveRecord model with options and memory columns.
- Watch out: receive! marks events as seen before the job runs, so after a permanently failed job they are not picked up again. disable_ssl_verification is available to users. Without OUTBOUND_PROXY agents may reach internal services. The local copy has no agent types (app/models/agents) and no concerns.

### kestra-io/kestra

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/automation/vendored/kestra/) · [upstream](https://github.com/kestra-io/kestra)

Java orchestrator where flows are YAML. An executor computes the next task runs from stored execution state, workers run them, and a scheduler evaluates triggers.

- **Next-task calculation**: [`core/src/main/java/io/kestra/core/runners/FlowableUtils.java:285`](../../devops-and-automation/automation/vendored/kestra/core/src/main/java/io/kestra/core/runners/FlowableUtils.java#L285) `resolveDagNexts`. Mostly static functions that take an execution and return the task runs to create, for sequential, parallel and DAG flows, with concurrency limits, error and finally branches and disabled tasks.
- **Template rendering with limits**: [`core/src/main/java/io/kestra/core/runners/VariableRenderer.java:204`](../../devops-and-automation/automation/vendored/kestra/core/src/main/java/io/kestra/core/runners/VariableRenderer.java#L204) `renderRecursively`. Renders until the text stops changing but with a maximum count, output size limit, an optional budget on total computed size, read-only variables and protected raw blocks.
- **Cron trigger**: [`core/src/main/java/io/kestra/plugin/core/trigger/Schedule.java:268`](../../devops-and-automation/automation/vendored/kestra/core/src/main/java/io/kestra/plugin/core/trigger/Schedule.java#L268) `nextEvaluationDate`. Finds the next or previous date in the trigger's time zone that also passes extra conditions, and has a setting for missed schedules.
- Use it to: YAML workflow orchestrator in Java; work out which DAG tasks can start next; cron trigger with time zone and missed runs; safe limits for user templates
- Needs: Java; Micronaut; Pebble; cron-utils
- Change: Run Kestra as a server, or port the ideas in FlowableUtils: it depends on Kestra's Execution, TaskRun and State classes.
- Watch out: A DAG dependency counts as done when it has ended in any state, not only success; the failure path is handled elsewhere. Default time zone is the server's. Local copy has the UI demo, charts and test files, not the engine.

### Netflix/conductor

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/automation/vendored/conductor/) · [upstream](https://github.com/Netflix/conductor)

Server that keeps workflow state in a store and re-evaluates it whenever a task changes. Workers poll task queues; joins, loops, switches and sub-workflows are system tasks.

- **Decision step**: [`core/src/main/java/com/netflix/conductor/core/execution/DeciderService.java:89`](../../devops-and-automation/automation/vendored/conductor/core/src/main/java/com/netflix/conductor/core/execution/DeciderService.java#L89) `decide`. Reads the stored workflow, checks timeouts, creates retries as new task records, finds the next tasks and returns an outcome, instead of dispatching work itself.
- **Queue repair**: [`core/src/main/java/com/netflix/conductor/core/reconciliation/WorkflowRepairService.java:94`](../../devops-and-automation/automation/vendored/conductor/core/src/main/java/com/netflix/conductor/core/reconciliation/WorkflowRepairService.java#L94) `verifyAndRepairWorkflow`. Compares stored state with the queue, re-queues scheduled tasks whose message is missing, and closes parent tasks whose sub-workflow already ended.
- **Loop task**: [`core/src/main/java/com/netflix/conductor/core/execution/tasks/DoWhile.java:123`](../../devops-and-automation/automation/vendored/conductor/core/src/main/java/com/netflix/conductor/core/execution/tasks/DoWhile.java#L123) `isIterationComplete`. Tracks each iteration's tasks under suffixed names and only looks at the latest retry of each before testing the loop condition.
- Use it to: JSON-defined workflow orchestrator in Java; decide the next tasks of a workflow; retry with fixed, linear or exponential delay; repair workflows whose queue message was lost
- Copy with it: `core/src/main/java/com/netflix/conductor/core/execution/WorkflowExecutor.java`; `core/src/main/java/com/netflix/conductor/core/utils/ParametersUtils.java`
- Needs: Java; Spring Boot; a supported database and queue
- Change: Run the server and write workers, or port the decide step. WorkflowExecutor wraps it with a per-workflow lock and removes duplicate tasks; keep both if you port it.
- Watch out: The README says Netflix stopped maintaining it in December 2023; check community forks. verifyAndRepairWorkflow overwrites its result for each task, so its return value reflects only the last task. Exponential delay has no cap below the integer limit and no jitter. Loop conditions are run as scripts from the workflow definition. Local copy has UI, docs and Docker files, not the engine.

### OpenAdaptAI/OpenAdapt

**Adapt** · `MIT` · [local copy](../../devops-and-automation/automation/vendored/OpenAdapt/) · [upstream](https://github.com/OpenAdaptAI/OpenAdapt)

Python monorepo that records GUI work, compiles it to a workflow and replays it. Most of the engine is in packages/flow and packages/capture, which the local copy does not hold.

- **Target finder with ordered fallbacks**: [`packages/flow/openadapt_flow/runtime/resolver.py:945`](../../devops-and-automation/automation/vendored/OpenAdapt/packages/flow/openadapt_flow/runtime/resolver.py#L945) `resolve`. Tries the accessibility or DOM locator first, then image match near the old spot, whole screen, text recognition, position from nearby labels, and an optional model. Ambiguous matches raise a refusal instead of dropping to a weaker guess.
- **Raw input to actions**: [`packages/capture/openadapt_capture/processing.py:180`](../../devops-and-automation/automation/vendored/OpenAdapt/packages/capture/openadapt_capture/processing.py#L180) `process_events`. Ordered passes that merge key presses into typing or shortcuts, combine moves and scrolls, and detect clicks, double clicks and drags, keeping the raw events as children.
- **Step repair record**: [`packages/flow/openadapt_flow/runtime/heal.py:152`](../../devops-and-automation/automation/vendored/OpenAdapt/packages/flow/openadapt_flow/runtime/heal.py#L152) `build_heal_event`. When a step was found by a fallback, builds a new anchor (region, click point, text) and keeps old and new side by side, separate from applying it.
- Use it to: record mouse and keyboard and replay a desktop task; find a button on screen after the layout changed; turn raw input events into clicks, typing and drags; self-heal a UI automation step
- Copy with it: `packages/capture/openadapt_capture/events.py`; `packages/capture/openadapt_capture/structural.py`
- Needs: Python; pydantic; an OCR and image-match backend
- Change: processing.py is the easiest lift: take it with events.py and structural.py. The resolver needs the flow package's data types and a vision object you supply; install the flow package rather than copying it.
- Watch out: Very large files (replayer.py is about 650 KB), so changes are hard to follow. Recording captures everything typed and shown on screen, so treat recordings as sensitive. The local copy holds docs, examples and small helpers only.

### triggerdotdev/trigger.dev

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/automation/vendored/trigger.dev/) · [upstream](https://github.com/triggerdotdev/trigger.dev)

Platform for long-running TypeScript tasks. A run engine keeps run state in Postgres, uses Redis for queues and locks, and retries, pauses and resumes runs.

- **Compact Redis job queue**: [`packages/redis-worker/src/queue.ts:43`](../../devops-and-automation/automation/vendored/trigger.dev/packages/redis-worker/src/queue.ts#L43) `SimpleQueue`. Sorted set plus hash, with short Lua scripts for delayed jobs, visibility timeout, dead letters and re-drive. A key per enqueue stops an old attempt from acknowledging or overwriting a newer copy of the same job.
- **All-or-nothing concurrency slots**: [`packages/redis-worker/src/fair-queue/concurrency.ts:39`](../../devops-and-automation/automation/vendored/trigger.dev/packages/redis-worker/src/fair-queue/concurrency.ts#L39) `reserve`. Takes a slot in every group (tenant, queue and so on) in one script or in none, and releasing throws if any Redis command failed so a slot is not silently lost.
- **Retry decision**: [`internal-packages/run-engine/src/engine/retrying.ts:52`](../../devops-and-automation/automation/vendored/trigger.dev/internal-packages/run-engine/src/engine/retrying.ts#L52) `retryOutcomeFromCompletion`. One function that turns an error into cancel, fail or retry, including moving out-of-memory runs to a larger machine and choosing queued or immediate retry.
- **Lock wrapper**: [`internal-packages/run-engine/src/engine/locking.ts:66`](../../devops-and-automation/automation/vendored/trigger.dev/internal-packages/run-engine/src/engine/locking.ts#L66) `RunLocker`. Sorts lock names to avoid deadlock, detects being inside the same lock, and backs off with jitter up to a total wait limit.
- Use it to: background jobs for TypeScript; small Redis job queue with dead letters; limit concurrency per tenant and per queue; retry an out-of-memory job on a bigger machine
- Copy with it: `packages/redis-worker/src/worker.ts`
- Needs: Node.js; Redis; ioredis; zod; PostgreSQL (run engine)
- Change: Copy packages/redis-worker/src/queue.ts for a small queue and swap its internal Redis and logger imports. The run engine is tied to the platform's Prisma schema.
- Watch out: SimpleQueue passes the client's clock when dequeuing, so clock drift between workers shifts visibility. A job that fails schema checks on dequeue is logged and skipped but stays in the queue, so it returns after each timeout. Local copy has docs, Docker files and examples only.

### automatisch/automatisch

**Reference only** · `AGPL-3.0 + Enterprise` · link only · [upstream](https://github.com/automatisch/automatisch)

Small JavaScript automation server. A flow is a trigger and an ordered list of steps; delays hand the rest of the run to a background job.

- **Step runner with delay and resume**: [`packages/backend/src/engine/steps/iterate.js:7`](https://github.com/automatisch/automatisch/blob/41f3c56a163103cae761bb44f03638cb84e859ee/packages/backend/src/engine/steps/iterate.js#L7) (upstream) `iterateSteps`. Runs steps in order, stops on filters, answers web requests, and on a delay queues a job that resumes at the next step with the same execution id.
- **Parameter filling**: [`packages/backend/src/helpers/compute-parameters.js:161`](https://github.com/automatisch/automatisch/blob/41f3c56a163103cae761bb44f03638cb84e859ee/packages/backend/src/helpers/compute-parameters.js#L161) (upstream) `computeParameters`. Finds step references in text and lists, looks them up in saved outputs, and writes objects as JSON so their shape is kept.
- Use it to: simple Zapier-style automation; fill step settings from earlier step output; pause a flow with a delay step
- Needs: Node.js; BullMQ and Redis; PostgreSQL
- Change: Study only (AGPL, with enterprise files marked .ee). Good for seeing the smallest working design.
- Watch out: In a normal run a failed step does not stop the flow: the loop goes on to the next step. Only strings and lists are filled; other value types are returned unchanged.

### Bogdanp/dramatiq

**Reference only** · `LGPL-3.0` · link only · [upstream](https://github.com/Bogdanp/dramatiq)

Python actor-style task queue. The Redis broker runs every operation (enqueue, fetch, ack, nack, requeue) through one Lua script; retries and time limits are middleware.

- **Atomic Redis queue protocol**: [`dramatiq/brokers/redis/dispatch.lua`](https://github.com/Bogdanp/dramatiq/blob/f9fa7da726262619e7d9d4569c5275d555ef5912/dramatiq/brokers/redis/dispatch.lua) (upstream). Keeps an ack set per worker and queue plus a heartbeat sorted set, so messages held by a dead worker return to the queue. Nack moves to a dead-letter set with expiry, and large id lists are chunked to stay under Lua's unpack limit.
- **Time limit for running threads**: [`dramatiq/middleware/time_limit.py:100`](https://github.com/Bogdanp/dramatiq/blob/f9fa7da726262619e7d9d4569c5275d555ef5912/dramatiq/middleware/time_limit.py#L100) (upstream) `_CtypesTimeoutManager`. A watcher thread tracks monotonic deadlines per worker thread and raises an exception inside the late thread; a separate gevent version is used when gevent is active.
- **Retry middleware**: [`dramatiq/middleware/retries.py:37`](https://github.com/Bogdanp/dramatiq/blob/f9fa7da726262619e7d9d4569c5275d555ef5912/dramatiq/middleware/retries.py#L37) (upstream) `Retries`. Message options override actor options; exceptions listed in throws are never retried, a retry_when predicate replaces the count, and an exhausted message can be sent to another actor.
- Use it to: Redis task queue with acks and dead letters; recover tasks from crashed workers; time limit for Python worker threads; retry Python tasks with backoff
- Needs: Redis or RabbitMQ
- Change: LGPL-3.0: install dramatiq and extend it with your own Middleware instead of copying files.
- Watch out: Maintenance in the Lua script uses the Redis KEYS command, which scans the whole keyspace. The time limit cannot interrupt blocking system calls (the docstring says so) and only works on CPython. Dead messages expire, so they are not a permanent record.

### camunda/camunda

**Reference only** · `No licence file` · link only · [upstream](https://github.com/camunda/camunda)

Java BPMN engine (Zeebe) that processes commands from a log, writes events, and applies them to state.

- **BPMN element lifecycle**: [`zeebe/engine/src/main/java/io/camunda/zeebe/engine/processing/bpmn/BpmnStreamProcessor.java:125`](https://github.com/camunda/camunda/blob/9d5e55e5967bcddeb2a6c8e92692bc5ec8b91f07/zeebe/engine/src/main/java/io/camunda/zeebe/engine/processing/bpmn/BpmnStreamProcessor.java#L125) (upstream) `processRecord`. Checks that the requested state change is allowed, then runs activate, complete or terminate through one processor per element type; failures become incidents a person can resolve.
- **Job failure handling**: [`zeebe/engine/src/main/java/io/camunda/zeebe/engine/processing/job/JobFailProcessor.java:124`](https://github.com/camunda/camunda/blob/9d5e55e5967bcddeb2a6c8e92692bc5ec8b91f07/zeebe/engine/src/main/java/io/camunda/zeebe/engine/processing/job/JobFailProcessor.java#L124) (upstream) `failJob`. Retries at once, retries after a delay taken from the record's own timestamp, or raises an incident when no retries are left; timers are side effects, separate from state events.
- Use it to: BPMN process engine; event-sourced workflow state; raise an incident when retries run out
- Needs: Java
- Change: Study only: there is no licence file at the root; a licenses folder holds both Apache 2.0 and the Camunda Licence 1.0, so check which covers a file before any use. Run it as a service through its client.
- Watch out: The worker sends the remaining retry count, so a worker bug can cause endless retries. The engine depends on its own log, state store and actor scheduler, so parts do not lift out.

### inngest/inngest

**Reference only** · `SSPL-1.0` · link only · [upstream](https://github.com/inngest/inngest)

Go server that runs event-triggered functions step by step, using Redis with Lua scripts for its queue.

- **Backlog to ready queue**: [`pkg/execution/state/redis_state/lua/queue/backlogRefill.lua`](https://github.com/inngest/inngest/blob/367eacf063c31c987b9c8b61e1230a45a14bc53c/pkg/execution/state/redis_state/lua/queue/backlogRefill.lua) (upstream). Items waiting on a limit sit in separate backlogs and are moved in one script to the ready queue, so workers do not keep checking blocked items. Missing items are cleaned up on the way.
- **Debounce start**: [`pkg/execution/debounce/debounce.go:434`](https://github.com/inngest/inngest/blob/367eacf063c31c987b9c8b61e1230a45a14bc53c/pkg/execution/debounce/debounce.go#L434) (upstream) `StartExecution`. Swaps in a new debounce id when the run starts, so an event that arrives at that moment joins the next run, and refuses a run that lost a race.
- Use it to: event-driven durable functions; debounce background jobs; keep a backlog per concurrency key
- Needs: Go; Redis
- Change: Study only (SSPL). For copyable durable functions see DBOS; for a Redis queue see trigger.dev or asynq.
- Watch out: The queue spreads one job over many Redis keys and pointer sets, which is hard to repair by hand. A failed debounce update waits 750 ms and tries again up to five times. Debounce code carries extra paths for moving between Redis shards.

### n8n-io/n8n

**Reference only** · `Sustainable Use License` · link only · [upstream](https://github.com/n8n-io/n8n)

Node-based automation tool. Each node receives lists of items, and the engine keeps run data so a workflow can be partly re-run.

- **Partial re-run planning**: [`packages/core/src/execution-engine/partial-execution-utils/find-start-nodes.ts:13`](https://github.com/n8n-io/n8n/blob/62e63f5cf7206c79f08f8b34a0fbfaa84bf0d660/packages/core/src/execution-engine/partial-execution-utils/find-start-nodes.ts#L13) (upstream) `isDirty`. Walks from trigger to target and stops at the earliest node on each branch with no saved, pinned or error-free data, with special handling for loops.
- **Expression checks at syntax-tree level**: [`packages/workflow/src/expression-sandboxing.ts:389`](https://github.com/n8n-io/n8n/blob/62e63f5cf7206c79f08f8b34a0fbfaa84bf0d660/packages/workflow/src/expression-sandboxing.ts#L389) (upstream) `PrototypeSanitizer`. Rejects unsafe static property names and wraps computed ones in a run-time check, plus rules for destructuring, with and reserved names.
- Use it to: visual workflow automation; re-run only the changed part of a workflow; check user expressions before running them
- Needs: Node.js
- Change: Study only: the licence limits commercial hosting and reuse. Use Activepieces or Node-RED for code you can copy.
- Watch out: isDirty has marked TODOs: changed node settings and newly disabled parents are not detected there. Syntax-tree filtering is easy to get wrong, so do not treat it as the only sandbox.

### restatedev/restate

**Reference only** · `BUSL-1.1` · link only · [upstream](https://github.com/restatedev/restate)

Rust server that records each step of a service call in a log and replays it after failure, with fair virtual queues.

- **Fair queue scheduler**: [`crates/vqueues/src/scheduler/drr.rs:49`](https://github.com/restatedev/restate/blob/4db7345de632d900040059e4c9355e903093bd42/crates/vqueues/src/scheduler/drr.rs#L49) (upstream) `DRRScheduler`. Gives credit to many queues in turn, moves blocked queues to a wait list for the resource they need, caps queues and items per decision, and yields to other work during long scans.
- **Invocation state machine**: [`crates/invoker-impl/src/invocation_state_machine.rs:953`](https://github.com/restatedev/restate/blob/4db7345de632d900040059e4c9355e903093bd42/crates/invoker-impl/src/invocation_state_machine.rs#L953) (upstream) `InvocationStateMachine`. Tracks which journal entries were acknowledged before allowing a retry, so a step is not repeated while its result is still being saved.
- Use it to: durable execution server; fair scheduling across many queues; retry a remote call from a journal
- Needs: Rust
- Change: Study only: Business Source Licence. Use the server with its SDKs, or DBOS if you want durable steps as a library.
- Watch out: The scheduler relies on the project's own storage and cache types. Comments mark parts still to be replaced.

### riverqueue/river

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/riverqueue/river)

Postgres job queue for Go. Jobs are rows claimed with SELECT ... FOR UPDATE SKIP LOCKED; one elected client runs maintenance such as rescuing stuck jobs.

- **Claim and unique-insert SQL**: [`riverdriver/riverpgxv5/internal/dbsqlc/river_job.sql`](https://github.com/riverqueue/river/blob/33eb4bc936bf3de9278aa3b3a607d192c7b800d1/riverdriver/riverpgxv5/internal/dbsqlc/river_job.sql) (upstream). Claims by priority, run time then id with SKIP LOCKED and keeps a capped list of which clients tried the job. Unique inserts use a partial ON CONFLICT limited to chosen job states and report whether the row was a duplicate.
- **Lease-based leader election**: [`internal/leadership/elector.go:248`](https://github.com/riverqueue/river/blob/33eb4bc936bf3de9278aa3b3a607d192c7b800d1/internal/leadership/elector.go#L248) (upstream) `newLeadershipTerm`. Trusts leadership only until the time the attempt started plus the TTL minus a safety margin, so a slow reply cannot make a node think it still leads; resign requests are tied to a term number so stale ones are ignored.
- **Stuck job rescuer**: [`internal/maintenance/job_rescuer.go:203`](https://github.com/riverqueue/river/blob/33eb4bc936bf3de9278aa3b3a607d192c7b800d1/internal/maintenance/job_rescuer.go#L203) (upstream) `runOnce`. Pages by id, shrinks its batch after a timeout, and for each job picks cancel (if a cancel was requested), discard, retry or leave alone when the job type has a longer timeout.
- **Finish a job inside your transaction**: [`job_complete_tx.go:33`](https://github.com/riverqueue/river/blob/33eb4bc936bf3de9278aa3b3a607d192c7b800d1/job_complete_tx.go#L33) (upstream) `JobCompleteTx`. Marks the job complete in the same transaction as your own writes and only if it is still running, so the two cannot disagree.
- Use it to: enqueue a job in the same Postgres transaction; Postgres job queue in Go; leader election with one Postgres row; rescue stuck jobs
- Needs: PostgreSQL (a SQLite driver also exists)
- Change: MPL-2.0: import github.com/riverqueue/river as a dependency. Changes to its own files must stay under MPL.
- Watch out: The leader table is UNLOGGED, so it is emptied after a database crash and re-elected. The default retry delay is attempt^4 seconds. A job running longer than the rescue limit can be started a second time, so workers must be idempotent.

### sidekiq/sidekiq

**Reference only** · `LGPL-3.0` · link only · [upstream](https://github.com/sidekiq/sidekiq)

Ruby job processor on Redis lists. Workers BRPOP a job; failures go to a 'retry' sorted set scored by run time, and a poller in every process moves due jobs back to their queue.

- **Retry, discard and dead-job decision**: [`lib/sidekiq/job_retry.rb:149`](https://github.com/sidekiq/sidekiq/blob/3953de26061df2a8299c810f8a8c159632848128/lib/sidekiq/job_retry.rb#L149) (upstream) `process_retry`. Waits count^4 + 15 seconds plus growing jitter, supports a time budget (retry_for) instead of a count, lets the job return :discard or :kill, tells a shutdown apart from a real failure, and caps the dead set by both age and size.
- **Coordinator-free scheduler polling**: [`lib/sidekiq/scheduled.rb:129`](https://github.com/sidekiq/sidekiq/blob/3953de26061df2a8299c810f8a8c159632848128/lib/sidekiq/scheduled.rb#L129) (upstream) `random_poll_interval`. Scales each process's sleep by the number of live processes so the cluster polls at a steady rate, with a tighter ±50% range below 10 processes to avoid long gaps, and pops one due job at a time with a Lua script that reloads on NOSCRIPT.
- Use it to: retry failed background jobs with backoff; dead letter set in Redis; poll delayed jobs from many processes without a leader; Ruby background jobs on Redis
- Needs: Redis
- Change: LGPL-3.0: use the gem as a dependency. In another language, reimplement the polling and retry ideas.
- Watch out: BasicFetch pops with BRPOP and its acknowledge does nothing, so a job in progress is lost if the process is killed hard; only a clean shutdown pushes jobs back. The scheduler also removes a due job before pushing it to its queue, leaving a small loss window that the code comments admit.

### temporalio/samples-python

**Reference only** · `MIT` · [local copy](../../devops-and-automation/automation/vendored/samples-python/) · [upstream](https://github.com/temporalio/samples-python)

Example workflows for the Temporal Python SDK. Business logic is placeholder; the value is the correct structure for messages, clean-up and long-running state.

- **Clean-up when a workflow fails or is cancelled**: [`message_passing/waiting_for_handlers_and_compensation/workflows.py:83`](https://github.com/temporalio/samples-python/blob/54c984d4dc8456d29ced8c65304a61e0e4e6b41d/message_passing/waiting_for_handlers_and_compensation/workflows.py#L83) (upstream) `my_update`. Races each update handler against a future that completes when the workflow exits, so callers always get an answer and clean-up runs. Catches BaseException because cancellation is not an Exception, and leaves workflow-task failures alone.
- **Long-lived entity workflow**: [`message_passing/safe_message_handlers/workflow.py:68`](https://github.com/temporalio/samples-python/blob/54c984d4dc8456d29ced8c65304a61e0e4e6b41d/message_passing/safe_message_handlers/workflow.py#L68) (upstream) `ClusterManagerWorkflow`. Guards state with a lock across awaits, makes repeated requests return the earlier result, and waits for handlers to finish before continue-as-new so none is cut off.
- **Sliding-window batch**: [`batch_sliding_window/sliding_window_workflow.py:42`](https://github.com/temporalio/samples-python/blob/54c984d4dc8456d29ced8c65304a61e0e4e6b41d/batch_sliding_window/sliding_window_workflow.py#L42) (upstream) `SlidingWindowWorkflow`. Keeps a fixed number of child workflows running and survives history limits by passing offset and in-flight ids to a fresh run; children are abandoned, not killed, when the parent restarts.
- Use it to: Temporal workflow patterns in Python; undo steps when a workflow fails; safe concurrent updates to a long-running workflow; process a large batch with a sliding window
- Needs: Temporal server; temporalio
- Change: Copy the structure and replace the activities. Needs a Temporal server and worker; start from hello/ (local) for the smallest runnable examples.
- Watch out: These are teaching samples: timeouts are short fixed values and the cluster activities are fakes. The compensation sample shows clean-up on exit, not a multi-step saga with a list of undo actions; no file path named saga exists in the repo.

### TracecatHQ/tracecat

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/TracecatHQ/tracecat)

Security automation platform. Workflows are written as a DAG and run inside Temporal by its own scheduler, with sandboxes for scripts.

- **DAG scheduler inside a durable workflow**: [`tracecat/dsl/scheduler.py:265`](https://github.com/TracecatHQ/tracecat/blob/ad63718843dde3ee5a6a5a07800ffd1ea7549947/tracecat/dsl/scheduler.py#L265) (upstream) `DSLScheduler`. Marks each edge visited or skipped, so joins on any or all parents and skip propagation follow from edge state. Loops and fan-out get their own streams with separate edges and context.
- **Lambda allow-list**: [`tracecat/sandbox/safe_lambda.py:10`](https://github.com/TracecatHQ/tracecat/blob/ad63718843dde3ee5a6a5a07800ffd1ea7549947/tracecat/sandbox/safe_lambda.py#L10) (upstream) `SafeLambdaValidator`. Checks user lambdas against allowed syntax nodes and blocked names and refuses double-underscore attributes.
- Use it to: security automation workflows; DAG with any or all joins and skips; run DAG steps as durable activities
- Needs: Temporal; Python
- Change: Study only (AGPL). The edge-marking idea is small enough to write fresh.
- Watch out: Blocked-name lists for Python are a weak barrier on their own; treat the lambda check as one layer. The scheduler needs Temporal's rules for repeatable code.

### windmill-labs/windmill

**Reference only** · `AGPL-3.0 / Apache-2.0` · link only · [upstream](https://github.com/windmill-labs/windmill)

Rust platform that runs scripts and flows as jobs stored in Postgres and pulled by tagged workers.

- **Job claim query**: [`backend/windmill-common/src/worker.rs:1051`](https://github.com/windmill-labs/windmill/blob/be4474ba0ac5627ffdffb0f00ed9a887121ded23/backend/windmill-common/src/worker.rs#L1051) (upstream) `make_pull_query`. Picks one due job by worker tag and priority with SKIP LOCKED, marks it running and joins all data the worker needs in one statement. Separate variants cover suspended jobs and busy workspaces.
- **Pull loop with a cap**: [`backend/windmill-queue/src/jobs.rs:5174`](https://github.com/windmill-labs/windmill/blob/be4474ba0ac5627ffdffb0f00ed9a887121ded23/backend/windmill-queue/src/jobs.rs#L5174) (upstream) `pull`. Limits each pull to ten tries so many jobs blocked on one concurrency key cannot flood the database, and puts a timeout on each query.
- Use it to: run scripts as jobs from a Postgres queue; Postgres queue with worker tags; suspend a job and resume it later
- Needs: Rust; PostgreSQL
- Change: Study only; the server is AGPL. For a copyable Postgres queue use pg-boss.
- Watch out: Worker tags are placed in most pull queries by string formatting, so they must be trusted settings. Concurrency limits for ordinary jobs are compiled in only with enterprise code. The two main files are very large.

---
[← Workflow Automation & Orchestration](./README.md) · [All best parts](../../BEST-PARTS.md)
