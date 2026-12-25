# Best Parts: Unit, Integration, E2E & Load Testing

What to reuse from each project, found by reading its code. 34 projects: 10 reuse as is, 18 adapt, 5 reference only, 1 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Load test an HTTP API at a steady or changing rate | **tsenart/vegeta** [`lib/attack.go:446`](../../devops-and-automation/testing/vendored/vegeta/lib/attack.go#L446) | Small Go library with a clear split between timing, sending and results. | locustio/locust for user journeys written in Python; grafana/k6 as a tool (AGPL); apache/jmeter for a desktop editor. |
| Find page elements as a user would and wait for the UI to settle | **testing-library/dom-testing-library** [`src/wait-for.js:18`](../../devops-and-automation/testing/vendored/dom-testing-library/src/wait-for.js#L18) | Permissive, small, and works with any framework. | SeleniumHQ/selenium when you need a real browser. |
| Mock or record an HTTP API for tests | **wiremock/wiremock** [`wiremock-core/src/main/java/com/github/tomakehurst/wiremock/stubbing/StoreBackedStubMappings.java:94`](../../devops-and-automation/testing/vendored/wiremock/wiremock-core/src/main/java/com/github/tomakehurst/wiremock/stubbing/StoreBackedStubMappings.java#L94) | Covers stubs, step-by-step scenarios, recording and webhooks. | mock-server/mockserver-monorepo, whose forwarding address filter is also worth copying. |
| Find API bugs from an OpenAPI file | **schemathesis/schemathesis** [`src/schemathesis/specs/openapi/negative/mutations.py:392`](https://github.com/schemathesis/schemathesis/blob/6092a98289923f86643326519a4e11fd2fc1b956/src/schemathesis/specs/openapi/negative/mutations.py#L392) (upstream) | Creates invalid requests from the schema on purpose and handles logins, rate limits and outages. | HypothesisWorks/hypothesis for property tests of plain Python code. |
| Use a real database or service in tests | **testcontainers/testcontainers-java** [`core/src/main/java/org/testcontainers/containers/GenericContainer.java:341`](../../devops-and-automation/testing/vendored/testcontainers-java/core/src/main/java/org/testcontainers/containers/GenericContainer.java#L341) | Handles readiness, clear failure messages and clean-up. | wiremock/wiremock if the service only speaks HTTP. Or: **testcontainers/testcontainers-node** [`packages/modules/postgresql/src/postgresql-container.ts:225`](../../devops-and-automation/testing/vendored/testcontainers-node/packages/modules/postgresql/src/postgresql-container.ts#L225). Starts a throwaway database, restores it from a snapshot between tests, and cleans up after crashes. |
| Check page speed and quality in CI | **GoogleChrome/lighthouse** [`core/runner.js:373`](../../devops-and-automation/testing/vendored/lighthouse/core/runner.js#L373) | Permissive, and separates collecting page data from scoring it. | dequelabs/axe-core or pa11y/pa11y as installed tools for accessibility only. |
| Run tests or jobs in a pool of worker processes | **mochajs/mocha** [`lib/nodejs/parallel-buffered-runner.js:87`](../../devops-and-automation/testing/vendored/mocha/lib/nodejs/parallel-buffered-runner.js#L87) | Shows how to buffer results from Node workers and stop early. | sebastianbergmann/phpunit for PHP, with retry and worker replacement. Or: **jestjs/jest** [`packages/jest-worker/src/workers/ChildProcessWorker.ts:58`](../../devops-and-automation/testing/vendored/jest/packages/jest-worker/src/workers/ChildProcessWorker.ts#L58). jest-worker is a separate package with task queues, retries and crash handling. |
| Fuzz code in pull requests | **google/oss-fuzz** [`infra/cifuzz/fuzz_target.py:333`](../../devops-and-automation/testing/vendored/oss-fuzz/infra/cifuzz/fuzz_target.py#L333) | Reports only repeatable crashes that the change introduced. | schemathesis/schemathesis for web APIs. |
| Mock HTTP calls in unit and UI tests | **mswjs/msw** [`src/node/async-handlers-controller.ts:14`](../../devops-and-automation/testing/vendored/msw/src/node/async-handlers-controller.ts#L14) | The same handlers work in Node and the browser, and concurrent tests can keep their own mocks. | If you have an OpenAPI file and want a whole fake server, use stoplightio/prism. |
| Fake server from an OpenAPI file | **stoplightio/prism** [`packages/http/src/mocker/index.ts:56`](../../devops-and-automation/testing/vendored/prism/packages/http/src/mocker/index.ts#L56) | Validates requests and answers with the responses the spec defines. | To write answers by hand per test, use mswjs/msw; to prove client and server agree, use pact-foundation/pact-js. |
| Browser end-to-end tests | **microsoft/playwright** [`packages/injected/src/selectorGenerator.ts:78`](../../devops-and-automation/automation/vendored/playwright/packages/injected/src/selectorGenerator.ts#L78) | Drives several browser engines and generates short, stable selectors by scoring role, text and test id candidates. | For native mobile apps through Appium, use webdriverio/webdriverio; for tests that run inside the page, use cypress-io/cypress. |
| Screenshot comparison in CI | **reg-viz/reg-suit** [`packages/reg-keygen-git-hash-plugin/src/commit-explorer.ts:5`](../../devops-and-automation/testing/vendored/reg-suit/packages/reg-keygen-git-hash-plugin/src/commit-explorer.ts#L5) | Works out the baseline commit from git and stores images outside the repository. | For Storybook or page capture included, use lost-pixel/lost-pixel; for only a pixel comparison function, use microsoft/playwright. |
| Find edge cases and race conditions | **dubzzz/fast-check** [`packages/fast-check/src/arbitrary/_internals/implementations/SchedulerImplem.ts:38`](../../devops-and-automation/testing/vendored/fast-check/packages/fast-check/src/arbitrary/_internals/implementations/SchedulerImplem.ts#L38) | Generates inputs and async orderings, then shrinks a failure to a small case. | For realistic names and addresses rather than edge cases, use faker-js/faker; to check how good existing tests are, use stryker-mutator/stryker-js. |
| Unit test runner for a new TypeScript project | **vitest-dev/vitest** [`packages/mocker/src/node/hoistMocks.ts:113`](../../devops-and-automation/testing/vendored/vitest/packages/mocker/src/node/hoistMocks.ts#L113) | Built on Vite, with ES module mocks and polling assertions. | For an existing Jest codebase or no Vite, stay with jestjs/jest. |

## Every project

### dubzzz/fast-check

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/fast-check/) · [upstream](https://github.com/dubzzz/fast-check)

Generates random inputs, runs a property on them and, on failure, walks smaller inputs until it finds a minimal failing case. Also generates command sequences for stateful systems and can reorder promise resolution to expose races.

- **Race condition scheduler**: [`packages/fast-check/src/arbitrary/_internals/implementations/SchedulerImplem.ts:38`](../../devops-and-automation/testing/vendored/fast-check/packages/fast-check/src/arbitrary/_internals/implementations/SchedulerImplem.ts#L38) `SchedulerImplem`. Holds promises and releases them in a generated, replayable order. waitFor keeps releasing tasks scheduled later until your own promise settles, sequences keep internal order while others interleave, and it reports which task resolved when.
- **Command sequence generator and shrinker**: [`packages/fast-check/src/arbitrary/_internals/CommandsArbitrary.ts:17`](../../devops-and-automation/testing/vendored/fast-check/packages/fast-check/src/arbitrary/_internals/CommandsArbitrary.ts#L17) `CommandsArbitrary`. Shrinks by first dropping commands that never ran, always keeps the last one (it caused the failure), then shrinks each command. Records a replayPath so a failure can be repeated, and joins streams flat to avoid stack overflow.
- **Model versus real runner**: [`packages/fast-check/src/check/model/ModelRunner.ts:121`](../../devops-and-automation/testing/vendored/fast-check/packages/fast-check/src/check/model/ModelRunner.ts#L121) `asyncModelRun`. Runs each command against a simple model and the real system, skipping those whose check() is false. A scheduled variant adds random interleaving.
- **Integer shrinker**: [`packages/fast-check/src/arbitrary/_internals/helpers/ShrinkInteger.ts:13`](../../devops-and-automation/testing/vendored/fast-check/packages/fast-check/src/arbitrary/_internals/helpers/ShrinkInteger.ts#L13) `shrinkInteger`. Halves the distance to a target and carries the last passing value as context so the next round searches a smaller gap; handles overflow of the gap for very large numbers.
- Use it to: property-based tests in JavaScript; find race conditions in async code; model-based testing of a stateful API; shrink a failing input to a minimal case
- Change: Install fast-check as a dev dependency; call fc.scheduler, fc.commands and fc.asyncModelRun. Copy from the local examples/004-stateMachine/musicPlayer folder to see how a model and commands are laid out.
- Watch out: The code at this commit uses Iterator.from and iterator .map, so it needs a runtime with iterator helpers. Command generation ignores bias, so edge values are less likely there. A replayPath that does not match the real run throws.

### faker-js/faker

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/faker/) · [upstream](https://github.com/faker-js/faker)

Test data generator. Each value is a small function taking a core object (locale data, seeded randomizer, config); the Faker class wraps these in modules such as finance and phone.

- **Seedable random number generator**: [`src/internal/mersenne.ts:121`](../../devops-and-automation/testing/vendored/faker/src/internal/mersenne.ts#L121) `MersenneTwister19937`. One dependency-free file: Mersenne Twister with number or array seeds and 32-bit and 53-bit output. Same seed gives the same data, which Math.random cannot do.
- **IBAN generator**: [`src/modules/finance/iban.ts:45`](../../devops-and-automation/testing/vendored/faker/src/modules/finance/iban.ts#L45) `fakeFinanceIban`. Builds the country's exact field layout from a table of formats and computes the real mod-97 check digits, so the value passes a checksum validator.
- **Missing-locale guard**: [`src/internal/locale-proxy.ts:57`](../../devops-and-automation/testing/vendored/faker/src/internal/locale-proxy.ts#L57) `createLocaleProxy`. Wraps locale data in a read-only proxy that throws a clear error for missing entries and a different one for entries that do not apply (null), instead of silently returning undefined.
- **String from a regular expression**: [`src/modules/helpers/from-reg-exp.ts:196`](../../devops-and-automation/testing/vendored/faker/src/modules/helpers/from-reg-exp.ts#L196) `fakeHelpersFromRegExp`. Turns a simple pattern (classes, ranges, quantifiers, case-insensitive flag) into a matching random string; the VAT number generator is built on it.
- Use it to: generate fake test data in TypeScript; seed reproducible random data; generate test IBANs and card numbers; generate a string from a regex
- Copy with it: `src/modules/finance/_iban-lib.ts`; `src/core.ts`; `src/utils/mersenne.ts`; `src/utils/merge-locales.ts`
- Change: Install @faker-js/faker for normal use. To lift one part, mersenne.ts copies alone; iban.ts also needs _iban-lib.ts and the array-element, boolean and int helpers, which are not in the local copy.
- Watch out: The fakeXxx(core) functions are marked experimental and since 11.0.0, so the published version may not have them. IBAN bank codes and VAT check digits are random and can fail stricter validation. The regex helper works by text replacement, not a full regex parser, so groups and lookarounds should not be relied on. The random generator is not for security use.

### jestjs/jest

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/jest/) · [upstream](https://github.com/jestjs/jest)

Test runner split into small packages. The ones worth using alone are jest-worker (a process or thread pool with queueing and crash recovery), expect-utils (deep equality) and jest-changed-files (git, hg and sl changed-file lists).

- **Child process worker with crash recovery**: [`packages/jest-worker/src/workers/ChildProcessWorker.ts:58`](../../devops-and-automation/testing/vendored/jest/packages/jest-worker/src/workers/ChildProcessWorker.ts#L58) `ChildProcessWorker`. Re-forks a crashed child and re-sends its task up to a retry limit, spots out-of-memory from stderr text, restarts idle workers above a memory limit, escalates SIGTERM to SIGKILL, and rejects the pending call when the OS kills the process so callers never hang.
- **Task queue over workers**: [`packages/jest-worker/src/Farm.ts:24`](../../devops-and-automation/testing/vendored/jest/packages/jest-worker/src/Farm.ts#L24) `Farm`. Sticky routing by key so one worker can keep a warm cache, pluggable queue, round-robin or in-order choice, and closures arranged so finished task arguments can be garbage collected.
- **Deep equality**: [`packages/expect-utils/src/jasmineUtils.ts:36`](../../devops-and-automation/testing/vendored/jest/packages/expect-utils/src/jasmineUtils.ts#L36) `equals`. Handles circular references, NaN and -0, dates, regexes, URLs, blobs, DOM nodes, symbol keys, custom testers and asymmetric matchers such as expect.any.
- **Changed files from git**: [`packages/jest-changed-files/src/git.ts:13`](../../devops-and-automation/testing/vendored/jest/packages/jest-changed-files/src/git.ts#L13) `findChangedFilesUsingCommand`. Combines commits since the merge base, staged, modified and untracked files, and resolves them to absolute paths.
- Use it to: run CPU work in a pool of child processes; deep equality with readable rules; list files changed since a git branch; restart worker processes that leak memory
- Needs: merge-stream; supports-color; execa (jest-changed-files); jest-util; @ungap/structured-clone
- Change: Install the package you need (jest-worker, @jest/expect-utils, jest-changed-files) rather than copying. Pass jest-worker an absolute path to a compiled module.
- Watch out: Out-of-memory detection does not work when silent is false (the code warns). Error objects are compared by message only in equals, so different error classes match. git.ts splits plain output on newlines without -z, so unusual file names that git quotes will come out wrong, and results may contain duplicates.

### mswjs/msw

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/msw/) · [upstream](https://github.com/mswjs/msw)

Intercepts real requests, through a service worker in browsers and patched http, XHR, fetch and WebSocket in Node, and answers them from a list of handlers; unmatched requests go through with a warning.

- **Browser interception worker**: [`src/mockServiceWorker.js:281`](../../devops-and-automation/testing/vendored/msw/src/mockServiceWorker.js#L281) `handleRequest`. Survives the browser killing and restarting the worker by restoring active tabs from Cache Storage, unregisters itself when the last tab closes, does not hijack navigations from other tabs, and avoids cloning event streams so cancelling works.
- **Per-test handler isolation**: [`src/node/async-handlers-controller.ts:14`](../../devops-and-automation/testing/vendored/msw/src/node/async-handlers-controller.ts#L14) `AsyncHandlersController`. Uses AsyncLocalStorage so handlers added inside a boundary() affect only that async scope; concurrent tests in one process do not leak mocks into each other.
- **GraphQL request parser**: [`src/graphql/parse-graphql-request.ts:210`](../../devops-and-automation/testing/vendored/msw/src/graphql/parse-graphql-request.ts#L210) `parseGraphQLRequest`. Reads operations from GET, JSON POST and multipart uploads, puts uploaded files back at their variable paths, and clones the request so its body stays readable.
- **Server-sent events mock**: [`src/sse/sse.ts:67`](../../devops-and-automation/testing/vendored/msw/src/sse/sse.ts#L67) `sse`. Typed event sender that splits multi-line data into correct frames, supports id and retry, and can connect to the real server and forward its events.
- Use it to: mock API calls in Node tests; mock fetch in the browser with a service worker; isolate mock handlers between concurrent tests; mock server-sent events
- Copy with it: `src/node/setup-server.ts`; `src/utils`; `src/core/utils`
- Needs: @mswjs/interceptors; graphql; rettime
- Change: Install msw and generate the worker file with its CLI; the worker holds version and checksum placeholders filled at build time. Copy async-handlers-controller.ts only as a pattern for your own per-request state.
- Watch out: The local copy lacks src/core/handlers and src/core/experimental, which most local files import. Uses Promise.withResolvers and Set.difference, so older Node versions fail. sse() throws where EventSource is not defined. A once handler is marked used before its resolver finishes.

### pact-foundation/pact-js

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/pact-js/) · [upstream](https://github.com/pact-foundation/pact-js)

Runs consumer tests against a mock server that writes a contract file, then replays that contract against the real provider through a local proxy with state setup hooks.

- **Consumer test lifecycle**: [`src/v4/http/index.ts:40`](../../devops-and-automation/testing/vendored/pact-js/src/v4/http/index.ts#L40) `executeTest`. Starts the mock server, runs the test, then compares mismatches; when both fail it logs the mismatches and rethrows the test's own error, writes the contract only on success, and always cleans up.
- **Provider verification proxy**: [`src/dsl/verifier/proxy/proxy.ts:26`](../../devops-and-automation/testing/vendored/pact-js/src/dsl/verifier/proxy/proxy.ts#L26) `createProxy`. Express plus http-proxy in front of the provider on a random 127.0.0.1 port; carries request filters, the provider-state endpoint and message handlers, so the provider itself needs no test code.
- **Before/after hooks across retries**: [`src/dsl/verifier/proxy/hooks.ts:52`](../../devops-and-automation/testing/vendored/pact-js/src/dsl/verifier/proxy/hooks.ts#L52) `registerHooks`. Works out beforeEach and afterEach from state setup and teardown calls with one flag, so retried calls do not run a hook twice, and keeps hook errors to report at the end.
- Use it to: contract tests between a client and an API; verify a provider against published contracts; proxy that adds auth headers during verification; contract tests for queue messages
- Copy with it: `src/dsl/verifier/verifier.ts`
- Needs: @pact-foundation/pact-core; express; http-proxy
- Change: Install the npm package; matching and replay are done by the native library in pact-core. The proxy and hooks files are the parts worth copying as a pattern.
- Watch out: A provider state with no matching handler only logs a warning and carries on. Needs a native binary for your platform. The trace log prints most verifier options, which can include a broker token. The local copy lacks the v3, dsl and v4/http code.

### stoplightio/prism

**Reuse as is** · `Apache-2.0` · [local copy](../../devops-and-automation/testing/vendored/prism/) · [upstream](https://github.com/stoplightio/prism)

Serves a mock API from an OpenAPI description: routes the request, validates it, picks the right response and returns an example or generated body.

- **Mock response flow**: [`packages/http/src/mocker/index.ts:56`](../../devops-and-automation/testing/vendored/prism/packages/http/src/mocker/index.ts#L56) `mock`. Invalid requests get the spec's own 401, 415, 422 or 400 response, or a generated problem+json one; valid ones get a static example or a generated body, with response headers and callbacks.
- **Response choice**: [`packages/http/src/mocker/negotiator/NegotiatorHelpers.ts:320`](../../devops-and-automation/testing/vendored/prism/packages/http/src/mocker/negotiator/NegotiatorHelpers.ts#L320) `negotiateOptionsForInvalidRequest`. Encodes the awkward rules: lowest 2xx, then default, then first response; 406 when the accept type is not offered; empty body for HEAD and 204.
- **OpenAPI router**: [`packages/http/src/router/index.ts:174`](../../devops-and-automation/testing/vendored/prism/packages/http/src/router/index.ts#L174) `disambiguateMatches`. Prefers exact paths and servers over templated ones, and tells apart no path, no method and no server so callers can give a precise error.
- **Body validator**: [`packages/http/src/validator/validators/body.ts:165`](../../devops-and-automation/testing/vendored/prism/packages/http/src/validator/validators/body.ts#L165) `deserializeAndValidate`. Validates JSON, url-encoded and multipart bodies, including array and object encoding styles; ignores readOnly fields on input and writeOnly on output, and caches merged allOf schemas.
- Use it to: mock API from an OpenAPI file; validate requests against an OpenAPI spec; fake JSON data from a schema; match a URL to an OpenAPI path
- Copy with it: `packages/http/src`; `packages/core/src`
- Needs: fp-ts; @stoplight/types; json-schema-faker; @faker-js/faker; lodash; type-is
- Change: Run the CLI, or import the http package for in-process validation. Copying single files means bringing fp-ts and Stoplight's own operation types; input is their parsed format, not raw OpenAPI.
- Watch out: Path templates are matched without anchors, so /{id}.json also accepts x.jsonfoo. Repeated url-encoded keys keep only the last value. A schema whose allOf parts conflict is used unmerged with no error. The mocker changes config.mediaTypes while it works. A seed set for generated data stays on the shared generator.

### testcontainers/testcontainers-node

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/testcontainers-node/) · [upstream](https://github.com/testcontainers/testcontainers-node)

Starts Docker containers from test code, waits until they are ready, gives you the mapped host and port, and removes them even if the test process dies.

- **Container start and reuse**: [`packages/testcontainers/src/generic-container/generic-container.ts:46`](../../devops-and-automation/testing/vendored/testcontainers-node/packages/testcontainers/src/generic-container/generic-container.ts#L46) `GenericContainer`. Pull, create, network, file copy, start and wait in order, with hooks for subclasses; reuse finds a container by a hash of its settings and takes a lock so parallel calls do not start two.
- **Cleanup that survives crashes**: [`packages/testcontainers/src/reaper/reaper.ts:37`](../../devops-and-automation/testing/vendored/testcontainers-node/packages/testcontainers/src/reaper/reaper.ts#L37) `getReaper`. Test workers share one Ryuk container, found by label under a file lock; it is told the session label over an open socket, which is unref'd so it does not hold the process open.
- **Port readiness check**: [`packages/testcontainers/src/wait-strategies/utils/port-check.ts:40`](../../devops-and-automation/testing/vendored/testcontainers-node/packages/testcontainers/src/wait-strategies/utils/port-check.ts#L40) `InternalPortCheck`. Checks the port from inside the container three ways (/proc/net/tcp, nc, bash), because a mapped port can accept connections before the service listens; warns once on images with no shell.
- **Postgres snapshot and restore**: [`packages/modules/postgresql/src/postgresql-container.ts:225`](../../devops-and-automation/testing/vendored/testcontainers-node/packages/modules/postgresql/src/postgresql-container.ts#L225) `restoreSnapshot`. Copies the migrated database to a template once, then recreates it from that template between tests instead of running migrations again.
- Use it to: real database in integration tests; reset Postgres between tests; start Docker containers from Node; wait until a container is ready; clean up containers after a crash
- Copy with it: `packages/testcontainers/src/common`; `packages/testcontainers/src/wait-strategies`; `packages/testcontainers/src/container-runtime`
- Needs: dockerode; proper-lockfile; async-lock; tar-stream; ssh2; byline
- Change: Install testcontainers and the module for your database. The snapshot SQL can be copied alone for any Postgres you control.
- Watch out: Needs a working Docker or compatible runtime, and Node 22.22 or newer. The reaper mounts the Docker socket, which some CI systems forbid; disabling it means crashed runs leave containers. Restoring a snapshot drops the database by force, so open connections break, and it refuses a database named postgres. Snapshot names go into SQL unescaped. The local copy lacks nearly all source.

### testing-library/dom-testing-library

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/dom-testing-library/) · [upstream](https://github.com/testing-library/dom-testing-library)

DOM query library for tests. Finds elements by role, label, text and similar, and retries assertions with a timer plus a MutationObserver until they pass or time out.

- **Retry until an assertion passes**: [`src/wait-for.js:18`](../../devops-and-automation/testing/vendored/dom-testing-library/src/wait-for.js#L18) `waitFor`. Checks on every DOM mutation as well as every 50 ms, never overlaps a pending async callback, advances Jest fake timers itself, rejects if timers are switched midway, and reports the last real failure instead of a plain timeout.
- **Query by ARIA role**: [`src/queries/role.ts:42`](../../devops-and-automation/testing/vendored/dom-testing-library/src/queries/role.ts#L42) `queryAllByRole`. Handles explicit and implicit roles, throws if you filter on a state the role does not support, matches the computed accessible name and description, and caches hidden-subtree checks because they are slow.
- **Accessibility visibility and implicit roles**: [`src/role-helpers.js:46`](../../devops-and-automation/testing/vendored/dom-testing-library/src/role-helpers.js#L46) `isInaccessible`. Checks visibility on the element itself but hidden, aria-hidden and display:none on every ancestor. The same file maps tags to roles, most specific selector first.
- **Better selector suggestion**: [`src/suggestions.js:76`](../../devops-and-automation/testing/vendored/dom-testing-library/src/suggestions.js#L76) `getSuggestedQuery`. Tries role and name first, then label, placeholder, text, value, alt, title and test id, and warns when the element is hidden from assistive tools. Useful for test recorders.
- Use it to: wait for async UI in tests; find elements by accessible role and name; check whether an element is hidden from screen readers; suggest a better test selector
- Copy with it: `src/helpers.ts`; `src/config.ts`; `src/matches.ts`; `src/label-helpers.ts`; `src/query-helpers.ts`; `src/get-node-text.ts`; `src/pretty-dom.js`
- Needs: aria-query; dom-accessibility-api; pretty-format; lz-string
- Change: Install @testing-library/dom, or a framework wrapper built on it. When lifting only waitFor, replace getConfig and the error helpers with your own and keep the stack-trace capture in the wrapper.
- Watch out: ByRole applies only the first state filter: passing selected and checked together ignores checked, because the filter returns early. Fake-timer support detects only a global jest object. getSuggestedQuery uses the global document for labels, so it is wrong inside another window. The accessible-name package is pinned to the old 0.5 line.

### tsenart/vegeta

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/vegeta/) · [upstream](https://github.com/tsenart/vegeta)

Go load-test library plus CLI. A pacer decides when the next request is due, a growing pool of workers sends it, and each result goes to a channel that can be fed into metrics, histograms, encoders or plots.

- **Constant-rate attack loop**: [`lib/attack.go:446`](../../devops-and-automation/testing/vendored/vegeta/lib/attack.go#L446) `Attack`. The send rate does not depend on how fast the server answers: when all workers are busy it starts another one up to maxWorkers instead of waiting, so a slow server does not quietly lower the load.
- **Rate schedules**: [`lib/pacer.go:140`](../../devops-and-automation/testing/vendored/vegeta/lib/pacer.go#L140) `SinePacer`. Tracks expected hits against sent hits rather than sleeping a fixed gap, so it catches up after a delay. The sine version integrates the rate curve and refines the next wait in up to five steps; ConstantPacer and LinearPacer share the same small interface and guard against overflow.
- **Streaming result metrics**: [`lib/metrics.go:12`](../../devops-and-automation/testing/vendored/vegeta/lib/metrics.go#L12) `Metrics`. Keeps percentiles in a t-digest instead of storing every latency, and separates send rate from successful throughput, which also counts the time waiting for the last answers.
- **Chart downsampling (LTTB)**: [`lib/lttb/lttb.go:20`](../../devops-and-automation/testing/vendored/vegeta/lib/lttb/lttb.go#L20) `Downsample`. Reads points through an iterator bucket by bucket, so long series need not be in memory, and always keeps the first and last point.
- Use it to: load test an HTTP API from Go; send requests at a constant rate; ramp or sine-wave traffic; compute latency percentiles from a stream; downsample time series for a chart
- Copy with it: `lib/results.go`; `lib/targets.go`; `lib/histogram.go`; `lib/reporters.go`
- Needs: golang.org/x/net/http2; github.com/rs/dnscache; github.com/influxdata/tdigest
- Change: Import github.com/tsenart/vegeta/v12/lib. Set MaxWorkers, because the default is unlimited. Set MaxBody if responses are large: every body is otherwise read fully into the result. Create a new Attacker for each run.
- Watch out: An Attacker is single use: Attack calls Stop at the end, which closes its stop channel, so a second Attack can end at once. ConnectTo rotates addresses with an unlocked counter shared by all dials (data race). Options such as Connections and Timeout type-assert *http.Transport, so using some of them after H2C panics. Every request gets an X-Vegeta-Seq header. A failing target source stops the whole run. Error texts are kept once each, but a server that returns unique errors can grow that list.

### vitest-dev/vitest

**Reuse as is** · `MIT` · [local copy](../../devops-and-automation/testing/examples/vitest-examples/) · [core code](../../devops-and-automation/testing/vendored/vitest/) · [upstream](https://github.com/vitest-dev/vitest)

Test runner built on Vite with a Jest-like API: module mocks, snapshots, polling assertions and parallel workers.

- **ES module mock hoisting**: [`packages/mocker/src/node/hoistMocks.ts:113`](../../devops-and-automation/testing/vendored/vitest/packages/mocker/src/node/hoistMocks.ts#L113) `hoistMocks`. Moves mock calls above imports and turns static imports into awaited dynamic ones, keeping source positions; skips files with no mock call and reports nested or exported mocks with their location.
- **Retrying assertion**: [`packages/vitest/src/integrations/chai/poll.ts:62`](../../devops-and-automation/testing/vendored/vitest/packages/vitest/src/integrations/chai/poll.ts#L62) `createExpectPoll`. Retries function and matcher until they pass or time out, passes an abort signal, keeps the last real error with the caller's stack, advances fake timers, and fails the test if you forgot to await.
- **Inline snapshot writer**: [`packages/snapshot/src/port/inlineSnapshot.ts:19`](../../devops-and-automation/testing/vendored/vitest/packages/snapshot/src/port/inlineSnapshot.ts#L19) `saveInlineSnapshots`. Edits the test source at the call position with magic-string, so all other code stays untouched; handles indentation, escaping and calls that also pass an object shape.
- Use it to: unit tests for a Vite or TypeScript project; mock ES modules; retry an assertion until it passes; write snapshots into source files; move code to the top of a file safely
- Copy with it: `packages/mocker/src/node/esmWalker.ts`; `packages/snapshot/src/port/utils.ts`
- Needs: magic-string; acorn-walk; @jridgewell/trace-mapping; pathe; chai
- Change: Install vitest. hoistMocks.ts with esmWalker.ts can be reused in another build tool: method and object names are options and you pass the parser. poll.ts is tied to the runner; copy its loop only.
- Watch out: The local copy is the examples folder with no runner code. hoistMocks prints a parse error and returns nothing instead of throwing. The inline snapshot writer finds calls with regular expressions and counts braces without skipping strings, so a brace inside a string in the object shape can confuse it.

### apache/jmeter

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/testing/vendored/jmeter/) · [upstream](https://github.com/apache/jmeter)

Java load testing tool with a desktop editor and command line. Test plans combine thread groups, requests, timers and checks.

- **Exact number of random arrivals**: [`src/components/src/main/java/org/apache/jmeter/timers/poissonarrivals/ConstantPoissonProcessGenerator.java:73`](../../devops-and-automation/testing/vendored/jmeter/src/components/src/main/java/org/apache/jmeter/timers/poissonarrivals/ConstantPoissonProcessGenerator.java#L73) `generateNext`. Places the required number of events at random points in the period and sorts them, so traffic looks natural yet the total is exact. A seed makes a run repeatable.
- **Rate schedule to start times**: [`src/core/src/main/kotlin/org/apache/jmeter/threads/openmodel/ThreadScheduleProcessGenerator.kt:29`](../../devops-and-automation/testing/vendored/jmeter/src/core/src/main/kotlin/org/apache/jmeter/threads/openmodel/ThreadScheduleProcessGenerator.kt#L29) `ThreadScheduleProcessGenerator`. Turns steps such as rate, ramp and pause into a lazy series of start times, evenly spaced or random.
- **Start work on schedule, not when a worker is free**: [`src/core/src/main/kotlin/org/apache/jmeter/threads/openmodel/OpenModelThreadGroup.kt:121`](../../devops-and-automation/testing/vendored/jmeter/src/core/src/main/kotlin/org/apache/jmeter/threads/openmodel/OpenModelThreadGroup.kt#L121) `ThreadsStarter`. New users arrive even when the server is slow, so slow answers do not hide the load problem. Stops leftovers at the end and suggests a final pause to let them finish.
- Use it to: load test with a planned arrival rate; generate random but exact request timings; ramp traffic up and down
- Copy with it: `src/core/src/main/kotlin/org/apache/jmeter/threads/openmodel/PoissonArrivalsRamp.kt`; `src/core/src/main/kotlin/org/apache/jmeter/threads/openmodel/EvenArrivalsRamp.kt`; `src/core/src/main/kotlin/org/apache/jmeter/threads/openmodel/scheduleParser.kt`; `src/core/src/main/kotlin/org/apache/jmeter/threads/openmodel/scheduleTokenizer.kt`; `src/components/src/main/java/org/apache/jmeter/timers/poissonarrivals/PreciseThroughputTimer.java`
- Needs: Java; Kotlin for the open model files
- Change: Run JMeter as a tool. For your own load generator, take the timing files; they need little more than the JDK once logging is replaced. For plain HTTP load from code, vegeta is much smaller.
- Watch out: The open model group is marked experimental and uses an unlimited thread pool, so a stalled server can exhaust memory. The random generator keeps a whole period in memory, and if the rate changes it drops the rest of the period and continues from the period's end. The thread group cannot be separated from the JMeter engine. The local copy has the launcher, examples and report files, not the engine.

### cypress-io/cypress

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/cypress/) · [upstream](https://github.com/cypress-io/cypress)

Browser test runner. The driver retries commands until an element is attached, visible, enabled, still and uncovered; the network layer matches requests to intercept rules; the server reads CI environment variables to fill in commit data.

- **CI provider and commit detection**: [`packages/server/lib/util/ci_provider.ts:800`](../../devops-and-automation/testing/vendored/cypress/packages/server/lib/util/ci_provider.ts#L800) `commitDefaults`. Fills only the commit fields git could not supply, for about 30 CI systems. Handles PR builds where the obvious branch variable is the target branch, strips origin/ on Jenkins, and checks specific providers (Amplify, Harness) before the generic ones they imitate (CodeBuild, Drone).
- **Clickability check**: [`packages/driver/src/cy/actionability.ts:442`](../../devops-and-automation/testing/vendored/cypress/packages/driver/src/cy/actionability.ts#L442) `verify`. Compares two position samples to detect animation, turns off smooth scrolling while scrolling into view, and nudges every scroll container to get the target out from under fixed or sticky headers. A single elementFromPoint check misses all of these.
- **HTTP route matcher**: [`packages/network-interception/lib/core/route-matching.ts:30`](../../devops-and-automation/testing/vendored/cypress/packages/network-interception/lib/core/route-matching.ts#L30) `doesRouteMatch`. Matches exact, glob or RegExp on URL, path, headers, query and decoded basic auth. Resets lastIndex so a /g regex does not skip every second request, and keeps colons in passwords.
- Use it to: check an element is really clickable before clicking; match intercepted HTTP requests against a route; detect which CI provider is running; read commit and branch from CI environment variables
- Copy with it: `packages/network-interception/lib/core/matcher-fields.ts`
- Needs: lodash; minimatch; ci-info; debug; jquery (actionability only)
- Change: ci_provider.ts lifts out nearly alone: remove the cypress debug name and the user-supplied Cypress parameters. The route matcher needs only its matcher-fields helper and types. actionability.ts is tied to the Cypress global, cy.state and the $dom and $errUtils helpers, so treat it as a checklist to port.
- Watch out: The TypeScript is loose (many untyped or any values). ci_provider reads process.env at call time and does not validate it. Google Cloud is detected from project variables that are also set outside CI. The route matcher uses the deprecated url.parse.

### google/oss-fuzz

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/testing/vendored/oss-fuzz/) · [upstream](https://github.com/google/oss-fuzz)

Build files and tools for fuzzing open source projects continuously, including a CI runner that fuzzes each pull request for a short time.

- **Report only new, repeatable crashes**: [`infra/cifuzz/fuzz_target.py:333`](../../devops-and-automation/testing/vendored/oss-fuzz/infra/cifuzz/fuzz_target.py#L333) `is_crash_reportable`. Replays the crash on the new build, then on the last good build, and reports it only if the old build does not crash. Skips timeouts and memory limits unless enabled, and reports the crash if there is no old build to compare.
- **Pick tests by changed files**: [`infra/cifuzz/affected_fuzz_targets.py:78`](../../devops-and-automation/testing/vendored/oss-fuzz/infra/cifuzz/affected_fuzz_targets.py#L78) `is_fuzz_target_affected`. Compares changed files with the files each target covered last time. Anything without coverage data counts as affected, and if nothing matches it keeps every target. The idea works for any slow test suite.
- **Check that a fuzzer build is usable**: [`infra/base-images/base-runner/bad_build_check:67`](https://github.com/google/oss-fuzz/blob/1e3c30e4c7e1bc560bb2d65e151d63f647f764d4/infra/base-images/base-runner/bad_build_check#L67) (upstream) `check_engine`. Catches builds that would waste fuzzing time: no coverage instrumentation, a crash at start, or the wrong sanitizer.
- Use it to: fuzz pull requests in CI; report only crashes a change introduced; run only the fuzz tests a change affects; check a fuzzer was built correctly
- Copy with it: `infra/cifuzz/get_coverage.py`; `infra/cifuzz/clusterfuzz_deployment.py`; `infra/cifuzz/config_utils.py`; `infra/base-images/base-runner/run_fuzzer`
- Needs: Python; Docker; clusterfuzz; libFuzzer, AFL, honggfuzz or Centipede
- Change: Open source projects can use the CIFuzz action as it is. For private code, keep the crash decision and affected-target logic and replace the ClusterFuzz storage calls with your own store for builds and coverage.
- Watch out: Only the first crash of a run is examined. remove_unaffected_fuzz_targets deletes the unneeded binaries, so give it a copy. Changed paths must match the coverage paths exactly. The local copy has project build files and the chronos tools, not the CI runner or base image scripts.

### GoogleChrome/lighthouse

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/testing/vendored/lighthouse/) · [upstream](https://github.com/GoogleChrome/lighthouse)

Collects data from Chrome over DevTools, then runs audits on that saved data and combines them into weighted category scores. Collecting and auditing can be done separately from files on disk.

- **Decide when a page has finished loading**: [`core/gather/driver/wait-for-condition.js:542`](../../devops-and-automation/testing/vendored/lighthouse/core/gather/driver/wait-for-condition.js#L542) `waitForFullyLoaded`. Combines first paint, load event, network quiet (at most two requests), critical-request quiet and CPU quiet, each with cancel and listener clean-up, under one maximum time. Detects a hung page with a 1-second ping and stops its JavaScript.
- **Audit runner that survives failed inputs**: [`core/runner.js:373`](../../devops-and-automation/testing/vendored/lighthouse/core/runner.js#L373) `_runAudit`. A missing or failed input turns only the audits that need it into error results. Each audit sees only the inputs it declared, and the runner refuses to audit with settings that differ from those used when collecting.
- **Cached derived data**: [`core/computed/computed-artifact.js:23`](../../devops-and-automation/testing/vendored/lighthouse/core/computed/computed-artifact.js#L23) `makeComputedArtifact`. Stores the promise, not the result, so parallel callers share one calculation, and compares inputs by value after picking only the declared keys.
- **Median run picker**: [`core/lib/median-run.js:53`](../../devops-and-automation/testing/vendored/lighthouse/core/lib/median-run.js#L53) `computeMedianRun`. Chooses the real run closest to the median of both first paint and interactive time, instead of averaging numbers from different runs.
- Use it to: wait until a page is fully loaded in Chrome; audit page performance in CI; pick the median of several Lighthouse runs; build a rule-based audit runner; weighted score from many checks
- Copy with it: `core/scoring.js`; `core/lib/arbitrary-equality-map.js`; `core/gather/driver/execution-context.js`; `core/gather/driver/network-monitor.js`; `core/lib/lh-error.js`; `shared/statistics.js`
- Needs: puppeteer-core; chrome-launcher; axe-core; devtools-protocol; @paulirish/trace_engine; node >=22.19
- Change: Use the npm package for audits. When lifting the load waiter, replace the Lighthouse session, error and logger classes with your own; the individual wait functions only need an event emitter.
- Watch out: The local copy has audit orchestration and config but almost no gathering code. waitForLoadEvent's cancel does not settle its promise, so never await a cancelled one alone. The median picker treats a value of exactly 0 as missing and throws. Any null audit score with weight makes the whole category score null.

### locustio/locust

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/examples/locust-examples/) · [core code](../../devops-and-automation/testing/vendored/locust/) · [upstream](https://github.com/locustio/locust)

Python load generator on gevent. A master works out how many users of each type every worker should run, workers send statistics back, and a requests-based client reports each call.

- **Weighted user distribution over workers**: [`locust/dispatch.py:47`](../../devops-and-automation/testing/vendored/locust/locust/dispatch.py#L47) `UsersDispatcher`. Interleaves user types so the mix is close to the weights at every moment, fills fixed-count types first, spreads over hosts before filling one, supports spawn rates below one per second, and recalculates the plan when a worker joins or leaves.
- **Mergeable response time histogram**: [`locust/stats.py:124`](../../devops-and-automation/testing/vendored/locust/locust/stats.py#L124) `bucket_response_time`. Rounds times to about two significant digits so each entry has roughly 310 keys at most. Workers' counts can be added up and exact bucket percentiles computed, which averaging percentiles cannot do. Older snapshots are subtracted to get the current window.
- **Response as a pass/fail block**: [`locust/clients.py:336`](../../devops-and-automation/testing/vendored/locust/locust/clients.py#L336) `ResponseContextManager`. Lets a test decide success from the body, reports the call once, turns connection errors into a status 0 response rather than an exception, and refuses a with-block when manual reporting was not asked for.
- Use it to: spread weighted virtual users over workers; ramp users up and down at a set rate; merge latency percentiles from many machines; mark an HTTP response as failed by its content; write a Python load test
- Copy with it: `locust/runners.py`; `locust/env.py`; `locust/event.py`; `locust/user/users.py`; `locust/user/wait_time.py`
- Needs: gevent; requests; pyzmq; msgpack; flask; geventhttpclient
- Change: Install locust for load tests and start from the local examples. To reuse the dispatcher elsewhere, replace gevent.sleep and pass worker objects with an id and user classes with weight and fixed_count.
- Watch out: The local copy is only the examples folder; all of the tool's core is upstream. The dispatcher groups hosts by the text before the first underscore in the worker id, so host names containing underscores are grouped wrongly. Rebalancing recalculates every user, which the code itself calls slow above 50,000. Percentiles above 100 ms are rounded.

### lost-pixel/lost-pixel

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/lost-pixel/) · [upstream](https://github.com/lost-pixel/lost-pixel)

Collects Storybook, Ladle, Histoire or page URLs, takes Playwright screenshots of each, compares them with baseline PNGs using pixelmatch or odiff, and exits non-zero or updates baselines.

- **Storybook story collector**: [`src/crawler/storybook.ts:95`](../../devops-and-automation/testing/vendored/lost-pixel/src/crawler/storybook.ts#L95) `collectStoriesViaWindowApi`. Opens iframe.html and reads stories through Storybook's own preview API, handling version 8 (ready), 7 (cacheAllCSFFiles) and 6.4 and older (raw); returns parameters with depth limits so they can cross from page to Node.
- **Network settle wait**: [`src/shots/utils.ts:15`](../../devops-and-automation/testing/vendored/lost-pixel/src/shots/utils.ts#L15) `waitForNetworkRequests`. Resolves after a quiet period, or early if no request ever starts, ignores chosen URLs such as hot reload, and logs the URLs still pending on timeout.
- **Stable screenshot loop**: [`src/shots/shots.ts:14`](../../devops-and-automation/testing/vendored/lost-pixel/src/shots/shots.ts#L14) `takeScreenShot`. Repeats the screenshot until two in a row have the same hash or retries run out, with animations off, masks by selector and the viewport grown to the full page.
- Use it to: visual regression tests for Storybook; take stable screenshots with Playwright; wait for network idle before a screenshot; compare screenshots against a baseline in CI
- Copy with it: `src/config.ts`; `src/utils.ts`; `src/log.ts`; `src/types.ts`; `src/crawler/utils.ts`
- Needs: playwright-core; pixelmatch; pngjs; odiff-bin; async
- Change: Replace the global config import with function arguments; that is the main tie between files. Drop the PostHog telemetry and the platform API upload.
- Watch out: Telemetry is sent to PostHog unless LOST_PIXEL_DISABLE_TELEMETRY=1. compareImagesViaPixelmatch reports a match even when pixels differ if no difference path is passed. A page that fails to load is only logged, and the screenshot is still taken. If the shot never settles, the last one is used and counted as success. The local copy cannot run: the compare and shots folders are absent.

### microsoft/playwright

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/automation/vendored/playwright/) · [upstream](https://github.com/microsoft/playwright)

Browser automation for Chromium, Firefox and WebKit. A Node server drives the browser, and an injected script does waiting, hit testing and selector work inside the page.

- **Process launcher with clean shutdown**: [`packages/utils/processLauncher.ts:135`](../../devops-and-automation/automation/vendored/playwright/packages/utils/processLauncher.ts#L135) `launchProcess`. Kills the whole process tree on Windows (taskkill /T) and Unix (process group), closes gracefully first, force kills on a second Ctrl+C or parent exit, and removes temporary folders in every path.
- **Selector generator**: [`packages/injected/src/selectorGenerator.ts:78`](../../devops-and-automation/automation/vendored/playwright/packages/injected/src/selectorGenerator.ts#L78) `generateSelector`. Scores candidates so test ids and role plus name win over CSS ids and tags, skips ids that look like GUIDs, checks each candidate matches uniquely, and tries parent scoping before falling back to nth.
- **Hit target check**: [`packages/injected/src/injectedScript.ts:1168`](../../devops-and-automation/automation/vendored/playwright/packages/injected/src/injectedScript.ts#L1168) `expectHitTarget`. Walks every shadow root from document to target, including closed ones, works around Chromium and WebKit elementsFromPoint bugs, and names the element that covers the target.
- **Image comparison**: [`packages/utils/comparators.ts:34`](../../devops-and-automation/automation/vendored/playwright/packages/utils/comparators.ts#L34) `getComparator`. PNG, JPEG and WebP; skips decoding when bytes are equal, pads images of different size so a diff is still produced, and accepts a pixel count, a ratio or both (the stricter wins).
- Use it to: launch and reliably kill a child process tree; generate a robust selector for a clicked element; compare two screenshots with a tolerance; check a click will hit the intended element
- Copy with it: `packages/utils/fileUtils.ts`; `packages/utils/env.ts`; `packages/utils/debug.ts`
- Needs: jpeg-js; pngjs; diff; colors
- Change: For browser tests install @playwright/test. processLauncher.ts lifts out easily: supply removeFolders and drop the isUnderTest branch. comparators.ts needs its pixelmatch, image_tools, webp and imageUtils files. The selector generator needs the injected script's query engine, so use it through Playwright unless you port that too.
- Watch out: Images of different size always fail, whatever tolerance is set. spawnAsync returns code 0 together with an error when spawning fails, so check error first. killProcessTree on Unix signals only the given pid, not the group.

### mochajs/mocha

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/mocha/) · [upstream](https://github.com/mochajs/mocha)

Node and browser test runner. Runs hooks and tests one by one with callback, promise or sync support, or runs each file in a worker and replays the buffered events in the main process.

- **Run one sync, callback or promise function safely**: [`lib/runnable.js:25`](../../devops-and-automation/testing/vendored/mocha/lib/runnable.js#L25) `Runnable`. Reports a second done() call, a non-Error value, an empty rejection and use of both callback and promise as separate clear errors, ignores late results after a timeout, and also fails a sync test that ran past its limit.
- **Parallel file runner**: [`lib/nodejs/parallel-buffered-runner.js:87`](../../devops-and-automation/testing/vendored/mocha/lib/nodejs/parallel-buffered-runner.js#L87) `ParallelBufferedRunner`. Uses an explicit state table for run, bail and abort, waits for every file with allSettled, tells an intended pool shutdown from a crash, and kills workers before passing Ctrl+C on.
- **Watch mode with rerun**: [`lib/cli/watch-run.js:310`](../../devops-and-automation/testing/vendored/mocha/lib/cli/watch-run.js#L310) `createPathMatcher`. Splits globs into real base folders to watch, caches match results up to 10,000 paths, aborts the running tests and queues just one rerun when files change, and keeps global setup across runs.
- Use it to: run callback or promise functions with a timeout; run test files in a worker pool; watch files and rerun tests; send Error objects between worker processes
- Copy with it: `lib/errors.js`; `lib/utils.cjs`; `lib/nodejs/buffered-worker-pool.js`; `lib/nodejs/serializer.js`; `lib/nodejs/worker-core.js`; `lib/runner.js`
- Needs: workerpool; serialize-javascript; chokidar; glob; minimatch; debug
- Change: Use the mocha package for tests. For your own job runner, lift the run() logic of Runnable and drop the context and pending parts. The path filter and matcher in watch-run.js are nearly standalone but not exported.
- Watch out: The worker serializer remembers visited values by property name only, so a second nested object under a repeated name is not processed, and it numbers array items after filtering, so the wrong item can be handled in mixed arrays. Watch mode mixes require of CommonJS files with ES modules and clears the require cache, so ES module changes need the parallel path. The timeout only stops waiting; it cannot stop the test code itself.

### mock-server/mockserver-monorepo

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/testing/vendored/mockserver-monorepo/) · [upstream](https://github.com/mock-server/mockserver-monorepo)

Java mock server and proxy built on Netty. It compares requests with stored expectations, answers or forwards them, and records traffic for checks.

- **Allow and deny list for outgoing targets**: [`mockserver/mockserver-core/src/main/java/org/mockserver/proxyconfiguration/ForwardTargetHostPolicy.java:25`](../../devops-and-automation/testing/vendored/mockserver-monorepo/mockserver/mockserver-core/src/main/java/org/mockserver/proxyconfiguration/ForwardTargetHostPolicy.java#L25) `ForwardTargetHostPolicy`. Useful against server-side request forgery: checks both the name and the resolved address, understands IPv4 hidden inside IPv6, treats 0.0.0.0 and all of 127.x as this machine, handles CIDR and wildcard names, and blocks everything if the list cannot be parsed.
- **Time limit for user-supplied regex**: [`mockserver/mockserver-core/src/main/java/org/mockserver/matchers/MatchingTimeoutExecutor.java:52`](../../devops-and-automation/testing/vendored/mockserver-monorepo/mockserver/mockserver-core/src/main/java/org/mockserver/matchers/MatchingTimeoutExecutor.java#L52) `MatchingTimeoutExecutor`. Runs a match in a limited thread pool and counts a timeout as no match, skips the pool for patterns judged safe, and clears leftover interrupt flags so one timeout does not break the next match.
- **Partial JSON match**: [`mockserver/mockserver-core/src/main/java/org/mockserver/matchers/JsonStringMatcher.java:32`](../../devops-and-automation/testing/vendored/mockserver-monorepo/mockserver/mockserver-core/src/main/java/org/mockserver/matchers/JsonStringMatcher.java#L32) `JsonStringMatcher`. Can ignore extra fields and array order, supports custom placeholders, quickly rejects bodies missing a required field, and otherwise reports what differed.
- Use it to: mock an HTTP API in tests; block forwarding to internal addresses; stop a slow regex from hanging a server; match JSON bodies partly
- Copy with it: `mockserver/mockserver-core/src/main/java/org/mockserver/proxyconfiguration/EmbeddedIpv4.java`; `mockserver/mockserver-core/src/main/java/org/mockserver/proxyconfiguration/ForwardTargetBlockedException.java`; `mockserver/mockserver-core/src/main/java/org/mockserver/matchers/RegexComplexityClassifier.java`
- Needs: netty; json-unit; jackson; guava
- Change: Run the Docker image or jar for tests. The host policy is nearly standalone: replace Netty's NetUtil and make check() public. Call it with the exact address you then connect to, or a DNS change can slip past it.
- Watch out: The regex time limit only stops waiting: standard Java matching does not react to interrupts, and no interruptible input was found in RegexStringMatcher, so a bad pattern can keep its thread busy. When the pool is full the match runs without a limit. HttpState.java is about 600 KB, so the server core is hard to lift. The local copy contains docs, Docker files, charts and examples, not the server source.

### pytest-dev/pytest

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/pytest/) · [upstream](https://github.com/pytest-dev/pytest)

Python test framework. The parts read here rewrite plain assert statements through an import hook, compile the -m/-k filter expressions, format failing values and undo test patches.

- **Safe boolean filter language**: [`src/_pytest/mark/expression.py:182`](../../devops-and-automation/testing/vendored/pytest/src/_pytest/mark/expression.py#L182) `Expression`. Own tokenizer and recursive-descent parser build a small syntax tree, so user input never reaches Python's parser. Names get a prefix so keywords are allowed, builtins are removed, errors give the column, and you supply the match function.
- **Import hook with a safe bytecode cache**: [`src/_pytest/assertion/rewrite.py:74`](../../devops-and-automation/testing/vendored/pytest/src/_pytest/assertion/rewrite.py#L74) `AssertionRewritingHook`. Checks the cache against a hash of the source, writes to a per-process file and swaps it in atomically so parallel runs do not corrupt it, handles read-only folders, and skips unrelated modules early for speed.
- **Crash-proof object printing**: [`src/_pytest/_io/saferepr.py:124`](../../devops-and-automation/testing/vendored/pytest/src/_pytest/_io/saferepr.py#L124) `saferepr`. Survives a __repr__ that raises, even when printing that error also fails, limits length by cutting the middle, keeps dict order, and still lets Ctrl+C through. Uses only the standard library.
- **Patch and undo helper**: [`src/_pytest/monkeypatch.py:37`](../../devops-and-automation/testing/vendored/pytest/src/_pytest/monkeypatch.py#L37) `MonkeyPatch`. Restores in reverse order and saves the raw class or instance dictionary entry, so staticmethods and inherited attributes are put back as they were. Also covers environment, dict items, sys.path and the working folder.
- Use it to: safely parse a small and/or/not filter expression; patch objects and environment variables in tests and undo them; print any Python object without crashing; rewrite Python code at import time
- Copy with it: `src/_pytest/assertion/util.py`
- Needs: pluggy; iniconfig; packaging; pygments
- Change: saferepr.py can be copied alone. expression.py is almost standalone: change the file name in errors and the message text. MonkeyPatch can be used directly with pytest.MonkeyPatch.context().
- Watch out: The filter language allows no escapes in quoted strings and only whole numbers, and an empty expression matches nothing. Very deep nesting can hit Python's recursion limit. MonkeyPatch is not made for threads: it changes global state. Local copy lacks fixtures, runner, tmpdir and capture.

### reg-viz/reg-suit

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/reg-suit/) · [upstream](https://github.com/reg-viz/reg-suit)

Finds a baseline commit from git history, downloads its screenshots from storage, compares them with new ones through reg-cli, uploads the result and notifies.

- **Baseline commit finder**: [`packages/reg-keygen-git-hash-plugin/src/commit-explorer.ts:5`](../../devops-and-automation/testing/vendored/reg-suit/packages/reg-keygen-git-hash-plugin/src/commit-explorer.ts#L5) `CommitExplorer`. Reads the git graph, the branches holding each commit and merge bases to find where the current branch left its parent, without being told the base branch name.
- **Compare and publish pipeline**: [`packages/reg-suit-core/src/processor.ts:45`](../../devops-and-automation/testing/vendored/reg-suit/packages/reg-suit-core/src/processor.ts#L45) `RegProcessor`. Clear steps from expected key to notify; falls back to a timestamp key when none is found, and a failing notifier does not fail the run while compare and publish errors do.
- **Storage publisher base class**: [`packages/reg-suit-util/src/cloud-storage-util.ts:32`](../../devops-and-automation/testing/vendored/reg-suit/packages/reg-suit-util/src/cloud-storage-util.ts#L32) `AbstractPublisher`. A new storage provider only writes uploadItem, downloadItem and listItems; paged listing and batches of 50 are already handled.
- Use it to: compare screenshots with the base branch in CI; find the baseline commit for a branch; upload and download many files to cloud storage; publish a visual diff report
- Copy with it: `packages/reg-keygen-git-hash-plugin/src/git-cmd-client.ts`; `packages/reg-suit-core/src/plugin-manager.ts`
- Needs: reg-cli; mime-types; glob; lodash; rimraf
- Change: Take commit-explorer.ts with git-cmd-client.ts for baseline lookup in any tool. Replace the shell pipelines with git arguments if you need Windows or untrusted branch names.
- Watch out: git-cmd-client.ts pipes git through grep and cut, so it needs Unix tools, and puts a branch name into rev-parse inside plain double quotes. Lookup reads only the last 300 commits and fails on a detached HEAD. Uploads have no retry. The local copy has only the core package.

### schemathesis/schemathesis

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/schemathesis/) · [upstream](https://github.com/schemathesis/schemathesis)

Generates valid and invalid API calls from an OpenAPI, GraphQL or gRPC description using Hypothesis, sends them and checks the answers. Its engine also handles expired logins, rate limits and servers that die mid-run.

- **Find out whether and why the server died**: [`src/schemathesis/engine/outage.py:92`](../../devops-and-automation/testing/vendored/schemathesis/src/schemathesis/engine/outage.py#L92) `ServerMonitor`. Remembers the last 50 requests from all threads, confirms an outage with three probes instead of trusting one refused connection, allows for proxies that accept connections for a dead app, and lists the most likely guilty requests first.
- **Token cache with failure cooldown**: [`src/schemathesis/auths.py:252`](../../devops-and-automation/testing/vendored/schemathesis/src/schemathesis/auths.py#L252) `CachingAuthProvider`. Rechecks the cache inside a lock so only one thread logs in, pauses after repeated login failures, falls back to the last token if a normal refresh fails, and has a version with one token per key.
- **Retry on 429 within a time budget**: [`src/schemathesis/engine/_rate_limit_retry.py:89`](../../devops-and-automation/testing/vendored/schemathesis/src/schemathesis/engine/_rate_limit_retry.py#L89) `send_tracked`. Waits only when the server sent a usable Retry-After, limits the number of tries, shortens the request timeout to the time left in the run, replays after a new login and keeps the 429 answers for checking.
- **Invalid data from a schema**: [`src/schemathesis/specs/openapi/negative/mutations.py:392`](https://github.com/schemathesis/schemathesis/blob/6092a98289923f86643326519a4e11fd2fc1b956/src/schemathesis/specs/openapi/negative/mutations.py#L392) (upstream) `MutationContext`. Breaks one chosen place deep in the schema and forces its parents to be present so the bad value is really sent. Avoids changes that would look valid again once written into a URL, such as a number sent as text.
- Use it to: fuzz an API from its OpenAPI file; generate invalid request data from a JSON Schema; cache and refresh auth tokens in tests; detect which request crashed a server
- Copy with it: `src/schemathesis/engine/health.py`; `src/schemathesis/engine/errors.py`; `src/schemathesis/core/rate_limit.py`; `src/schemathesis/specs/openapi/negative/__init__.py`; `src/schemathesis/core/jsonschema`
- Needs: hypothesis; requests; python >=3.11
- Change: Run it as a tool or pytest plugin for API fuzzing. If you lift the outage monitor or token cache, replace the Case and context objects with your own request type; the locking and probe logic does not depend on OpenAPI.
- Watch out: A rate-limited request can wait up to 60 seconds, up to three times, without checking how much run time is left. The TLS probe turns certificate checks off, which is fine for a liveness test only. One login lock is shared by all keys, so a slow login for one user blocks the others. The local copy has engine and config but not the generators, OpenAPI code or checks.

### sebastianbergmann/phpunit

**Adapt** · `BSD-3-Clause` · [local copy](../../devops-and-automation/testing/vendored/phpunit/) · [upstream](https://github.com/sebastianbergmann/phpunit)

PHP test framework. This version also runs test classes in parallel worker processes and supports property-based tests.

- **Worker process pool**: [`src/Runner/Parallel/WorkerPool.php:63`](../../devops-and-automation/testing/vendored/phpunit/src/Runner/Parallel/WorkerPool.php#L63) `WorkerPool`. Never blocks: tick() starts work and collects results. Retries a crashed unit once in a fresh worker, replaces workers after a set number of units, runs exclusive units alone, and can halt gently or kill.
- **Deciding what may run in parallel**: [`src/TextUI/ParallelTestRunner.php:86`](../../devops-and-automation/testing/vendored/phpunit/src/TextUI/ParallelTestRunner.php#L86) `ParallelTestRunner`. Splits classes into parallel, exclusive and main-process groups, tells the user why a class was kept in the main process, and starts the slowest classes first using past run times.
- **Deep copy of any object**: [`src/Util/DeepCloner.php:26`](../../devops-and-automation/testing/vendored/phpunit/src/Util/DeepCloner.php#L26) `DeepCloner`. About 200 lines and nearly standalone. Handles cycles, shared references, enums, property hooks, private parent properties, ArrayObject and linked lists.
- **Pass process state to a child**: [`src/Util/GlobalState.php:211`](../../devops-and-automation/testing/vendored/phpunit/src/Util/GlobalState.php#L211) `exportGlobals`. Writes globals, constants, ini settings and included files as PHP code, and returns a list of values it had to skip with the reason instead of failing silently.
- Use it to: run PHP tests in parallel; reuse a pool of PHP worker processes; deep copy PHP objects; report a script that exits too early
- Copy with it: `src/Runner/Parallel/PersistentWorker.php`; `src/Runner/Parallel/DispatchQueue.php`; `src/Runner/Parallel/ProcessBudget.php`; `src/Runner/Parallel/Scheduler.php`; `src/Runner/Parallel/templates/worker.tpl`; `src/Runner/ShutdownHandler.php`
- Needs: PHP 8.5.12 or newer
- Change: Install with Composer for testing. Take DeepCloner on its own by replacing its exception class. For a general job pool, keep WorkerPool's tick, retry and recycle logic and replace the test-specific unit and event types.
- Watch out: Needs very new PHP, and composer.json uses a development version of one package. Classes that need process isolation or depend on tests in other classes still run in the main process. DeepCloner does not copy readonly properties, so objects held there stay shared. The local copy has the runner and worker template but not the pool classes.

### SeleniumHQ/selenium

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/automation/vendored/selenium/) · [upstream](https://github.com/SeleniumHQ/selenium)

Browser automation for several languages, plus a Rust tool that finds matching drivers and a Java grid that shares browsers between tests.

- **Wait until a condition holds**: [`java/src/org/openqa/selenium/support/ui/FluentWait.java:69`](../../devops-and-automation/automation/vendored/selenium/java/src/org/openqa/selenium/support/ui/FluentWait.java#L69) `FluentWait`. Small and general: takes any input, polls at an interval, ignores only the exceptions you list, always tests at least once, and puts the last error inside the timeout error. Clock and sleep can be replaced in tests.
- **Driver discovery and download**: [`rust/src/lib.rs:875`](../../devops-and-automation/automation/vendored/selenium/rust/src/lib.rs#L875) `fn setup`. Finds the installed browser, works out the matching driver, prefers one already on PATH with a warning if versions differ, then uses the cache or downloads. download_driver checks the cache again after taking a lock, so parallel tests download once.
- **Queue for scarce browser slots**: [`java/src/org/openqa/selenium/grid/sessionqueue/local/LocalNewSessionQueue.java:95`](../../devops-and-automation/automation/vendored/selenium/java/src/org/openqa/selenium/grid/sessionqueue/local/LocalNewSessionQueue.java#L95) `LocalNewSessionQueue`. Callers wait with a timeout, retried requests go to the front, cancelled ones are skipped, and a worker receives only requests that fit its free slots.
- **Is an element visible to a person**: [`javascript/atoms/dom.js:81`](../../devops-and-automation/automation/vendored/selenium/javascript/atoms/dom.js#L81) `bot.dom.isShown`. One place for the visibility rules shared by the language versions, alongside checks for enabled, editable and hidden by overflow.
- Use it to: automate a real browser; wait for a condition with a timeout; find and download the right browser driver; queue requests for a limited set of browsers
- Copy with it: `rust/src/lock.rs`; `rust/src/files.rs`; `rust/src/downloads.rs`; `rust/src/metadata.rs`; `javascript/atoms/domcore.js`
- Needs: Java, Python, JavaScript, Ruby or .NET; a browser; Rust for the driver tool
- Change: Install the package for your language. FluentWait is the only easy file to lift: replace Require, Sleeper and the Selenium exceptions.
- Watch out: FluentWait cannot interrupt a condition that hangs. The driver lock ignores locking errors and deletes its file on release, so on Linux and macOS a waiting process and a new one could each hold a different lock. download_driver itself does no checksum check. The queue keeps one waiting thread per request and loses requests on restart. The JavaScript helpers use Google Closure. The local copy has only examples and scripts.

### stryker-mutator/stryker-js

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/testing/vendored/stryker-js/) · [upstream](https://github.com/stryker-mutator/stryker-js)

Puts many small faults into JavaScript or TypeScript code, runs the covering tests against each one, and reports which faults no test noticed.

- **Reuse results after code edits**: [`packages/core/src/mutants/incremental-differ.ts:58`](../../devops-and-automation/testing/vendored/stryker-js/packages/core/src/mutants/incremental-differ.ts#L58) `IncrementalDiffer`. Diffs old and new source, moves saved locations to match, and drops items whose code changed; a killed mutant is reused only if its killing test is unchanged, a survivor only if no test was added. performFileDiff suits any line-based results.
- **Class proxy over a child process**: [`packages/core/src/child-proxy/child-process-proxy.ts:48`](../../devops-and-automation/testing/vendored/stryker-js/packages/core/src/child-proxy/child-process-proxy.ts#L48) `ChildProcessProxy`. Every method call becomes a message with a correlation id; a crash or out-of-memory exit rejects all pending calls with a typed error that includes the child's output.
- **Resource pool**: [`packages/core/src/concurrent/pool.ts:109`](../../devops-and-automation/testing/vendored/stryker-js/packages/core/src/concurrent/pool.ts#L109) `Pool`. One task per resource at a time, at most two starting together, and an option to let the first one fill shared disk caches before the others start.
- **All mutants in one build**: [`packages/instrumenter/src/transformers/babel-transformer.ts:32`](../../devops-and-automation/testing/vendored/stryker-js/packages/instrumenter/src/transformers/babel-transformer.ts#L32) `transformBabel`. Places every mutant behind a runtime switch in a single syntax tree walk, so code is built once and mutants are turned on by id.
- Use it to: check whether tests catch real bugs; mutation testing in CI; carry old results over to changed code; call a class in a child process as if local; pool of reusable workers
- Copy with it: `packages/core/src/child-proxy`; `packages/core/src/mutants/diff-statistics-collector.ts`; `packages/instrumenter/src/util/syntax-helpers.ts`
- Needs: diff-match-patch; rxjs; @babel/core; typed-inject; mutation-testing-report-schema
- Change: Use the npm packages for mutation testing. To reuse parts, performFileDiff with its position helpers lifts out easily; ChildProcessProxy needs its logging and dependency injection arguments removed.
- Watch out: The local copy holds only package configs, test resources and the karma starters; all core code is upstream. Without test coverage data, incremental mode reuses every matching old result. In-place mode edits your real files and restores them on exit.

### testcontainers/testcontainers-java

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/testcontainers-java/) · [upstream](https://github.com/testcontainers/testcontainers-java)

Starts Docker containers from Java tests, waits until they are ready and removes them afterwards, even when the test process is killed.

- **Clean-up that survives a killed process**: [`core/src/main/java/org/testcontainers/utility/RyukResourceReaper.java:26`](../../devops-and-automation/testing/vendored/testcontainers-java/core/src/main/java/org/testcontainers/utility/RyukResourceReaper.java#L26) `RyukResourceReaper`. Keeps a socket open to a helper container and sends it label filters, so the helper removes leftovers when the socket closes. Waits for each acknowledgement, reconnects at a limited rate and resends all filters, and fails with the helper's logs if it never answers.
- **Container start with useful failures**: [`core/src/main/java/org/testcontainers/containers/GenericContainer.java:341`](../../devops-and-automation/testing/vendored/testcontainers-java/core/src/main/java/org/testcontainers/containers/GenericContainer.java#L341) `tryStart`. Waits until ports are really mapped, then on failure tells apart removed, dead, out of memory and exit code, prints the container log and stops it. Can reuse a container by hashing its settings and copied files.
- **Docker connection discovery**: [`core/src/main/java/org/testcontainers/dockerclient/DockerClientProviderStrategy.java:227`](../../devops-and-automation/testing/vendored/testcontainers-java/core/src/main/java/org/testcontainers/dockerclient/DockerClientProviderStrategy.java#L227) `getFirstValidStrategy`. Tries explicit settings first, then sockets, pipes, rootless and desktop setups in order, remembers the one that worked, lists every failed attempt, and does not retry all of them for each later test.
- **Port readiness check**: [`core/src/main/java/org/testcontainers/containers/wait/strategy/HostPortWaitStrategy.java:27`](../../devops-and-automation/testing/vendored/testcontainers-java/core/src/main/java/org/testcontainers/containers/wait/strategy/HostPortWaitStrategy.java#L27) `HostPortWaitStrategy`. Checks from inside the container as well as from the host, because Docker's own proxy can accept a connection before the service listens. Stops early if the container has exited.
- Use it to: start a throwaway database in Java tests; wait until a container is ready; clean up Docker containers after a crash; find a working Docker connection
- Copy with it: `core/src/main/java/org/testcontainers/utility/ResourceReaper.java`; `core/src/main/java/org/testcontainers/utility/RyukContainer.java`; `core/src/main/java/org/testcontainers/DockerClientFactory.java`
- Needs: Docker daemon; docker-java; awaitility
- Change: Add it as a test dependency. If you write a similar tool in another language, copy the design of the helper container and its acknowledgement protocol, not the Java code.
- Watch out: The discovery failure flag is static, so once Docker is not found the whole JVM keeps failing even if Docker starts later. It refuses non-Linux container hosts. An open port does not mean a database is ready for queries; use a log, health or HTTP wait. Reused containers skip automatic clean-up.

### webdriverio/webdriverio

**Adapt** · `MIT` · [local copy](../../devops-and-automation/testing/vendored/webdriverio/) · [upstream](https://github.com/webdriverio/webdriverio)

Controls browsers and mobile apps through WebDriver and Appium from Node, with its own test runner, automatic driver download and waiting built into element commands.

- **Driver download and start**: [`packages/wdio-utils/src/node/startWebDriver.ts:69`](../../devops-and-automation/testing/vendored/webdriverio/packages/wdio-utils/src/node/startWebDriver.ts#L69) `startWebDriver`. Handles Chrome, Edge, Firefox and Safari: gets browser and driver, picks a free port, waits for it to open, and retries the Windows EBUSY lock left by the previous session.
- **Retrying WebDriver request**: [`packages/webdriver/src/request/request.ts:93`](../../devops-and-automation/testing/vendored/webdriverio/packages/webdriver/src/request/request.ts#L93) `WebDriverRequest`. Lists more than 20 WebDriver errors that a repeat cannot fix and fails at once on those; others back off up to 10 seconds, each try gets its own timeout, and errors use a masked body when one is set.
- **Element stability check**: [`packages/webdriverio/src/scripts/isElementStable.ts:6`](../../devops-and-automation/testing/vendored/webdriverio/packages/webdriverio/src/scripts/isElementStable.ts#L6) `isElementStable`. Small browser function comparing position over two animation frames, with a 100 ms fallback for frames that never render, and a clear error for a removed element or hidden tab.
- Use it to: browser and mobile app tests from Node; start the right browser driver automatically; retry flaky HTTP commands; wait until an element stops moving
- Copy with it: `packages/wdio-utils/src/node/utils.ts`; `packages/webdriver/src/request/error.ts`; `packages/webdriver/src/request/abort.ts`; `packages/webdriver/src/request/constants.ts`
- Needs: get-port; wait-port; geckodriver; safaridriver; deepmerge-ts; split2
- Change: Install webdriverio for real use. isElementStable.ts copies as is into any browser automation. request.ts needs its logger, constants and package version import replaced.
- Watch out: Chromedriver starts by default with allowed origins * and allowed IPs 0.0.0.0, so set chromedriverOptions on shared machines. The stability check throws in a hidden tab, and any error while measuring counts as not stable. The local copy has only a few small packages, not the core.

### wiremock/wiremock

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/testing/vendored/wiremock/) · [upstream](https://github.com/wiremock/wiremock)

Mock HTTP server in Java. It matches requests to stubs, can answer differently as a scenario moves on, forward to the real server, and turn recorded traffic into stubs.

- **Stub lookup and response steps**: [`wiremock-core/src/main/java/com/github/tomakehurst/wiremock/stubbing/StoreBackedStubMappings.java:94`](../../devops-and-automation/testing/vendored/wiremock/wiremock-core/src/main/java/com/github/tomakehurst/wiremock/stubbing/StoreBackedStubMappings.java#L94) `serveFor`. Finds the first stub that matches the request and the current scenario state, moves the scenario on, then runs response transformers in order. If saving a new stub fails, the stub is removed from memory again.
- **Scenario state changes**: [`wiremock-core/src/main/java/com/github/tomakehurst/wiremock/stubbing/AbstractScenarios.java:26`](../../devops-and-automation/testing/vendored/wiremock/wiremock-core/src/main/java/com/github/tomakehurst/wiremock/stubbing/AbstractScenarios.java#L26) `AbstractScenarios`. Changes state in one atomic step and only if the scenario is still in the required state, so two simultaneous requests cannot both move it.
- **Recorded traffic to stubs**: [`wiremock-core/src/main/java/com/github/tomakehurst/wiremock/recording/SnapshotStubMappingPostProcessor.java:36`](../../devops-and-automation/testing/vendored/wiremock/wiremock-core/src/main/java/com/github/tomakehurst/wiremock/recording/SnapshotStubMappingPostProcessor.java#L36) `SnapshotStubMappingPostProcessor`. Drops repeated requests or turns them into a scenario that replays the answers in order, moves large bodies to files, and keeps failures separate.
- **Delayed webhook sender**: [`wiremock-core/src/main/java/org/wiremock/webhooks/Webhooks.java:40`](../../devops-and-automation/testing/vendored/wiremock/wiremock-core/src/main/java/org/wiremock/webhooks/Webhooks.java#L40) `Webhooks`. Fills URL, headers and body from the original request with templates, sends after a delay, and records both the call and its response with the served event.
- Use it to: mock an HTTP API in tests; record a real API and replay it; simulate multi-step API behaviour; send test webhooks
- Copy with it: `wiremock-core/src/main/java/org/wiremock/webhooks/WebhookDefinition.java`; `wiremock-core/src/main/java/com/github/tomakehurst/wiremock/verification/diff/Diff.java`; `wiremock-core/src/main/java/com/github/tomakehurst/wiremock/common/NetworkAddressRules.java`
- Needs: Java; Jetty; Jackson; Handlebars
- Change: Use the library or the standalone server rather than copying files: stubbing, stores and HTTP code depend on each other. In your own mock server, copy the scenario rule and the repeat handling.
- Watch out: Webhooks are not retried. If you let others define stubs that proxy, set the target address rules, otherwise the server can be made to call internal hosts; IP ranges in those rules are written for IPv4. The local copy has the server entry point, command line and webhooks, but not matching, stubbing, recording or HTTP code.

### artilleryio/artillery

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/artilleryio/artillery)

Load generator that turns a list of phases (pause, fixed count, constant rate, ramp) into 'arrival' events that start virtual users, and stores results as counters, rates and mergeable DDSketch histograms per time slice.

- **Arrival schedule for load phases**: [`packages/artillery/lib/core/phases.ts:51`](https://github.com/artilleryio/artillery/blob/e78fb589b9a3c4b31dd7eb762007b542f85b4e86/packages/artillery/lib/core/phases.ts#L51) (upstream) `phaser`. Works out arrivals per second for a ramp so it starts and ends exactly on the requested rates, uses a drift-free timer, and hands the fractional leftovers to only some workers so distributed runs do not lose or duplicate users.
- **Mergeable metric store**: [`packages/artillery/lib/core/ssms.ts:51`](https://github.com/artilleryio/artillery/blob/e78fb589b9a3c4b31dd7eb762007b542f85b4e86/packages/artillery/lib/core/ssms.ts#L51) (upstream) `mergeBuckets`. Merges DDSketch histograms from workers by time slice, so combined percentiles come from the merged distribution instead of the wrong shortcut of averaging each worker's p95.
- Use it to: load test an HTTP API; ramp up virtual users over time; split load across several workers; merge latency percentiles from many workers
- Needs: arrivals; async; driftless; eventemitter3; lodash; ms; @artilleryio/sketches-js
- Change: MPL-2.0: run the artillery CLI as a dev dependency instead of copying. If you write your own scheduler, take only the idea of fractional sharing between workers and mergeable sketches.
- Watch out: In a single process worker and totalWorkers are undefined, so the ramp code rounds every second down and drops the fraction (its own comment admits the NaN comparison). A one-second ramp never sets its tick delay. A phase with arrivalCount 0 never emits phaseCompleted. mergeBuckets writes NaN rate values onto the period object, a quirk kept on purpose. weighted-pick.ts builds an array of weight x 100 slots per scenario, so large weights waste memory.

### dequelabs/axe-core

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/dequelabs/axe-core)

Accessibility rules engine that runs inside the page. Rules select elements, checks measure them, and results that cannot be decided are marked incomplete instead of guessed.

- **Real background colour behind text**: [`lib/commons/color/get-background-color.js:25`](https://github.com/dequelabs/axe-core/blob/a2d21d2becd4d3c6fe391b5b54f48b71119e744d/lib/commons/color/get-background-color.js#L25) (upstream) `getBackgroundColor`. Blends every layer below the text, with opacity, blend modes, text shadow and page background. Returns null with a reason when an image or partly covering element makes the answer unknown, so contrast is not falsely passed or failed.
- **Short unique CSS selector**: [`lib/core/utils/get-selector/generate.js:95`](https://github.com/dequelabs/axe-core/blob/a2d21d2becd4d3c6fe391b5b54f48b71119e744d/lib/core/utils/get-selector/generate.js#L95) (upstream) `generateSelector`. Uses the rarest classes and attributes, adds nth-child only when a sibling also matches, and walks up only until one element is left. Works on a prebuilt index and caches parts instead of querying the page repeatedly.
- Use it to: check colour contrast of real page text; generate a short unique CSS selector; run accessibility rules in the browser
- Needs: a real browser layout engine for colour and visibility rules
- Change: MPL-2.0: install axe-core and call axe.run, or use a Playwright, Cypress or pa11y wrapper. If you do copy a file, changes to that file must stay under MPL.
- Watch out: Both functions need axe's own page index to be set up first; generateSelector throws without it, so they are not standalone helpers. Treat incomplete results as work for a person, not as passes.

### grafana/k6

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/grafana/k6)

Load tester in Go that runs JavaScript scripts. Executors decide when each iteration starts, segments divide the work between machines, and thresholds turn metrics into pass or fail.

- **Ramping arrival rate**: [`lib/executor/ramping_arrival_rate.go:154`](https://github.com/grafana/k6/blob/b1c03a003d43c1ce29e10b65124a2dd504e2955d/lib/executor/ramping_arrival_rate.go#L154) (upstream) `RampingArrivalRate`. Solves the area under the rate line to get the exact start time of every iteration, so timing errors do not add up. When no virtual user is free it records a dropped iteration and starts one more in the background, rather than hiding the shortfall.
- **Split work without a coordinator**: [`lib/execution_segment.go:490`](https://github.com/grafana/k6/blob/b1c03a003d43c1ce29e10b65124a2dd504e2955d/lib/execution_segment.go#L490) (upstream) `NewExecutionSegmentSequenceWrapper`. Uses exact fractions and precomputed striped offsets, so each machine works out alone which iterations are its own and the totals still add up.
- Use it to: ramp request rate up and down exactly; split one load test over several machines; fail a CI run when p95 is too high
- Needs: Go; go.k6.io/k6
- Change: AGPL-3.0: run the k6 program as a separate tool and read its results. Do not copy the source into closed products. The same open arrival model is available under MIT in tsenart/vegeta.
- Watch out: In metrics/thresholds.go, thresholds stop the run only if abortOnFail is set, and the optional delay is compared with total test time. Extra virtual users are created one at a time, so a sharp ramp with few preallocated users drops iterations.

### HypothesisWorks/hypothesis

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/HypothesisWorks/hypothesis)

Generates test inputs from strategies, and when one fails, repeatedly simplifies the recorded choices to find a small failing example. Failures are saved and replayed on later runs.

- **Failing-example reduction**: [`hypothesis/src/hypothesis/internal/conjecture/shrinker.py:1018`](https://github.com/HypothesisWorks/hypothesis/blob/b2cd4b5ed7b3d4ae6383ed8baa836987b1e0e4aa/hypothesis/src/hypothesis/internal/conjecture/shrinker.py#L1018) (upstream) `fixate_shrink_passes`. Runs many reduction passes until none helps, stops each after 20 failures in a row, switches to random order halfway, and moves passes that shorten the example to the front for the next round.
- **Shared store of failing examples**: [`hypothesis/src/hypothesis/database.py:438`](https://github.com/HypothesisWorks/hypothesis/blob/b2cd4b5ed7b3d4ae6383ed8baa836987b1e0e4aa/hypothesis/src/hypothesis/database.py#L438) (upstream) `DirectoryBasedExampleDatabase`. One hashed file per example, written to a temporary file then moved, with a fallback across disks, so parallel test runs do not read half-written data. The same file has read-only, combined, background-writing and GitHub artifact versions.
- Use it to: property-based tests in Python; reduce a failing input to a minimal example; replay past failing inputs in CI
- Needs: python
- Change: MPL-2.0: install hypothesis as a test dependency. For API fuzzing use schemathesis, which builds on it.
- Watch out: The directory store ignores most file errors silently, so a read-only folder just means failures are not remembered. Its own docs say sharing the folder through git only makes sense with one pinned Hypothesis version.

### pa11y/pa11y

**Reference only** · `LGPL-3.0` · link only · [upstream](https://github.com/pa11y/pa11y)

Opens a page with Puppeteer, runs optional written steps such as clicking and filling fields, then injects axe or HTML CodeSniffer and returns the issues.

- **Page test flow with pluggable checkers**: [`lib/pa11y.js:79`](https://github.com/pa11y/pa11y/blob/5c3b4182f752cd145849f5b0fafd5cbbaa4f3da6/lib/pa11y.js#L79) (upstream) `runPa11yTest`. Reuses a browser or page you pass in and closes only what it opened, applies custom method and headers to the first request only, and checks that each external checker supports this version.
- **Plain-text page actions**: [`lib/action.js:15`](https://github.com/pa11y/pa11y/blob/5c3b4182f752cd145849f5b0fafd5cbbaa4f3da6/lib/action.js#L15) (upstream) `runAction`. Small sentences such as 'set field X to Y' map to browser steps. Field values go through the native value setter and fire an input event, so React-style controlled inputs notice the change.
- Use it to: run accessibility checks in CI; log in before testing a page; combine axe and HTML CodeSniffer
- Needs: puppeteer; axe-core; semver; node ^22.13 or >=24
- Change: LGPL-3.0: use the npm package or command line unmodified. Pass one browser instance when testing many pages.
- Watch out: The overall timeout looks ineffective: pa11y() passes an AbortSignal as a fourth argument, but runPa11yTest accepts three and the signal is used nowhere else in the file, so only page loading is limited by the timeout option. 'Uncheck' with a capital U checks the box, because the pattern ignores case but the comparison does not. Action errors hide the original cause.

### atinfo/awesome-test-automation

**Skip** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/atinfo/awesome-test-automation)

A set of Markdown link lists of test tools, one file per language. The upstream file list contains no source code.

- Use it to: find a test automation tool
- Watch out: Nothing to reuse as code, and no clear licence is recorded. Use it only to discover tool names, then check each project itself.

---
[← Unit, Integration, E2E & Load Testing](./README.md) · [All best parts](../../BEST-PARTS.md)
