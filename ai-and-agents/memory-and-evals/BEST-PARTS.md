# Best Parts: Agent Memory, Evaluation & Tracing

What to reuse from each project, found by reading its code. 9 projects: 7 adapt, 1 reference only, 1 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Give a chat agent long-term memory | **mem0ai/mem0** [`mem0/memory/main.py:881`](../../ai-and-agents/memory-and-evals/vendored/mem0/mem0/memory/main.py#L881) | The full add path is in one method, with dedupe and guards against invented ids. | Use topoteretes/cognee when the source is documents and links between facts matter more than chat facts. |
| Merge keyword and vector search results | **hindsightai/hindsight** [`hindsight-api-slim/hindsight_api/engine/search/fusion.py:49`](../../ai-and-agents/memory-and-evals/vendored/hindsight/hindsight-api-slim/hindsight_api/engine/search/fusion.py#L49) | Small rank fusion functions that need no score calibration. | Use mem0ai/mem0 scoring.py when vector similarity must gate the results and you want one 0 to 1 score. |
| Re-index only what changed in a document | **topoteretes/cognee** [`cognee/modules/chunking/incremental_chunking.py:223`](../../ai-and-agents/memory-and-evals/vendored/cognee/cognee/modules/chunking/incremental_chunking.py#L223) | Standard library only, with an exact check that no text was lost. | If your chunks overlap this will not work; re-chunk the whole document. |
| Count tokens and cost across LLM providers | **langfuse/langfuse** [`packages/shared/src/server/otel/OtelIngestionProcessor.ts:618`](../../ai-and-agents/memory-and-evals/vendored/langfuse/packages/shared/src/server/otel/OtelIngestionProcessor.ts#L618) | Covers the double-counting traps in cached and reasoning tokens for many SDKs. | None of the other projects read here covers this as widely. |
| Score LLM output with a judge model | **confident-ai/deepeval** [`deepeval/metrics/g_eval/utils.py:369`](../../ai-and-agents/memory-and-evals/vendored/deepeval/deepeval/metrics/g_eval/utils.py#L369) | Token probabilities give a finer score than one integer. | Use vibrantlabsai/ragas when the question is whether a RAG answer is supported by its sources. |
| Run user-written Python safely | **comet-ml/opik** [`apps/opik-python-backend/src/opik_backend/executor_docker.py:131`](../../ai-and-agents/memory-and-evals/vendored/opik/apps/opik-python-backend/src/opik_backend/executor_docker.py#L131) | One-use containers with no network, dropped capabilities and hard limits. | None of the other projects read here isolates code this way. |
| Fetch a user-supplied URL without SSRF | **vibrantlabsai/ragas** [`src/ragas/_safe_fetch.py:197`](../../ai-and-agents/memory-and-evals/vendored/ragas/src/ragas/_safe_fetch.py#L197) | One Python file with two dependencies that checks redirects and the connected address. | Use langfuse/langfuse connection.ts for Node services. |

## Every project

### comet-ml/opik

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/memory-and-evals/vendored/opik/) · [upstream](https://github.com/comet-ml/opik)

An LLM tracing and evaluation platform. Its Python backend runs user-written scoring code in short-lived Docker containers, and its SDK stores unsent messages locally and replays them later.

- **Pool of one-use sandbox containers**: [`apps/opik-python-backend/src/opik_backend/executor_docker.py:131`](../../ai-and-agents/memory-and-evals/vendored/opik/apps/opik-python-backend/src/opik_backend/executor_docker.py#L131) `DockerExecutor`. Keeps containers warm, turns the network off by default, caps memory and CPU, returns 503 when the pool is empty and 504 on timeout, and never reuses a container.
- **Container hardening options**: [`apps/opik-python-backend/src/opik_backend/executor_docker.py:38`](../../ai-and-agents/memory-and-evals/vendored/opik/apps/opik-python-backend/src/opik_backend/executor_docker.py#L38) `sandbox_hardening_options`. Drops all capabilities, makes the root filesystem read-only, uses a noexec temp folder and limits process count.
- **Readable errors for user code**: [`apps/opik-sandbox-executor-python/scoring_runner.py:131`](../../ai-and-agents/memory-and-evals/vendored/opik/apps/opik-sandbox-executor-python/scoring_runner.py#L131) `user_facing_stacktrace`. Puts the root cause first and hides the runner's own frames, so users see their mistake.
- **Replay of unsent SDK messages**: [`sdks/python/src/opik/message_processing/replay/replay_manager.py:20`](../../ai-and-agents/memory-and-evals/vendored/opik/sdks/python/src/opik/message_processing/replay/replay_manager.py#L20) `ReplayManager`. Keeps each message in a local database until delivery and resends when the connection returns.
- Use it to: run untrusted Python in Docker; sandbox for custom eval metrics; offline replay for an SDK; LLM evaluation backend
- Copy with it: `apps/opik-python-backend/src/opik_backend/executor.py`; `sdks/python/src/opik/message_processing/replay/db_manager.py`
- Needs: Docker daemon; docker; schedule; opentelemetry; uuid6
- Change: Point the image name at your own runner image and replace the response types. Pass code through stdin or a file instead of command arguments.
- Watch out: Code and data go in as command arguments, so size limits apply and they show in the process list. The image tag defaults to latest. The backend needs access to the Docker socket. Pool filling counts running containers, not free ones. Replay database errors are logged and swallowed.

### confident-ai/deepeval

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/memory-and-evals/vendored/deepeval/) · [upstream](https://github.com/confident-ai/deepeval)

A Python test library for LLM output. Metrics ask a judge model for a score or check a trace with plain rules; a voice package simulates callers, including interruptions.

- **Judge score weighted by token probability**: [`deepeval/metrics/g_eval/utils.py:369`](../../ai-and-agents/memory-and-evals/vendored/deepeval/deepeval/metrics/g_eval/utils.py#L369) `calculate_weighted_summed_score`. Finds the score in the token list, copes with 10 split into two tokens, skips unclear and very unlikely tokens, and falls back to the plain score.
- **Agent loop detector without an LLM**: [`deepeval/metrics/agent_loop_detection/agent_loop_detection.py:72`](../../ai-and-agents/memory-and-evals/vendored/deepeval/deepeval/metrics/agent_loop_detection/agent_loop_detection.py#L72) `AgentLoopDetectionMetric`. Checks three things: the same tool with the same arguments, a step that repeats its ancestor, and outputs that barely change.
- **Retry with one shared deadline**: [`deepeval/models/retry_policy.py:630`](../../ai-and-agents/memory-and-evals/vendored/deepeval/deepeval/models/retry_policy.py#L630) `create_retry_decorator`. Shrinks each attempt to fit the time left in the outer deadline, and does not retry errors such as exhausted quota.
- **Turn-taking for voice agents**: [`deepeval/voice/floor_control.py:117`](../../ai-and-agents/memory-and-evals/vendored/deepeval/deepeval/voice/floor_control.py#L117) `FloorController`. Handles interruption, grace time, yielding and awkward silence. Time is passed in, so it can be tested without waiting.
- Use it to: LLM as judge score; detect agent loops; retry LLM calls with a deadline; voice agent barge-in; LLM unit tests
- Copy with it: `deepeval/models/retry_policy.py`
- Needs: tenacity; an LLM judge for G-Eval; none for loop detection or floor control
- Change: floor_control.py and the G-Eval score function lift out almost alone. Loop detection reads deepeval trace objects; map your own spans to that shape.
- Watch out: In loop detection one failing check alone still scores 0.6 to 0.8, above the default 0.5 threshold, so raise the threshold. A missing trace scores 0. Timed-out sync calls leave their thread running. b.py, c.py and vapi_capture.py are developer scratch scripts.

### hindsightai/hindsight

**Adapt** · `MIT` · [local copy](../../ai-and-agents/memory-and-evals/vendored/hindsight/) · [upstream](https://github.com/hindsightai/hindsight)

A memory server that recalls facts through several searches (semantic, keyword, graph, time), merges the ranked lists, and runs background work from a Postgres task table with worker claims.

- **Rank fusion for several search lists**: [`hindsight-api-slim/hindsight_api/engine/search/fusion.py:49`](../../ai-and-agents/memory-and-evals/vendored/hindsight/hindsight-api-slim/hindsight_api/engine/search/fusion.py#L49) `reciprocal_rank_fusion`. Merges the scores each search arm left out onto one copy of the item and keeps per-arm ranks for debugging.
- **Fusion that keeps every arm's top hit**: [`hindsight-api-slim/hindsight_api/engine/search/fusion.py:132`](../../ai-and-agents/memory-and-evals/vendored/hindsight/hindsight-api-slim/hindsight_api/engine/search/fusion.py#L132) `interleave_fusion`. Built for duplicate checks, where plain rank fusion can drop the one near-duplicate that only one arm found.
- **Boosts applied in rank space**: [`hindsight-api-slim/hindsight_api/engine/search/recall_boost.py:127`](../../ai-and-agents/memory-and-evals/vendored/hindsight/hindsight-api-slim/hindsight_api/engine/search/recall_boost.py#L127) `boosted_rrf_score`. Adjusts the rank inside 1/(k+rank) rather than multiplying the score. Its comments record recall@20 falling from 0.97 to 0.40 when score weights swamped k=60.
- **Task claims with reserved and shared slots**: [`hindsight-api-slim/hindsight_api/engine/db/ops_postgresql.py:1931`](../../ai-and-agents/memory-and-evals/vendored/hindsight/hindsight-api-slim/hindsight_api/engine/db/ops_postgresql.py#L1931) `_claim_shared_tasks`. Rotates between banks while staying first-in first-out inside each, and rechecks conditions under FOR UPDATE SKIP LOCKED.
- Use it to: merge keyword and vector search results; rank fusion with boosts; Postgres job queue with fair tenants; memory recall ranking
- Copy with it: `hindsight-api-slim/hindsight_api/engine/search/types.py`; `hindsight-api-slim/hindsight_api/worker/poller.py`
- Needs: PostgreSQL for the queue; none beyond the types module for fusion
- Change: Copy fusion.py with the types it uses and rename the four hard-coded search arms. For the queue, rewrite the SQL for your own task table; bank and tenant columns are built in.
- Watch out: The poller is about 2,560 lines tied to the async_operations table. On restart a worker recovers only claims under its own id, so ids must be stable. Table names are interpolated into SQL. Claim errors per schema are only logged.

### langfuse/langfuse

**Adapt** · `MIT` · [local copy](../../ai-and-agents/memory-and-evals/vendored/langfuse/) · [upstream](https://github.com/langfuse/langfuse)

Receives LLM traces, turns the token counts of many SDKs into one shape, prices them by tier, and writes them to ClickHouse in batches. It also guards requests to user-supplied model URLs.

- **Token usage from many SDKs in one shape**: [`packages/shared/src/server/otel/OtelIngestionProcessor.ts:618`](../../ai-and-agents/memory-and-evals/vendored/langfuse/packages/shared/src/server/otel/OtelIngestionProcessor.ts#L618) `extractUsageDetails`. Subtracts cached, cache-write and reasoning tokens so nothing is counted twice, and handles Anthropic, Bedrock and Genkit differences plus 5-minute and 1-hour cache writes.
- **Cost with pricing tiers**: [`packages/shared/src/server/pricing-tiers/calculateModelUsageCosts.ts:143`](../../ai-and-agents/memory-and-evals/vendored/langfuse/packages/shared/src/server/pricing-tiers/calculateModelUsageCosts.ts#L143) `calculateModelUsageCosts`. Picks a tier from usage, lets a cost sent by the caller switch off its own estimate, and falls back to the general cache price when a cache-duration price is missing.
- **Check the IP at connection time**: [`packages/shared/src/server/outbound-url/connection.ts:112`](../../ai-and-agents/memory-and-evals/vendored/langfuse/packages/shared/src/server/outbound-url/connection.ts#L112) `createSecureOutboundLookup`. Validates the address actually being connected to, which stops a host from changing its DNS answer after the URL check. Respects NO_PROXY.
- **Buffered ClickHouse writer**: [`worker/src/services/ClickhouseWriter/index.ts:45`](../../ai-and-agents/memory-and-evals/vendored/langfuse/worker/src/services/ClickhouseWriter/index.ts#L45) `ClickhouseWriter`. Flushes by size or time, splits batches that exceed the string limit, cuts oversized records, and waits for active flushes at shutdown.
- Use it to: normalise LLM token usage; calculate LLM cost; block SSRF in outbound requests; batch writes to ClickHouse; LLM tracing backend
- Copy with it: `packages/shared/src/server/pricing-tiers/matcher.ts`; `packages/shared/src/server/llm/secureLlmFetch.ts`
- Needs: undici; ClickHouse for the writer; a decimal library for prices
- Change: Pull extractUsageDetails out of its 4,558-line class. Replace the environment settings and logger. Do not take files under any ee folder; those are not MIT.
- Watch out: The writer keeps rows in memory and drops them after its maximum attempts; a comment marks the dead-letter step as still to do. The last flush at shutdown runs once, so rows re-queued by it are lost. Behind an HTTPS proxy the connect-time IP check does not see the target.

### mem0ai/mem0

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/memory-and-evals/vendored/mem0/) · [upstream](https://github.com/mem0ai/mem0)

Turns recent messages into short facts with one LLM call, embeds and stores the new ones, and links the people and things they mention. Search takes vector hits and raises their score with keyword and entity matches.

- **Add pipeline that extracts, dedupes and stores memories**: [`mem0/memory/main.py:881`](../../ai-and-agents/memory-and-evals/vendored/mem0/mem0/memory/main.py#L881) `_add_to_vector_store`. Shows the LLM short integer ids instead of UUIDs so it cannot invent ids, embeds in a batch with per-item fallback, drops md5 duplicates, and reports only records the store confirmed. Raises on LLM failure instead of returning an empty result.
- **Fuses vector, BM25 and entity scores**: [`mem0/utils/scoring.py:60`](../../ai-and-agents/memory-and-evals/vendored/mem0/mem0/utils/scoring.py#L60) `score_and_rank`. Gates on the semantic threshold before any boost, divides by the signals that are really active, and can return a score breakdown.
- **Entity boost for search hits**: [`mem0/memory/main.py:1747`](../../ai-and-agents/memory-and-evals/vendored/mem0/mem0/memory/main.py#L1747) `_compute_entity_boosts`. Caps the query at 8 entities, needs 0.5 similarity, and damps entities linked to many memories so a common name does not lift everything.
- **Single-use refresh tokens**: [`server/auth.py:72`](../../ai-and-agents/memory-and-evals/vendored/mem0/server/auth.py#L72) `consume_refresh_jti`. Marks the token used in one conditional UPDATE, so two parallel refreshes cannot both succeed.
- Use it to: long-term memory for a chat agent; extract facts from a conversation; hybrid memory search scoring; refresh token rotation for an API server
- Copy with it: `mem0/utils/entity_extraction.py`; `mem0/configs/prompts.py`; `mem0/memory/storage.py`; `mem0/memory/utils.py`
- Needs: an LLM; an embedding model; a vector store; spaCy for entities; SQLite for history
- Change: Replace the factory-built LLM, embedder and vector store with your own clients, and remove the telemetry calls. scoring.py lifts out alone.
- Watch out: Keyword-only matches never become candidates; BM25 only boosts vector hits. Memories are only added on this path, so contradictions pile up. Hash dedupe sees only the retrieved memories and the current batch. LLM output that fails to parse is treated as no memories. server/auth.py access tokens last 30 minutes and cannot be revoked.
- README says otherwise: README lists temporal reasoning in the new algorithm; the open-source search path read scores only semantic, BM25 and entity signals. The README itself says its benchmark scores come from the managed platform.

### topoteretes/cognee

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/memory-and-evals/vendored/cognee/) · [upstream](https://github.com/topoteretes/cognee)

Builds a knowledge graph and vector index from documents. Search finds nodes and edges by vector, loads the graph around them, and ranks whole node-edge-node triplets. A separate planner works out which stored chunks an edit touched.

- **Plan which chunks to rebuild after an edit**: [`cognee/modules/chunking/incremental_chunking.py:223`](../../ai-and-agents/memory-and-evals/vendored/cognee/cognee/modules/chunking/incremental_chunking.py#L223) `compute_incremental_plan`. Standard library only. Anchors the diff on paragraphs, ignores very common ones to avoid slow diffs, narrows to the changed text, then widens to chunk edges so untouched chunks keep their ids and embeddings.
- **Check that no text was lost**: [`cognee/modules/chunking/incremental_chunking.py:309`](../../ai-and-agents/memory-and-evals/vendored/cognee/cognee/modules/chunking/incremental_chunking.py#L309) `validate_no_loss`. Rebuilds the document from the plan and compares it exactly, so a bad plan fails before data is replaced.
- **Triplet search over a graph**: [`cognee/modules/retrieval/utils/brute_force_triplet_search.py:238`](../../ai-and-agents/memory-and-evals/vendored/cognee/cognee/modules/retrieval/utils/brute_force_triplet_search.py#L238) `brute_force_triplet_search`. Searches several vector collections, then loads only the subgraph around the hits, and gives parts with no vector hit a penalty distance.
- **Triplet ranking with user feedback**: [`cognee/modules/graph/cognee_graph/CogneeGraph.py:448`](../../ai-and-agents/memory-and-evals/vendored/cognee/cognee/modules/graph/cognee_graph/CogneeGraph.py#L448) `_calculate_query_top_triplet_importances`. Blends feedback only into real cosine distances, so penalty values stay last.
- Use it to: re-index only changed parts of a document; incremental chunking for embeddings; knowledge graph retrieval; graph search from vector hits
- Copy with it: `cognee/modules/graph/cognee_graph/CogneeGraphElements.py`; `cognee/modules/retrieval/utils/node_edge_vector_search.py`
- Needs: none for incremental chunking; a graph store and a vector store for triplet search
- Change: Take incremental_chunking.py alone and map its chunk type to yours. Triplet search needs its graph engine, vector engine, settings and telemetry replaced.
- Watch out: The planner needs stored chunks to tile the old text exactly; overlapping chunks raise an error. Batch search loads the full graph. Its overlap scan compares every change with every chunk.

### vibrantlabsai/ragas

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/memory-and-evals/vendored/ragas/) · [upstream](https://github.com/vibrantlabsai/ragas)

Scores RAG answers with LLM prompts, for example by splitting an answer into statements and checking each against the sources. It also has a guarded URL fetcher and a job runner that keeps results in order.

- **URL fetch guarded against SSRF**: [`src/ragas/_safe_fetch.py:197`](../../ai-and-agents/memory-and-evals/vendored/ragas/src/ragas/_safe_fetch.py#L197) `fetch_url_bytes`. Checks every redirect and the address actually connected to, unwraps IPv4 hidden inside IPv6 forms, handles odd IPv4 spellings, and caps the download size.
- **Faithfulness metric**: [`src/ragas/metrics/_faithfulness.py:134`](../../ai-and-agents/memory-and-evals/vendored/ragas/src/ragas/metrics/_faithfulness.py#L134) `Faithfulness`. Breaks the answer into statements and judges each one, so the score shows how much is supported. Returns NaN when there is nothing to judge.
- **Ordered async job runner**: [`src/ragas/executor.py:19`](../../ai-and-agents/memory-and-evals/vendored/ragas/src/ragas/executor.py#L19) `Executor`. Limits how many jobs run at once, returns results in submit order, supports cancelling, and turns a failed job into NaN instead of stopping the batch.
- Use it to: safely download a user-supplied URL; RAG faithfulness score; run many async LLM jobs; evaluate a RAG pipeline
- Copy with it: `src/ragas/run_config.py`; `src/ragas/async_utils.py`
- Needs: requests and urllib3 for the fetcher; an LLM and langchain-core for metrics; nest_asyncio
- Change: Copy _safe_fetch.py as is; it needs only requests and urllib3. The metrics need the prompt and LLM modules, so for one metric rewrite the prompts against your own client.
- Watch out: Through a proxy with a host that does not resolve locally, the fetcher trusts the proxy. Its timeout is per read, not total. Failed jobs become NaN and are only logged. Faithfulness divides by the verdicts returned, not the statements sent. One variant loads a model with trust_remote_code on.

### Arize-ai/phoenix

**Reference only** · `Elastic-2.0` · link only · [upstream](https://github.com/Arize-ai/phoenix)

An LLM tracing and evaluation server. Its evals package finds a safe request rate by reacting to rate-limit errors, and its server runs experiments that replicas claim through the database.

- **Rate limiter that finds the limit itself**: [`packages/phoenix-evals/src/phoenix/evals/rate_limiters.py:37`](https://github.com/Arize-ai/phoenix/blob/281badc1ebfa189cfb717fa55d64e00dc230a350/packages/phoenix-evals/src/phoenix/evals/rate_limiters.py#L37) (upstream) `AdaptiveTokenBucket`. Needs no configured limit: cuts the rate on a 429 and grows it back over time. Ignores errors from requests sent before the cut, so one burst lowers the rate once.
- **Experiment ownership between replicas**: [`src/phoenix/server/daemons/experiment_runner.py:3264`](https://github.com/Arize-ai/phoenix/blob/281badc1ebfa189cfb717fa55d64e00dc230a350/src/phoenix/server/daemons/experiment_runner.py#L3264) (upstream) `_claim_experiment`. One conditional update takes work that is unclaimed, already owned, or stale. Heartbeats with jitter keep the claim, and a replica stops its work when it finds the claim gone.
- Use it to: rate limiting for LLM calls; run evaluation experiments in the background; LLM observability
- Needs: arize-phoenix-evals package; a SQL database for the runner
- Change: Elastic License 2.0: do not copy. Use the published package within its terms, or write your own from the idea.
- Watch out: Async retries hold a lock for the whole retry loop, so they run one at a time. An async wait gives up after 10 seconds and sends anyway. Default retries is 0. Timing uses the wall clock.

### letta-ai/letta

**Skip** · `Apache-2.0` · [local copy](../../ai-and-agents/memory-and-evals/vendored/letta/) · [upstream](https://github.com/letta-ai/letta)

The pinned repository holds a README, licences, policies and an issue workflow. There is no source code in it.

- Use it to: stateful agent server; agent with persistent memory
- Change: Nothing to lift. The README points to letta-ai/letta-code for current source and to the archive branch for the retired API server.
- Watch out: Skipped because the code has moved out of this repository. Neither letta-code nor the archive branch was read.

---
[← Agent Memory, Evaluation & Tracing](./README.md) · [All best parts](../../BEST-PARTS.md)
