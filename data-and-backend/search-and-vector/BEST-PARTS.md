# Best Parts: Search Engines & Vector Databases

What to reuse from each project, found by reading its code. 8 projects: 1 reuse as is, 6 adapt, 1 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Add vector search to an app that already uses Postgres | **pgvector/pgvector** [`src/hnswscan.c:197`](../../data-and-backend/search-and-vector/vendored/pgvector/src/hnswscan.c#L197) | Runs inside normal SQL, so filters, joins and transactions work, and a scan can continue when a filter removes too many rows. | Choose qdrant/qdrant as a separate service when vectors should not share your main database. |
| Merge keyword and vector results | **weaviate/weaviate** [`usecases/traverser/hybrid/hybrid_fusion.go:93`](../../data-and-backend/search-and-vector/vendored/weaviate/usecases/traverser/hybrid/hybrid_fusion.go#L93) | Score-based and rank-based fusion sit side by side, with weights and an explanation for each hit. | Use apache/solr in Java for stable ties and strict weight checks, or qdrant/qdrant in Rust. Both have small standalone fusion classes. |
| Search vectors with a strict filter | **qdrant/qdrant** [`lib/segment/src/index/hnsw_index/hnsw/read_view/dispatch.rs:33`](../../data-and-backend/search-and-vector/vendored/qdrant/lib/segment/src/index/hnsw_index/hnsw/read_view/dispatch.rs#L33) | Clear rule for when to scan and when to use the graph, based on how many points pass the filter. | In Postgres, use the iterative scan of pgvector/pgvector instead of writing a planner. |
| Add keyword matching to a vector store in Python | **chroma-core/chroma** [`chromadb/utils/embedding_functions/chroma_bm25_embedding_function.py:54`](../../data-and-backend/search-and-vector/vendored/chroma/chromadb/utils/embedding_functions/chroma_bm25_embedding_function.py#L54) | Makes sparse BM25 term weights without a vocabulary file. Your index must still apply IDF. | Use opensearch-project/OpenSearch as a service when you need a full text search engine. |
| Decide how many results to show without a fixed score limit | **weaviate/weaviate** [`entities/autocut/autocut.go:14`](../../data-and-backend/search-and-vector/vendored/weaviate/entities/autocut/autocut.go#L14) | Finds where scores fall away, in one short file with no imports. | No other project read here has a small standalone version. |
| Retry calls to a search server without piling on | **milvus-io/milvus** [`pkg/util/retry/retry.go:38`](../../data-and-backend/search-and-vector/vendored/milvus/pkg/util/retry/retry.go#L38) | Go loop that respects deadlines and keeps the real error. Add jitter, since it has none. | In Java use the backoff policies in opensearch-project/OpenSearch, which include jitter. |

## Every project

### pgvector/pgvector

**Reuse as is** · `PostgreSQL` · [local copy](../../data-and-backend/search-and-vector/vendored/pgvector/) · [upstream](https://github.com/pgvector/pgvector)

C extension for Postgres that adds vector types and two index methods, HNSW and IVFFlat. Searches run inside normal SQL, so filters, joins and transactions still apply.

- **Iterative HNSW scan**: [`src/hnswscan.c:197`](../../data-and-backend/search-and-vector/vendored/pgvector/src/hnswscan.c#L197) `hnswgettuple`. When a filter removes too many rows it resumes from discarded candidates instead of stopping, up to a tuple and memory limit; strict mode drops out-of-order rows. A page lock keeps vacuum from replacing elements mid-scan.
- **HNSW layer search**: [`src/hnswutils.c:1062`](../../data-and-backend/search-and-vector/vendored/pgvector/src/hnswutils.c#L1062) `HnswSearchLayer`. One routine for in-memory builds and on-disk scans, using pairing heaps and a visited set, and avoiding allocation for candidates that will not be kept.
- **Elkan k-means**: [`src/ivfkmeans.c:224`](../../data-and-backend/search-and-vector/vendored/pgvector/src/ivfkmeans.c#L224) `ElkanKmeans`. Uses distance bounds to skip most comparisons, checks memory before allocating, can be interrupted, and keeps the previous centre when a normalised one has zero length.
- Use it to: vector search in Postgres; HNSW index in Postgres; filtered vector search returns too few rows; k-means clustering in C
- Needs: PostgreSQL server and its development headers
- Change: Install as an extension, do not lift files out. When a WHERE filter returns too few rows, check hnsw.iterative_scan: the code read defaults to strict_order, older releases need it set by hand, and IVFFlat needs ivfflat.iterative_scan. Tune hnsw.ef_search.
- Watch out: Iterative scan can be switched off, and then a selective filter returns fewer rows than LIMIT. K-means fills empty centres with random values (marked TODO) and stores a bound per sample per centre, so many lists need much memory.

### apache/solr

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/search-and-vector/vendored/solr/) · [upstream](https://github.com/apache/solr)

Java search server on Lucene. The parts read fuse several ranked lists with weighted reciprocal rank fusion, limit concurrency per request type with borrowable slots, and trip breakers on CPU, memory or load.

- **Weighted reciprocal rank fusion**: [`solr/core/src/java/org/apache/solr/handler/component/combine/ReciprocalRankFusion.java:38`](../../data-and-backend/search-and-vector/vendored/solr/solr/core/src/java/org/apache/solr/handler/component/combine/ReciprocalRankFusion.java#L38) `ReciprocalRankFusion`. Rejects weights for unknown queries and non-finite or non-positive weights, breaks score ties by document id so order is stable, and can explain each score as weight/(k+rank) terms.
- **Concurrency limiter with slot borrowing**: [`solr/core/src/java/org/apache/solr/servlet/RequestRateLimiter.java:35`](../../data-and-backend/search-and-vector/vendored/solr/solr/core/src/java/org/apache/solr/servlet/RequestRateLimiter.java#L35) `RequestRateLimiter`. Two semaphores plus a reservation count keep a guaranteed share for one request type while idle slots can be lent to others; the reservation is Closeable so slots return in try-with-resources.
- **Circuit breaker registry**: [`solr/core/src/java/org/apache/solr/util/circuitbreaker/CircuitBreakerRegistry.java:52`](../../data-and-backend/search-and-vector/vendored/solr/solr/core/src/java/org/apache/solr/util/circuitbreaker/CircuitBreakerRegistry.java#L52) `CircuitBreakerRegistry`. Builds breakers per request type from system properties, combines global and per-core ones, and has a warn-only setting for trying thresholds before enforcing them.
- Use it to: merge keyword and vector results with RRF in Java; weighted reciprocal rank fusion; limit concurrent requests by type; load shedding circuit breaker in Java
- Copy with it: `solr/core/src/java/org/apache/solr/core/RateLimiterConfig.java`
- Needs: Solr core classes; SLF4J
- Change: RRF: swap ShardDoc for your result type and read k and weights from arguments instead of SolrParams. Rate limiter: supply your own RateLimiterConfig with allowed, guaranteed and wait values.
- Watch out: RequestRateLimiter limits concurrent requests, not requests per second, despite its name. combine() writes the fused score onto the input ShardDoc objects. The registry keeps global state in static fields.

### chroma-core/chroma

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/search-and-vector/vendored/chroma/) · [upstream](https://github.com/chroma-core/chroma)

Vector store with a Python client and Rust server. The Python parts read turn text into hashed BM25 sparse vectors, apply hash-checked SQL migrations, and build read-then-write transactions on the client.

- **BM25 sparse encoder**: [`chromadb/utils/embedding_functions/chroma_bm25_embedding_function.py:54`](../../data-and-backend/search-and-vector/vendored/chroma/chromadb/utils/embedding_functions/chroma_bm25_embedding_function.py#L54) `ChromaBm25EmbeddingFunction`. Stems, removes stop words and hashes tokens to integer indices, so no vocabulary file is needed; applies term saturation and length scaling, returns sorted indices.
- **Checksummed SQL migrations**: [`chromadb/db/migrations.py:203`](../../data-and-backend/search-and-vector/vendored/chroma/chromadb/db/migrations.py#L203) `verify_migration_sequence`. Compares version and file hash of every applied migration with the source before running new ones, so an edited old migration is caught. Has validate-only and apply modes.
- **Client-side optimistic transaction**: [`chromadb/api/conditional_http.py:22`](../../data-and-backend/search-and-vector/vendored/chroma/chromadb/api/conditional_http.py#L22) `ConditionalHttpTransaction`. Pins one read token, records which ids were seen present or absent, rejects reads after buffered writes and duplicate ids, and sends everything as one commit.
- Use it to: BM25 sparse vectors in Python; SQL migrations with checksum; optimistic transaction over HTTP
- Copy with it: `chromadb/utils/embedding_functions/schemas/bm25_tokenizer.py`; `chromadb/base_types.py`
- Needs: a stemmer and Murmur3 hash used by bm25_tokenizer.py; SQL database for migrations
- Change: BM25: return plain (indices, values) instead of SparseVector and set avg_doc_length from your corpus. Migrations: replace the System/Settings base classes with a connection and a directory.
- Watch out: The encoder outputs only term weights; IDF must be applied by the index. Average document length is a fixed 256 unless set. Migrations default to MD5, and the docstring describes names with a dot while the regex needs a dash (00001-users.sqlite.sql). If the database holds more migrations than the source, no error is raised.

### milvus-io/milvus

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/search-and-vector/vendored/milvus/) · [upstream](https://github.com/milvus-io/milvus)

Go and C++ distributed vector database. The reusable parts read are Go helpers: a context-aware retry loop and a lock keyed by any comparable value.

- **Per-key read/write lock**: [`pkg/util/lock/key_lock.go:75`](../../data-and-backend/search-and-vector/vendored/milvus/pkg/util/lock/key_lock.go#L75) `KeyLock`. Reference counts drop unused keys so the map does not grow. TryLockMany takes all keys or none with rollback; LockManyOrdered sorts and de-duplicates first, avoiding deadlock and starvation.
- **Context-aware retry**: [`pkg/util/retry/retry.go:38`](../../data-and-backend/search-and-vector/vendored/milvus/pkg/util/retry/retry.go#L38) `Do`. Returns early when the deadline is nearer than the next sleep, does not sleep after the last attempt, separates unrecoverable errors, and returns the last real error instead of a bare context error.
- Use it to: retry with backoff and context in Go; per-key lock in Go; lock many keys without deadlock
- Copy with it: `pkg/util/retry/options.go`
- Needs: github.com/jolestar/go-commons-pool/v2 (key_lock); Milvus mlog, merr and funcutil packages (retry)
- Change: Replace mlog with your logger. In retry, drop the merr.InputError branch or map it to your own non-retryable error. In key_lock, the object pool can become a plain allocation.
- Watch out: The retry delay doubles with no jitter, so many clients retry together. Attempts set to 0 means retry forever. TryLockMany can never succeed if the caller passes a repeated key. The vector index itself is C++ and was not read.

### opensearch-project/OpenSearch

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/search-and-vector/vendored/OpenSearch/) · [upstream](https://github.com/opensearch-project/OpenSearch)

Java fork of Elasticsearch. The parts read are a cancellable async retry class, a set of backoff policies, CPU-based request rejection and small search pipeline processors that rewrite requests before they run.

- **Cancellable async retry**: [`server/src/main/java/org/opensearch/action/support/RetryableAction.java:59`](../../data-and-backend/search-and-vector/vendored/OpenSearch/server/src/main/java/org/opensearch/action/support/RetryableAction.java#L59) `RetryableAction`. One atomic flag guarantees the listener fires once even if cancel races a scheduled retry; stops on total elapsed time rather than attempts, and attaches earlier failures as suppressed exceptions.
- **Backoff policies**: [`server/src/main/java/org/opensearch/action/bulk/BackoffPolicy.java:60`](../../data-and-backend/search-and-vector/vendored/OpenSearch/server/src/main/java/org/opensearch/action/bulk/BackoffPolicy.java#L60) `BackoffPolicy`. Iterators for constant, exponential, full-jitter and equal-jitter delays; equal jitter guarantees a minimum wait and caps the shift at 30 to avoid integer overflow.
- **Routing derived from the query**: [`modules/search-pipeline-common/src/main/java/org/opensearch/search/pipeline/common/HierarchicalRoutingSearchProcessor.java:44`](../../data-and-backend/search-and-vector/vendored/OpenSearch/modules/search-pipeline-common/src/main/java/org/opensearch/search/pipeline/common/HierarchicalRoutingSearchProcessor.java#L44) `HierarchicalRoutingSearchProcessor`. Walks only MUST and FILTER clauses to find path values, since SHOULD and MUST_NOT cannot prove which shard holds the data, then hashes the path anchor into a routing key. Keeps routing the caller set.
- **CPU admission control**: [`server/src/main/java/org/opensearch/ratelimitting/admissioncontrol/controllers/CpuBasedAdmissionController.java:28`](../../data-and-backend/search-and-vector/vendored/OpenSearch/server/src/main/java/org/opensearch/ratelimitting/admissioncontrol/controllers/CpuBasedAdmissionController.java#L28) `CpuBasedAdmissionController`. Separate CPU limits for search, indexing, cluster admin and force merge, with a monitor mode that counts rejections without enforcing them.
- Use it to: async retry with timeout and cancel in Java; exponential backoff with jitter in Java; reject requests when CPU is high; route searches to shards by path; oversample then rerank search results
- Copy with it: `server/src/main/java/org/opensearch/action/bulk/BackoffPolicy.java`
- Needs: OpenSearch ThreadPool, ActionListener and TimeValue classes; Log4j
- Change: For the retry class, replace ThreadPool with a ScheduledExecutorService and ActionListener with your callback type. The pipeline processors only run inside OpenSearch; write yours as a plugin.
- Watch out: The full- and equal-jitter iterators never end, so the caller must impose its own limit. The full-jitter one has no configurable cap: delays double up to Integer.MAX_VALUE ms. A rejection on a named executor is marked TODO in RetryableAction.

### qdrant/qdrant

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/search-and-vector/vendored/qdrant/) · [upstream](https://github.com/qdrant/qdrant)

Vector database in Rust. The parts read are two small rank-merging functions, the planner that picks between graph search and full scan when a filter is present, and an allowlist for download URLs.

- **URL allowlist against SSRF**: [`src/common/snapshot_url_allowlist.rs:15`](../../data-and-backend/search-and-vector/vendored/qdrant/src/common/snapshot_url_allowlist.rs#L15) `SnapshotUrlAllowlist`. Parses both the rule and the URL instead of comparing strings, matches whole path segments, rejects encoded slashes, stops host wildcards from matching IP addresses, and allows nothing when the list is empty.
- **Weighted reciprocal rank fusion**: [`lib/segment/src/common/reciprocal_rank_fusion.rs:54`](../../data-and-backend/search-and-vector/vendored/qdrant/lib/segment/src/common/reciprocal_rank_fusion.rs#L54) `rrf_scoring`. Weights stretch the rank positions, so a 3:1 weight means about three results from one list per one from the other. Short, and has unit tests in the same file.
- **Score-based fusion**: [`lib/segment/src/common/score_fusion.rs:53`](../../data-and-backend/search-and-vector/vendored/qdrant/lib/segment/src/common/score_fusion.rs#L53) `score_fusion`. Normalises each list by min-max or by three standard deviations before adding weighted scores, and gives equal scores 0.5 rather than dividing by zero.
- **Filtered vector search planner**: [`lib/segment/src/index/hnsw_index/hnsw/read_view/dispatch.rs:33`](../../data-and-backend/search-and-vector/vendored/qdrant/lib/segment/src/index/hnsw_index/hnsw/read_view/dispatch.rs#L33) `search`. Estimates how many points pass the filter: few means plain scan, many means graph search, and in between it samples ids to decide.
- Use it to: merge keyword and vector results; choose index or full scan for filtered vector search; block unsafe download URLs (SSRF)
- Needs: serde and url crates (allowlist); Qdrant ScoredPoint and segment types (fusion, planner)
- Change: Replace ScoredPoint with your own id and score type in the fusion functions. Treat the planner as a design to follow, since it depends on the whole segment crate. For a whole database, run Qdrant as a service.
- Watch out: The default RRF constant is 2, not the common 60, so top ranks dominate. Ties are not broken in a stable way. The allowlist never resolves host names, so it does not stop DNS rebinding.

### weaviate/weaviate

**Adapt** · `BSD-3-Clause` · [local copy](../../data-and-backend/search-and-vector/vendored/weaviate/) · [upstream](https://github.com/weaviate/weaviate)

Go vector database. The parts read merge keyword and vector results by rank or by normalised score, trim a result list at a natural score gap, and refuse work when memory or memory maps run low.

- **Hybrid result fusion**: [`usecases/traverser/hybrid/hybrid_fusion.go:93`](../../data-and-backend/search-and-vector/vendored/weaviate/usecases/traverser/hybrid/hybrid_fusion.go#L93) `FusionRelativeScore`. Scales each list to 0-1, handles lists where all scores are equal, applies weights and records an explanation per hit; ties fall back to the original score and then the id. FusionRanked beside it does RRF.
- **Memory guard**: [`usecases/memwatch/monitor.go:123`](../../data-and-backend/search-and-vector/vendored/weaviate/usecases/memwatch/monitor.go#L123) `CheckMappingAndReserve`. Reserves memory maps for a time window using a ring of per-second slots on a monotonic clock, so a burst of requests cannot all pass the same stale count. CheckAlloc beside it guards heap size.
- **Automatic result cut-off**: [`entities/autocut/autocut.go:14`](../../data-and-backend/search-and-vector/vendored/weaviate/entities/autocut/autocut.go#L14) `Autocut`. Finds the point where normalised scores jump away from a straight line, giving a cut-off without a fixed threshold; short, no imports.
- **HNSW neighbour heuristic**: [`adapters/repos/db/vector/hnsw/heuristic.go:23`](../../data-and-backend/search-and-vector/vendored/weaviate/adapters/repos/db/vector/hnsw/heuristic.go#L23) `selectNeighborsHeuristic`. Drops candidates closer to a chosen neighbour than to the query, tolerates vectors deleted meanwhile, and skips the quadratic loop when every candidate is an exact duplicate.
- Use it to: hybrid search score fusion in Go; cut off weak search results automatically; check memory before allocating in Go; HNSW neighbour selection in Go
- Needs: Weaviate search.Result and entity packages (fusion); Linux /proc for map counting (memwatch)
- Change: Autocut copies as is. For fusion, replace search.Result with your own struct holding id, score and original score. For memwatch, pass your own heap reader and debug.SetMemoryLimit.
- Watch out: The RRF constant 60 is hard-coded with a TODO, and FusionRanked panics if DocID is nil. FusionRelativeScore checks for empty input only in the first two lists. The lowest hit in each list scores 0. Map counting returns 0 outside Linux.

### elastic/elasticsearch

**Reference only** · `AGPL-3.0 / SSPL / Elastic-2.0` · link only · [upstream](https://github.com/elastic/elasticsearch)

Java search server. The code read here batches index requests by count, size and time while capping total bytes in flight, and stops vector graph searches once new neighbours become rare.

- **Bulk writer with backpressure**: [`server/src/main/java/org/elasticsearch/action/bulk/BulkProcessor2.java:44`](https://github.com/elastic/elasticsearch/blob/2d0e5dd54b42a06ab7b0d36a794a726d5282a50c/server/src/main/java/org/elasticsearch/action/bulk/BulkProcessor2.java#L44) (upstream) `BulkProcessor2`. Counts bytes in flight across all outstanding batches, swaps the batch under a mutex but sends outside it, offers either reject or blocking add with an abort check, and schedules a flush only when data exists.
- **Adaptive early exit for HNSW**: [`server/src/main/java/org/elasticsearch/search/vectors/AdaptiveHnswQueueSaturationCollector.java:31`](https://github.com/elastic/elasticsearch/blob/2d0e5dd54b42a06ab7b0d36a794a726d5282a50c/server/src/main/java/org/elasticsearch/search/vectors/AdaptiveHnswQueueSaturationCollector.java#L31) (upstream) `AdaptiveHnswQueueSaturationCollector`. Keeps a smoothed discovery rate with a running mean and variance, and stops only after the rate stays under an adaptive threshold for an adaptive number of candidates, so easy queries finish sooner.
- Use it to: batch writes with backpressure; limit bytes in flight for bulk indexing; stop HNSW search early
- Needs: Elasticsearch server classes; Apache Lucene
- Change: Do not copy: the licence is AGPL/SSPL/Elastic. Run it as a service through its HTTP API and rewrite the patterns yourself.
- Watch out: The in-flight check runs before the new request is added, so the byte cap can be overshot by one request. close() waits up to 30 seconds while holding the add mutex.

---
[← Search Engines & Vector Databases](./README.md) · [All best parts](../../BEST-PARTS.md)
