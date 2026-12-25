# Document Management & Archiving (DMS)

> **Domain**: Business Operations · **Path**: `business-operations/document-management/` · **Tags**: `dms`, `ocr`, `paperless-ngx`, `teedy`, `archiving`, `documents`

OCR document scanning, full-text indexing, and self-hosted archiving (Paperless-ngx, Teedy).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`configs/docker-compose.paperless.yml`](./configs/docker-compose.paperless.yml) - Self-hosted Paperless-ngx + PostgreSQL + Valkey Compose stack

## When to Use What

| Tool | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Paperless-ngx** | Python / Django / OCR | GPL-3.0 | Automated OCR ingestion, tagging, full-text search |
| **Teedy (sismics/docs)** | Java (WAR) | GPL-2.0 | Lightweight self-hosted team document vault |

## How It Works (Architecture)

```mermaid
flowchart LR
  Scan["PDF / Email / Scanner"] --> OCR["Tesseract OCR + Metadata Extractor"]
  OCR --> Index["Full-Text Index + Tags"]
  Index --> Vault["Paperless-ngx Web UI"]
```

## Dependencies & Prerequisites

- Docker & Docker Compose

## Setup & Quickstart

```bash
docker compose -f business-operations/document-management/configs/docker-compose.paperless.yml up -d
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | `GPL-3.0` | Python | 49.5k | A community-supported supercharged document management system: scan, index and archive all your documents |
| [sismics/docs](https://github.com/sismics/docs) | `GPL-2.0` | JavaScript | 2.6k | Lightweight document management system packed with all the features you can expect from big expensive ... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
