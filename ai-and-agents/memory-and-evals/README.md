# Agent Memory, Evaluation & Tracing

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/memory-and-evals/` · **Tags**: `memory`, `evals`, `tracing`, `observability`

Long-term memory, evaluation suites and LLM tracing.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| User-level memory | [mem0ai/mem0](https://github.com/mem0ai/mem0) ([local](vendored/mem0/)) | Extraction and scoping |
| Knowledge graph memory | [topoteretes/cognee](https://github.com/topoteretes/cognee) ([local](vendored/cognee/)) | Relationships, not only vectors |
| CI regression tests for LLM output | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) ([local](vendored/deepeval/)) | Unit-test style |
| RAG metrics | [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) ([local](vendored/ragas/)) | Faithfulness and relevance |
| Tracing and prompt management | [langfuse/langfuse](https://github.com/langfuse/langfuse) ([local](vendored/langfuse/)) | Self-hostable |

## How It Works

```mermaid
graph LR
  Agent --> Trace[Traces] --> Dataset --> Eval[Evaluators] --> Gate{Pass?}
  Gate -->|yes| Ship
  Gate -->|no| Agent
```

## Dependencies & Prerequisites

- A labelled dataset, even a small one
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls ai-and-agents/memory-and-evals/vendored
cat ai-and-agents/memory-and-evals/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

9 resources from the source collection, 8 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Memory, context, and personalization

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | Memory layer with extraction, consolidation, user or session scopes, vector storage, and graph memory. | `Apache-2.0` | 70.9k | [`vendored/mem0`](vendored/mem0/) | **In this repo** |
| [letta-ai/letta](https://github.com/letta-ai/letta) | Stateful agents with persistent memory, archival storage, recall, and self-editing memory blocks. | `Apache-2.0` | 25.8k | [`vendored/letta`](vendored/letta/) | **In this repo** |
| [hindsightai/hindsight](https://github.com/hindsightai/hindsight) | Long-term agent memory that learns from sessions, with coding-agent project banks and retrieval. | `MIT` | 76.2k | [`vendored/hindsight`](vendored/hindsight/) | **In this repo** |
| [topoteretes/cognee](https://github.com/topoteretes/cognee) | Memory and knowledge-graph pipeline for agents, combining ingestion, graph construction, and retrieval. | `Apache-2.0` | 34.2k | [`vendored/cognee`](vendored/cognee/) | **In this repo** |

### Evaluation, tracing, and observability

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | LLM tracing, prompt management, datasets, evaluations, cost tracking, and session views. | `MIT` | 39.0k | [`vendored/langfuse`](vendored/langfuse/) | **In this repo** |
| [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | Tracing, evaluation, experiments, and dataset analysis for LLM and agent applications. | `Elastic-2.0` | 12.8k | - | Link only (licence) |
| [comet-ml/opik](https://github.com/comet-ml/opik) | Tracing, evaluation, guardrails, datasets, and experiment tracking with OpenTelemetry support. | `Apache-2.0` | 23.7k | [`vendored/opik`](vendored/opik/) | **In this repo** |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | Unit-testing framework for LLM outputs with metrics for hallucination, relevance, faithfulness, and tool use. | `Apache-2.0` | 20.5k | [`vendored/deepeval`](vendored/deepeval/) | **In this repo** |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | Evaluation datasets and metrics for RAG and agent pipelines, including synthetic test generation. | `Apache-2.0` | 16.7k | [`vendored/ragas`](vendored/ragas/) | **In this repo**; listed as `explodinggradients/ragas` |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
