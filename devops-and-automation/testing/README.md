# Unit, Integration, E2E & Load Testing

> **Domain**: DevOps & Automation · **Path**: `devops-and-automation/testing/` · **Tags**: `testing`, `playwright`, `vitest`, `jest`, `pytest`, `locust`, `k6`, `testcontainers`

Unit testing (Vitest, Jest, Pytest), E2E browser testing (Playwright, Cypress), Testcontainers, and load testing (Locust, k6, Artillery).

## What This Category Contains

- [`examples/vitest-examples/`](./examples/vitest-examples/) - Vitest unit & React Testing Library examples (`MIT`)
- [`examples/locust-examples/`](./examples/locust-examples/) - Locust distributed Python load-testing examples (`MIT`)

## When to Use What

| Test Layer | Recommended Tool | License |
| :--- | :--- | :--- |
| **Unit / Component (TS)** | `Vitest` (modern/fast) or `Jest` | MIT |
| **Unit / API (Python)** | `Pytest` | MIT |
| **End-to-End Browser** | `Playwright` | Apache-2.0 |
| **Load Testing** | `Locust` (MIT, Python) / `Artillery` (MPL-2.0) / `k6` (AGPL-3.0) | MIT / MPL-2.0 / AGPL-3.0 |

## How It Works (Architecture)

```mermaid
flowchart TB
  Unit["Unit Tests (Vitest / Pytest)"] --> Int["Integration Tests (Testcontainers)"]
  Int --> E2E["E2E Tests (Playwright)"]
  E2E --> Load["Load Tests (Locust / k6)"]
```

## Dependencies & Prerequisites

- Node.js 20+ (Vitest/Playwright) or Python 3.10+ (Pytest/Locust)

## Setup & Quickstart

```bash
# Explore vendored Vitest & Locust examples
ls devops-and-automation/testing/examples/vitest-examples/examples
ls devops-and-automation/testing/examples/locust-examples/examples
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [atinfo/awesome-test-automation](https://github.com/atinfo/awesome-test-automation) | `Unlicensed / Check Upstream` | - | 7.2k | A curated list of awesome test automation frameworks, tools, libraries, and software for different pro... |
| [microsoft/playwright](https://github.com/microsoft/playwright) | `Apache-2.0` | TypeScript | 103.1k | Playwright is a framework for Web Testing and Automation. It allows testing Chromium, Firefox and WebK... |
| [cypress-io/cypress](https://github.com/cypress-io/cypress) | `MIT` | TypeScript | 51.1k | Fast, easy and reliable testing for anything that runs in a browser. |
| [SeleniumHQ/selenium](https://github.com/SeleniumHQ/selenium) | `Apache-2.0` | Java | 34.7k | A browser automation framework and ecosystem. |
| [vitest-dev/vitest](https://github.com/vitest-dev/vitest) | `MIT` | TypeScript | 17.6k | **Vendored** at [`examples/vitest-examples/`](./examples/vitest-examples/) - Next generation testing framework powered by Vite. |
| [jestjs/jest](https://github.com/jestjs/jest) | `MIT` | TypeScript | 45.5k | Delightful JavaScript Testing. |
| [pytest-dev/pytest](https://github.com/pytest-dev/pytest) | `MIT` | Python | 15.0k | The pytest framework makes it easy to write small tests, yet scales to support complex functional testing |
| [grafana/k6](https://github.com/grafana/k6) | `AGPL-3.0` | Go | 32.6k | A modern load testing tool, using Go and JavaScript |
| [locustio/locust](https://github.com/locustio/locust) | `MIT` | Python | 28.4k | **Vendored** at [`examples/locust-examples/`](./examples/locust-examples/) - Write scalable load tests in plain Python 🚗💨 |
| [artilleryio/artillery](https://github.com/artilleryio/artillery) | `MPL-2.0` | TypeScript | 9.1k | The complete load testing platform. Everything you need for production-grade load tests. Serverless & ... |
| [testcontainers/testcontainers-java](https://github.com/testcontainers/testcontainers-java) | `MIT` | Java | 8.8k | Testcontainers is a Java library that supports JUnit tests, providing lightweight, throwaway instances... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
