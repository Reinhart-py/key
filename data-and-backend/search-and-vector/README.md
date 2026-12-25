# Search Engines & Vector Databases

> **Domain**: Data & Backend · **Path**: `data-and-backend/search-and-vector/` · **Tags**: `search`, `vector`, `rag`, `hybrid-search`

Full-text search and vector retrieval.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Vectors beside existing Postgres data | [pgvector/pgvector](https://github.com/pgvector/pgvector) ([local](vendored/pgvector/)) | No new service |
| Heavily filtered vector search | [qdrant/qdrant](https://github.com/qdrant/qdrant) ([local](vendored/qdrant/)) | Payload filtering |
| Billions of vectors | [milvus-io/milvus](https://github.com/milvus-io/milvus) ([local](vendored/milvus/)) | Distributed |
| Full-text at scale | [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) ([local](vendored/OpenSearch/)) | Apache-2.0 |
| Quick prototype | [chroma-core/chroma](https://github.com/chroma-core/chroma) ([local](vendored/chroma/)) | Runs in process |

## How It Works

```mermaid
graph LR
  Docs --> Chunk --> Embed --> Index[(Vector + keyword index)]
  Query --> Hybrid[Hybrid search] --> Index
  Hybrid --> Rerank --> Answer
```

## Dependencies & Prerequisites

- An embedding model; the same one for indexing and querying
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls data-and-backend/search-and-vector/vendored
cat data-and-backend/search-and-vector/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

10 resources from the source collection, 7 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Documentation search and AI retrieval

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [typesense/typesense](https://github.com/typesense/typesense) | Typo-tolerant search with faceting, geosearch, and vector search. | `GPL-3.0` | 27.3k | - | Link only (licence) |
| [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) | Fast search with typo tolerance, filtering, and AI-powered hybrid search. | `MIT + BUSL-1.1` | 60.3k | - | Link only (licence) |

### Search engines

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [elastic/elasticsearch](https://github.com/elastic/elasticsearch) | Full-text and vector search. | `AGPL-3.0 / SSPL / Elastic-2.0` | 79.6k | - | Link only (licence) |
| [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) | Apache-licensed Elasticsearch fork. | `Apache-2.0` | 14.2k | [`vendored/OpenSearch`](vendored/OpenSearch/) | **In this repo** |
| [apache/solr](https://github.com/apache/solr) | Mature Lucene-based search. | `Apache-2.0` | 1.7k | [`vendored/solr`](vendored/solr/) | **In this repo** |

### Vector databases and RAG retrieval

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | Rust vector database with strong filtering. | `Apache-2.0` | 36.2k | [`vendored/qdrant`](vendored/qdrant/) | **In this repo** |
| [milvus-io/milvus](https://github.com/milvus-io/milvus) | Distributed vector database for billions of vectors. | `Apache-2.0` | 46.9k | [`vendored/milvus`](vendored/milvus/) | **In this repo** |
| [weaviate/weaviate](https://github.com/weaviate/weaviate) | Vector database with hybrid search and modules. | `BSD-3-Clause` | 17.0k | [`vendored/weaviate`](vendored/weaviate/) | **In this repo** |
| [chroma-core/chroma](https://github.com/chroma-core/chroma) | Quickest vector store for prototyping. | `Apache-2.0` | 29.9k | [`vendored/chroma`](vendored/chroma/) | **In this repo** |
| [pgvector/pgvector](https://github.com/pgvector/pgvector) | Postgres extension with HNSW and IVFFlat indexes. | `PostgreSQL` | 24.1k | [`vendored/pgvector`](vendored/pgvector/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
