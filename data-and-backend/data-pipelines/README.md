# Data Pipelines & ETL

> **Domain**: Data & Backend · **Path**: `data-and-backend/data-pipelines/` · **Tags**: `etl`, `elt`, `orchestration`, `airflow`, `dbt`

Data orchestration, ELT connectors and transformation.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Scheduled Python DAGs | [apache/airflow](https://github.com/apache/airflow) ([local](vendored/airflow/)) | Largest provider library |
| Asset lineage | [dagster-io/dagster](https://github.com/dagster-io/dagster) ([local](vendored/dagster/)) | Asset-centric model |
| SQL transformations | [dbt-labs/dbt](https://github.com/dbt-labs/dbt) ([local](vendored/dbt/)) | Tests and docs in Git |
| Load an API into a warehouse | [dlt-hub/dlt](https://github.com/dlt-hub/dlt) ([local](vendored/dlt/)) | A library, with schema evolution |

## How It Works

```mermaid
graph LR
  Sources --> Extract --> Raw[(Raw)] --> Transform --> Marts[(Marts)] --> BI
```

## Dependencies & Prerequisites

- A warehouse or Postgres target
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls data-and-backend/data-pipelines/vendored
cat data-and-backend/data-pipelines/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

11 resources from the source collection, 10 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Universal integration and connector platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | Data integration platform with hundreds of connectors and a connector development kit. | `Elastic-2.0` | 22.6k | - | Link only (licence) |

### Data orchestration and ETL

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [apache/airflow](https://github.com/apache/airflow) | Python DAG scheduler with a large provider library. | `Apache-2.0` | 48.1k | [`vendored/airflow`](vendored/airflow/) | **In this repo** |
| [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect) | Python flows with retries, caching and a UI. | `Apache-2.0` | 24.4k | [`vendored/prefect`](vendored/prefect/) | **In this repo** |
| [dagster-io/dagster](https://github.com/dagster-io/dagster) | Asset-centric orchestration with lineage. | `Apache-2.0` | 16.6k | [`vendored/dagster`](vendored/dagster/) | **In this repo** |
| [meltano/meltano](https://github.com/meltano/meltano) | Singer-based ELT with CLI orchestration. | `MIT` | 2.7k | [`vendored/meltano`](vendored/meltano/) | **In this repo** |
| [dbt-labs/dbt](https://github.com/dbt-labs/dbt) | SQL transformations with tests and docs. | `Apache-2.0` | 14.3k | [`vendored/dbt`](vendored/dbt/) | **In this repo**; listed as `dbt-labs/dbt-core` |
| [apache/nifi](https://github.com/apache/nifi) | Visual dataflow with provenance and back-pressure. | `Apache-2.0` | 6.4k | [`vendored/nifi`](vendored/nifi/) | **In this repo** |
| [mage-ai/mage-ai](https://github.com/mage-ai/mage-ai) | Notebook-style pipelines. | `Apache-2.0` | 8.9k | [`vendored/mage-ai`](vendored/mage-ai/) | **In this repo** |
| [bruin-data/bruin](https://github.com/bruin-data/bruin) | Ingestion, transformation and quality in one CLI. | `Apache-2.0` | 1.8k | [`vendored/bruin`](vendored/bruin/) | **In this repo** |
| [apache/hop](https://github.com/apache/hop) | Visual ETL, a successor to Pentaho Kettle. | `Apache-2.0` | 1.6k | [`vendored/hop`](vendored/hop/) | **In this repo** |
| [dlt-hub/dlt](https://github.com/dlt-hub/dlt) | Python library for loading data with schema evolution. | `Apache-2.0` | 6.2k | [`vendored/dlt`](vendored/dlt/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
