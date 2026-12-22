# REST & Web Backend Frameworks

> **Domain**: Data & Backend · **Path**: `data-and-backend/backend/` · **Tags**: `fastapi`, `hono`, `nestjs`, `express`, `django`, `laravel`, `spring-boot`, `backend`

Production backend frameworks across Python (FastAPI, DRF), TypeScript (Hono, NestJS, Express), PHP (Laravel), and Java (Spring Boot).

## What This Category Contains

- [`examples/fastapi-starter/main.py`](./examples/fastapi-starter/main.py) - FastAPI starter with lifespan, Pydantic v2, and RFC 9457 Problem Details
- [`examples/hono-examples/`](./examples/hono-examples/) - Hono TypeScript framework examples (`MIT`)

## When to Use What

| Stack | Recommended Framework | License | Best For |
| :--- | :--- | :--- | :--- |
| **TypeScript (Edge/Node)** | `Hono` | MIT | Ultra-fast typed APIs on Node, Bun, Cloudflare Workers |
| **TypeScript (Enterprise)** | `NestJS` | MIT | Modular DI architecture for large teams |
| **Python (Async + OpenAPI)** | `FastAPI` | MIT | AI/ML services, Pydantic validation, auto OpenAPI docs |
| **Python / PHP / Java** | `DRF` / `Laravel` / `Spring Boot` | BSD / MIT / Apache-2.0 | Full batteries-included monoliths |

## How It Works (Architecture)

```mermaid
flowchart LR
  Req["HTTP Request"] --> MW["Auth + Rate Limit + Request ID Middleware"]
  MW --> Val["Schema Validation (Zod / Pydantic)"]
  Val --> Svc["Domain Service Layer"]
  Svc --> Repo["DB / Cache"]
```

## Dependencies & Prerequisites

- Python 3.11+ (`fastapi`, `uvicorn`) or Node.js 20+ (`hono`)

## Setup & Quickstart

```bash
# Run the minimal FastAPI RFC 9457 starter
pip install fastapi uvicorn
uvicorn main:app --app-dir data-and-backend/backend/examples/fastapi-starter --reload
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [fastapi/fastapi](https://github.com/fastapi/fastapi) | `MIT` | Python | 105.6k | FastAPI framework, high performance, easy to learn, fast to code, ready for production |
| [nestjs/nest](https://github.com/nestjs/nest) | `MIT` | TypeScript | 77.3k | A progressive TypeScript framework for Node.js backends: from a small API in one file to efficient, sc... |
| [expressjs/express](https://github.com/expressjs/express) | `MIT` | JavaScript | 69.8k | Fast, unopinionated, minimalist web framework for node. |
| [encode/django-rest-framework](https://github.com/encode/django-rest-framework) | `BSD-3-Clause` | Python | 30.3k | Web APIs for Django. 🎸 |
| [laravel/laravel](https://github.com/laravel/laravel) | `Unlicensed / Check Upstream` | Blade | 85.6k | Laravel is a web application framework with expressive, elegant syntax. We’ve already laid the foundat... |
| [spring-projects/spring-boot](https://github.com/spring-projects/spring-boot) | `Apache-2.0` | Java | 82.0k | Spring Boot helps you to create Spring-powered, production-grade applications and services with absolu... |
| [honojs/hono](https://github.com/honojs/hono) | `MIT` | TypeScript | 33.5k | **Vendored** at [`examples/hono-examples/`](./examples/hono-examples/) - Web framework built on Web Standards |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
