# API Specifications & Developer Documentation

> **Domain**: Data & Backend · **Path**: `data-and-backend/documentation/` · **Tags**: `openapi`, `swagger-ui`, `redoc`, `scalar`, `docusaurus`, `docs`

OpenAPI 3.1 examples and interactive documentation generators (Scalar, Redoc, Swagger UI, Docusaurus).

## What This Category Contains

- [`examples/openapi-3.1/`](./examples/openapi-3.1/) - Official OpenAPI 3.1 specification examples (`Apache-2.0`)

## When to Use What

| Tool | Best For | License |
| :--- | :--- | :--- |
| `Scalar` | Modern interactive API reference & playground | MIT |
| `Redoc` | Clean three-panel OpenAPI documentation | MIT |
| `Swagger UI` | Classic interactive OpenAPI try-it-out | Apache-2.0 |
| `Docusaurus` | Full product docs, guides, versioning, MDX | MIT |

## How It Works (Architecture)

```mermaid
flowchart LR
  Spec["OpenAPI 3.1 YAML/JSON"] --> Scalar["Scalar / Redoc / Swagger UI"]
  Guides["Markdown / MDX Guides"] --> Docu["Docusaurus Static Site"]
```

## Dependencies & Prerequisites

- OpenAPI 3.0/3.1 spec file

## Setup & Quickstart

```bash
ls data-and-backend/documentation/examples/openapi-3.1/examples/v3.1
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [OAI/OpenAPI-Specification](https://github.com/OAI/OpenAPI-Specification) | `Apache-2.0` | Markdown | 31.4k | **Vendored** at [`examples/openapi-3.1/`](./examples/openapi-3.1/) - The OpenAPI Specification Repository |
| [swagger-api/swagger-ui](https://github.com/swagger-api/swagger-ui) | `Apache-2.0` | JavaScript | 29.1k | Swagger UI is a collection of HTML, JavaScript, and CSS assets that dynamically generate beautiful doc... |
| [Redocly/redoc](https://github.com/Redocly/redoc) | `MIT` | TypeScript | 26.1k | 📘  OpenAPI/Swagger-generated API Reference Documentation |
| [scalar/scalar](https://github.com/scalar/scalar) | `MIT` | TypeScript | 16.6k | Scalar is an open-source API platform:　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　🌐 Modern REST API Client　... |
| [facebook/docusaurus](https://github.com/meta/docusaurus) | `MIT` | TypeScript | 67.0k | Easy to maintain open source documentation websites. |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
