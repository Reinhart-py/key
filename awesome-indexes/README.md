# Awesome Indexes & Machine-Readable Discovery

> **Domain**: Discovery · **Path**: `awesome-indexes/` · **Tags**: `awesome-lists`, `self-hosted`, `catalog`, `json`, `csv`, `discovery`

Master curated indexes and machine-readable software catalogs for AI coding agents and developers.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`scripts/search_apps.py`](./scripts/search_apps.py) - CLI tool to query the 5,739-app JSON dataset locally
- [`vendored/awesome/`](./vendored/awesome/) - Vendored `sindresorhus/awesome` master index (`CC0-1.0`)
- [`vendored/awesome-self-hosted-apps/`](./vendored/awesome-self-hosted-apps/) - Vendored `awesome-self-hosted-apps` CSV & JSON dataset (`CC-BY-4.0`)

## When to Use What

| Resource | Best For | Format | License |
| :--- | :--- | :--- | :--- |
| `sindresorhus/awesome` | Broad domain discovery across all software ecosystems | Markdown | CC0-1.0 |
| `awesome-selfhosted` | Evaluating deployable self-hosted open-source applications | Markdown | CC-BY-SA-3.0 |
| `awesome-self-hosted-apps` | Programmatic filtering of 5,739 apps across 48 categories | CSV / JSON | CC-BY-4.0 |

## How It Works (Architecture)

```mermaid
flowchart LR
  A["Developer / AI Agent Need"] --> B["CATALOG.json (Local Warehouse)"]
  B -->|Found locally| C["Vendored Code / Config / Schema"]
  B -->|Need broader ecosystem| D["awesome-self-hosted-apps (5,739 JSON/CSV)"]
  D --> E["scripts/search_apps.py"]
  B -->|Need niche domain index| F["sindresorhus/awesome"]
```

## Dependencies & Prerequisites

- Python 3.10+ (for `scripts/search_apps.py` CLI search)

## Setup & Quickstart

```bash
# Search 5,739 self-hosted apps locally by keyword, category, or license
python awesome-indexes/scripts/search_apps.py invoice --license MIT
python awesome-indexes/scripts/search_apps.py crm --limit 10
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [sindresorhus/awesome](https://github.com/sindresorhus/awesome) | `CC0-1.0` | - | 556.5k | **Vendored** at [`vendored/awesome/`](./vendored/awesome/) - 😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled un... |
| [awesome-selfhosted/awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) | `CC-BY-SA-3.0` | - | 348.6k | A list of Free Software network services and web applications which can be hosted on your own servers |
| [stack127labs/awesome-self-hosted-apps](https://github.com/stack127labs/awesome-self-hosted-apps) | `CC-BY-4.0` | - | 0 | **Vendored** at [`vendored/awesome-self-hosted-apps/`](./vendored/awesome-self-hosted-apps/) - A list of 4,800+ self-hosted apps in 42 categories, with license, status, Docker support, and stars. D... |

---
---
[← Back to Master Index](../README.md) · [Machine Catalog](../CATALOG.json)
