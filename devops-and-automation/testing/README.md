# Unit, Integration, E2E & Load Testing

> **Domain**: DevOps & Automation · **Path**: `devops-and-automation/testing/` · **Tags**: `testing`, `playwright`, `vitest`, `jest`, `pytest`, `locust`, `k6`, `testcontainers`

Unit testing (Vitest, Jest, Pytest), E2E browser testing (Playwright, Cypress), Testcontainers, and load testing (Locust, k6, Artillery).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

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
<!-- collection:start -->
## Collected Resources

35 resources from the source collection, 31 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Code, browser, and database servers

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Official Playwright browser automation through accessibility snapshots rather than screenshots. | `Apache-2.0` | 41.4k | [`vendored/playwright-mcp`](../../ai-and-agents/mcp/vendored/playwright-mcp/) | **In this repo** |

### Developer portals and internal platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [hoppscotch/hoppscotch](https://github.com/hoppscotch/hoppscotch) | API client and testing interface with collections, environments, and team collaboration. | `MIT` | 81.2k | [`vendored/hoppscotch`](../../data-and-backend/documentation/vendored/hoppscotch/) | **In this repo** |
| [usebruno/bruno](https://github.com/usebruno/bruno) | Offline-first API client with Git-friendly collections and testing. | `MIT` | 49.0k | [`vendored/bruno`](../../data-and-backend/documentation/vendored/bruno/) | **In this repo** |

### MDX, component docs, and code presentation

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [storybookjs/storybook](https://github.com/storybookjs/storybook) | Component documentation, examples, controls, testing, and visual regression. | `MIT` | 92.1k | [`vendored/storybook`](../../data-and-backend/documentation/vendored/storybook/) | **In this repo** |

### Browser, desktop and computer-use automation

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [microsoft/playwright](https://github.com/microsoft/playwright) | Cross-browser automation with auto-wait, tracing and codegen. | `Apache-2.0` | 103.3k | [`vendored/playwright`](../automation/vendored/playwright/) | **In this repo** |
| [SeleniumHQ/selenium](https://github.com/SeleniumHQ/selenium) | WebDriver standard with multi-language bindings. | `Apache-2.0` | 34.7k | [`vendored/selenium`](../automation/vendored/selenium/) | **In this repo** |

### Unit and component testing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [vitest-dev/vitest](https://github.com/vitest-dev/vitest) | Vite-native runner. Browser Mode runs component tests in real Chromium through Playwright and has been stable since Vitest 4.0. | `MIT` | 17.7k | [`vendored/vitest`](vendored/vitest/) | **In this repo** |
| [jestjs/jest](https://github.com/jestjs/jest) | Established JavaScript runner with snapshots and mocking. | `MIT` | 45.5k | [`vendored/jest`](vendored/jest/) | **In this repo** |
| [mochajs/mocha](https://github.com/mochajs/mocha) | Flexible Node test framework. | `MIT` | 22.9k | [`vendored/mocha`](vendored/mocha/) | **In this repo** |
| [pytest-dev/pytest](https://github.com/pytest-dev/pytest) | Python testing with fixtures and plugins. | `MIT` | 15.0k | [`vendored/pytest`](vendored/pytest/) | **In this repo** |
| [sebastianbergmann/phpunit](https://github.com/sebastianbergmann/phpunit) | PHP unit testing. | `BSD-3-Clause` | 20.1k | [`vendored/phpunit`](vendored/phpunit/) | **In this repo** |
| [testing-library/dom-testing-library](https://github.com/testing-library/dom-testing-library) | User-centric DOM and component testing. | `MIT` | 3.4k | [`vendored/dom-testing-library`](vendored/dom-testing-library/) | **In this repo** |

### End-to-end and browser testing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [cypress-io/cypress](https://github.com/cypress-io/cypress) | In-browser E2E and component testing. In one 209-test comparison, Playwright and Cypress took five to seven times longer than Vitest Browser Mode. | `MIT` | 51.1k | [`vendored/cypress`](vendored/cypress/) | **In this repo** |
| [webdriverio/webdriverio](https://github.com/webdriverio/webdriverio) | WebDriver and BiDi automation, including mobile. | `MIT` | 9.9k | [`vendored/webdriverio`](vendored/webdriverio/) | **In this repo** |
| [testcontainers/testcontainers-node](https://github.com/testcontainers/testcontainers-node) | Throwaway Docker databases and services for integration and database tests. | `MIT` | 2.7k | [`vendored/testcontainers-node`](vendored/testcontainers-node/) | **In this repo** |

### API, contract and mocking

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [schemathesis/schemathesis](https://github.com/schemathesis/schemathesis) | Property-based API testing from OpenAPI. | `MIT` | 3.9k | [`vendored/schemathesis`](vendored/schemathesis/) | **In this repo** |
| [pact-foundation/pact-js](https://github.com/pact-foundation/pact-js) | Consumer-driven contract testing. | `MIT` | 1.8k | [`vendored/pact-js`](vendored/pact-js/) | **In this repo** |
| [mswjs/msw](https://github.com/mswjs/msw) | Network-level API mocking. | `MIT` | 18.4k | [`vendored/msw`](vendored/msw/) | **In this repo** |
| [wiremock/wiremock](https://github.com/wiremock/wiremock) | HTTP mock server with record and replay. | `Apache-2.0` | 7.5k | [`vendored/wiremock`](vendored/wiremock/) | **In this repo** |
| [stoplightio/prism](https://github.com/stoplightio/prism) | OpenAPI mock server and validator. | `Apache-2.0` | 5.1k | [`vendored/prism`](vendored/prism/) | **In this repo** |
| [mock-server/mockserver-monorepo](https://github.com/mock-server/mockserver-monorepo) | Mock and proxy server. | `Apache-2.0` | 5.0k | [`vendored/mockserver-monorepo`](vendored/mockserver-monorepo/) | **In this repo**; listed as `mock-server/mockserver` |

### Load and performance

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [grafana/k6](https://github.com/grafana/k6) | JavaScript-scripted load testing. | `AGPL-3.0` | 32.6k | - | Link only (licence) |
| [locustio/locust](https://github.com/locustio/locust) | Python load tests with a web UI and distributed workers. | `MIT` | 28.4k | [`vendored/locust`](vendored/locust/) | **In this repo** |
| [apache/jmeter](https://github.com/apache/jmeter) | GUI and CLI load testing with many protocols. | `Apache-2.0` | 9.6k | [`vendored/jmeter`](vendored/jmeter/) | **In this repo** |
| [tsenart/vegeta](https://github.com/tsenart/vegeta) | HTTP load tester. | `MIT` | 25.3k | [`vendored/vegeta`](vendored/vegeta/) | **In this repo** |
| [GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse) | Web performance and accessibility audits. | `Apache-2.0` | 31.4k | [`vendored/lighthouse`](vendored/lighthouse/) | **In this repo** |

### Visual regression and accessibility

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [lost-pixel/lost-pixel](https://github.com/lost-pixel/lost-pixel) | Open-source visual regression. | `MIT` | 1.7k | [`vendored/lost-pixel`](vendored/lost-pixel/) | **In this repo**; archived upstream |
| [reg-viz/reg-suit](https://github.com/reg-viz/reg-suit) | Screenshot diffing in CI. | `MIT` | 1.3k | [`vendored/reg-suit`](vendored/reg-suit/) | **In this repo** |
| [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | Accessibility rules engine. | `MPL-2.0` | 8.1k | - | Link only (licence) |
| [pa11y/pa11y](https://github.com/pa11y/pa11y) | Accessibility CLI and CI runner. | `LGPL-3.0` | 4.6k | - | Link only (licence) |

### Property-based, fuzz and mutation testing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [HypothesisWorks/hypothesis](https://github.com/HypothesisWorks/hypothesis) | Property-based testing for Python. | `MPL-2.0` | 9.5k | - | Link only (licence) |
| [dubzzz/fast-check](https://github.com/dubzzz/fast-check) | Property-based testing for JavaScript. | `MIT` | 5.5k | [`vendored/fast-check`](vendored/fast-check/) | **In this repo** |
| [google/oss-fuzz](https://github.com/google/oss-fuzz) | Continuous fuzzing for open-source projects. | `Apache-2.0` | 13.1k | [`vendored/oss-fuzz`](vendored/oss-fuzz/) | **In this repo** |
| [stryker-mutator/stryker-js](https://github.com/stryker-mutator/stryker-js) | Mutation testing. | `Apache-2.0` | 3.5k | [`vendored/stryker-js`](vendored/stryker-js/) | **In this repo** |
| [faker-js/faker](https://github.com/faker-js/faker) | Test data generation. | `MIT` | 15.6k | [`vendored/faker`](vendored/faker/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
