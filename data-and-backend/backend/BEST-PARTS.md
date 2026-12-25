# Best Parts: REST & Web Backend Frameworks

What to reuse from each project, found by reading its code. 11 projects: 10 reuse as is, 1 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Build a typed JSON API in Python | **fastapi/fastapi** [`fastapi/dependencies/utils.py:742`](../../data-and-backend/backend/vendored/fastapi/fastapi/dependencies/utils.py#L742) | Validation, docs and dependency handling come from type hints. | encode/django-rest-framework if the data already lives in Django models. |
| Build a full web app with login, admin and database in Python | **django/django** [`django/contrib/auth/hashers.py:39`](../../data-and-backend/backend/vendored/django/django/contrib/auth/hashers.py#L39) | Accounts, migrations, admin and CSRF protection are built in. | laravel/laravel as the starting skeleton if the team writes PHP. |
| Build a JSON API in Node | **fastify/fastify** [`lib/plugin-override.js:28`](../../data-and-backend/backend/vendored/fastify/lib/plugin-override.js#L28) | Schema validation, body limits and isolated plugins are part of the core. | nestjs/nest for a large team that wants fixed structure, or expressjs/express for a tiny server. |
| Run an API on edge or serverless hosts | **honojs/hono** [`src/utils/jwt/jwt.ts:216`](../../data-and-backend/backend/vendored/hono/src/utils/jwt/jwt.ts#L216) | Uses only web standards, so the same code runs on Workers, Deno, Bun and Node. | oven-sh/bun and its Lambda runtime if you want Bun itself on AWS Lambda. |
| Make POST requests safe to retry | **gofiber/fiber** [`middleware/idempotency/idempotency.go:169`](../../data-and-backend/backend/vendored/fiber/middleware/idempotency/idempotency.go#L169) | Handles locking, replay and key reuse with a different body, with many tests to learn from. | On other stacks, port the same steps, as no such middleware was seen in the other code read here. |
| Stream live updates to a browser | **nestjs/nest** [`packages/core/router/sse-stream.ts:106`](../../data-and-backend/backend/vendored/nest/packages/core/router/sse-stream.ts#L106) | Handles headers, proxies, HTTP/2 and slow clients in one class. | fastapi/fastapi and its sse.py for Python. |
| Page through a large table in an API | **encode/django-rest-framework** [`rest_framework/pagination.py:518`](../../data-and-backend/backend/vendored/django-rest-framework/rest_framework/pagination.py#L518) | Cursor paging that copes with equal values and both directions. | ardalis/CleanArchitecture shows simple page numbers with Link headers. |
| Build a Java backend | **spring-projects/spring-boot** [`core/spring-boot/src/main/java/org/springframework/boot/context/properties/bind/Binder.java:291`](../../data-and-backend/backend/vendored/spring-boot/core/spring-boot/src/main/java/org/springframework/boot/context/properties/bind/Binder.java#L291) | Typed config, embedded server and clear startup errors with little setup. | gofiber/fiber if a small Go service is enough. |

## Every project

### django/django

**Reuse as is** · `BSD-3-Clause` · [local copy](../../data-and-backend/backend/vendored/django/) · [upstream](https://github.com/django/django)

Django: ORM, migrations, auth, admin, forms and templates. The local copy only has templates, URL routing and shortcuts; the ORM, auth, middleware and core are upstream.

- **Password check that upgrades old hashes**: [`django/contrib/auth/hashers.py:39`](../../data-and-backend/backend/vendored/django/django/contrib/auth/hashers.py#L39) `verify_password`. Reports when a stored hash is outdated so it can be replaced at login, and does dummy work for unusable accounts to hide timing differences.
- **Signed and expiring values**: [`django/core/signing.py:295`](../../data-and-backend/backend/vendored/django/django/core/signing.py#L295) `TimestampSigner`. Compares in constant time, supports old keys during rotation, separates uses by salt, and signs the compression flag before unpacking.
- **CSRF middleware**: [`django/middleware/csrf.py:165`](../../data-and-backend/backend/vendored/django/django/middleware/csrf.py#L165) `CsrfViewMiddleware`. Checks the Origin header, falls back to a strict Referer check on HTTPS, then compares the token.
- **Nested URL routing**: [`django/urls/resolvers.py:504`](../../data-and-backend/backend/vendored/django/django/urls/resolvers.py#L504) `URLResolver`. Resolves included URL files, keeps every pattern it tried for a useful 404 page, and can build URLs back from names.
- Use it to: Python web app with database, login and admin; hash and upgrade passwords safely; sign cookies and expiring links; CSRF protection for forms
- Copy with it: `django/shortcuts.py`; `django/urls`; `django/template`
- Needs: Django; asgiref
- Change: Install Django for a full web app. signing.py is the easiest part to copy: pass keys in and replace django.conf settings and the crypto helpers.
- Watch out: Copied modules read global Django settings. dumps uses a shared default salt, so set your own per use. The CSRF middleware is not async capable. The built-in tasks package only ships immediate and dummy backends, so background work needs another package.

### encode/django-rest-framework

**Reuse as is** · `BSD-3-Clause` · [local copy](../../data-and-backend/backend/vendored/django-rest-framework/) · [upstream](https://github.com/encode/django-rest-framework)

Django REST Framework: serializers, viewsets, authentication, permissions, throttling and pagination for JSON APIs over Django models.

- **Cursor pagination**: [`rest_framework/pagination.py:518`](../../data-and-backend/backend/vendored/django-rest-framework/rest_framework/pagination.py#L518) `CursorPagination`. Pages by a position in the ordering instead of a row offset, copes with rows that share the same value, works both ways and fetches one extra row instead of counting.
- **Permission checks that hide objects**: [`rest_framework/permissions.py:257`](../../data-and-backend/backend/vendored/django-rest-framework/rest_framework/permissions.py#L257) `DjangoObjectPermissions`. Maps methods to Django permissions and returns 404 instead of 403 when the user may not even read the object.
- Use it to: REST API over Django models; cursor pagination for large tables; rate limit API users; object permissions in an API
- Needs: Django; djangorestframework
- Change: Install it in a Django project. Set NUM_PROXIES when behind a proxy, and set a shared cache for throttling.
- Watch out: Throttling reads the history from cache and writes it back in two steps, so parallel requests can slip past the limit. Without NUM_PROXIES the throttle key uses the whole X-Forwarded-For header, which clients can change. Model permissions let any signed-in user read by default. Nested writes need your own create and update.

### expressjs/express

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/backend/vendored/express/) · [upstream](https://github.com/expressjs/express)

Express 5, the minimal Node web framework. Routing now lives in the separate router package; this repo holds the app object plus request and response helpers.

- **Response sending**: [`lib/response.js:118`](../../data-and-backend/backend/vendored/express/lib/response.js#L118) `res.send`. Sets type, length and ETag, answers 304 when the client copy is fresh, and gets the odd rules for HEAD, 204, 205 and 304 right.
- **Proxy trust setting**: [`lib/utils.js:194`](../../data-and-backend/backend/vendored/express/lib/utils.js#L194) `compileTrust`. Accepts a hop count, a list of addresses or a function, and turns it into one check used for client IP and protocol.
- Use it to: small HTTP API or web server in Node; send cacheable JSON responses; read client IP behind a proxy
- Needs: express 5; router 2; Node 18 or newer
- Change: Install it. Add your own validation, rate limiting and security headers, as these are not built in.
- Watch out: The extended query parser is set to allow prototype keys. trust proxy set to true trusts every hop, so clients can fake their IP. jsonp responses are still supported and run as script.

### fastapi/fastapi

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/backend/vendored/fastapi/) · [upstream](https://github.com/fastapi/fastapi)

The FastAPI framework on Starlette and Pydantic. The local copy has the helper modules but not routing, dependency solving or OpenAPI, which are upstream.

- **Dependency solver**: [`fastapi/dependencies/utils.py:742`](../../data-and-backend/backend/vendored/fastapi/fastapi/dependencies/utils.py#L742) `solve_dependencies`. Resolves nested dependencies with per-request caching, test overrides, generator cleanup and separate function, request and lifespan scopes, and collects all validation errors.
- **SSE event model and formatter**: [`fastapi/sse.py:165`](../../data-and-backend/backend/vendored/fastapi/fastapi/sse.py#L165) `format_sse_event`. Splits data on every legal line ending, rejects newlines and nulls in ids, and is small enough to lift into any ASGI app.
- **JSON-safe encoder**: [`fastapi/encoders.py:129`](../../data-and-backend/backend/vendored/fastapi/fastapi/encoders.py#L129) `jsonable_encoder`. Handles Pydantic models, dataclasses, enums, paths, sets and generators, and drops SQLAlchemy's internal fields.
- **Blocking context manager in a thread pool**: [`fastapi/concurrency.py:33`](../../data-and-backend/backend/vendored/fastapi/fastapi/concurrency.py#L33) `contextmanager_in_threadpool`. Runs __exit__ with its own limiter and shielded from cancellation, which avoids a deadlock when a database pool is exhausted.
- Use it to: build a typed JSON API in Python; stream server-sent events; turn Python objects into JSON-safe data; run blocking context managers from async code; limit request body size
- Copy with it: `fastapi/_body_limit.py`; `fastapi/exceptions.py`; `fastapi/exception_handlers.py`; `fastapi/datastructures.py`
- Needs: starlette; pydantic 2; anyio
- Change: Install the package for an API. Copy only sse.py, or the thread pool helper from concurrency.py, into a plain Starlette project.
- Watch out: _body_limit.py reads private Starlette names, so it depends on the Starlette version. ExceptionGroup needs Python 3.11 or a backport. jsonable_encoder walks and rebuilds the whole object, which costs time on large responses. pydantic.v1 models raise an error.

### fastify/fastify

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/backend/vendored/fastify/) · [upstream](https://github.com/fastify/fastify)

A Node web framework with JSON Schema validation, compiled response serializers, plugins with their own scope, and lifecycle hooks. The local copy has the full lib folder.

- **Plugin scoping**: [`lib/plugin-override.js:28`](../../data-and-backend/backend/vendored/fastify/lib/plugin-override.js#L28) `override`. Each plugin gets a child instance made with Object.create and copied hooks, parsers and schemas, so its changes do not leak to its siblings.
- **Body parsing with limits**: [`lib/content-type-parser.js:271`](../../data-and-backend/backend/vendored/fastify/lib/content-type-parser.js#L271) `rawBody`. Stops at the byte limit even when Content-Length lies, counts compressed bytes too, merges tiny chunks to save memory, and blocks prototype poisoning in JSON.
- **Validation flow**: [`lib/validation.js:370`](../../data-and-backend/backend/vendored/fastify/lib/validation.js#L370) `validateParam`. Works with sync, async, Ajv and other validators through one function, picks the body schema by content type, and lowercases header schemas.
- **Hook runner**: [`lib/hooks.js:234`](../../data-and-backend/backend/vendored/fastify/lib/hooks.js#L234) `hookRunnerGenerator`. Runs callback and promise hooks through the same loop and turns an empty rejection into a real error.
- Use it to: JSON API in Node with schema validation; split a Node app into isolated plugins; parse request bodies with size limits; run async hooks around a request
- Copy with it: `lib/error-handler.js`; `lib/route.js`; `lib/reply.js`; `lib/symbols.js`; `lib/errors.js`
- Needs: avvio; find-my-way; @fastify/ajv-compiler; fast-json-stringify; secure-json-parse; pino
- Change: Install fastify for an API. If you only need one idea, copy the shape of plugin-override.js or rawBody and replace the internal symbols.
- Watch out: Files share private symbols, so copying one file alone fails. The default 500 response sends error.message to the client. If a hook both calls its callback and returns a promise, it moves on twice. Header schemas with outside references only log a security warning.

### gofiber/fiber

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/backend/vendored/fiber/) · [upstream](https://github.com/gofiber/fiber)

An Express-style Go web framework on fasthttp with many middleware packages. The local copy has the HTTP client and helpers, not the router, app or middleware.

- **Idempotency key middleware**: [`middleware/idempotency/idempotency.go:169`](../../data-and-backend/backend/vendored/fiber/middleware/idempotency/idempotency.go#L169) `maybeWriteCachedResponse`. Checks the store, locks, then checks again. Can scope keys per user and rejects a key reused with another body or route. Leaves cookies out of replays.
- **SSRF guard for outgoing connections**: [`middleware/proxy/ssrf.go:322`](../../data-and-backend/backend/vendored/fiber/middleware/proxy/ssrf.go#L322) `dialValidatedIPs`. Resolves the host, refuses it if any address is private, then connects to the checked IP itself, so a DNS change between check and connect does not help.
- **Rate limiter shell**: [`middleware/limiter/limiter.go:38`](../../data-and-backend/backend/vendored/fiber/middleware/limiter/limiter.go#L38) `keyedMutex`. Shares 64 locks across all keys instead of one lock per client, and can skip counting failed or successful requests.
- **HTTP client call core**: [`client/core.go:60`](../../data-and-backend/backend/vendored/fiber/client/core.go#L60) `execFunc`. Copies the request first, retries with backoff but never resends a used-up stream, and returns on cancel while cleaning up in the background.
- Use it to: fast HTTP API in Go; make POST requests safe to retry; block proxy requests to private addresses; HTTP client with retries and cookies in Go
- Copy with it: `client/hooks.go`; `client/cookiejar.go`; `client/client.go`
- Needs: github.com/gofiber/fiber/v3; github.com/valyala/fasthttp; github.com/gofiber/utils/v2
- Change: Import fiber v3. To use the idempotency or SSRF code elsewhere, rewrite the same steps on net/http, because the files import fiber internal packages.
- Watch out: Idempotency keeps data and locks in memory by default, so several servers need shared storage and a shared lock. KeyScope and Fingerprint are off by default, so two users sending the same key can share a reply. Default keys must be exactly 36 characters. Streams over 1 MB or of unknown length are not stored.

### honojs/hono

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/backend/examples/hono-examples/) · [core code](../../data-and-backend/backend/vendored/hono/) · [upstream](https://github.com/honojs/hono)

A small web framework built on standard Request and Response objects. The local copy is the examples folder and holds only README files, so all code is upstream.

- **JWT sign and verify**: [`src/utils/jwt/jwt.ts:216`](../../data-and-backend/backend/vendored/hono/src/utils/jwt/jwt.ts#L216) `verifyWithJwks`. The algorithm must be given by the caller and match the header. Key sets refuse shared-secret algorithms and need an allow list. Checks times, issuer and audience, and has a large test file.
- **Compiled route matcher**: [`src/router/reg-exp-router/router.ts:94`](../../data-and-backend/backend/vendored/hono/src/router/reg-exp-router/router.ts#L94) `buildAllMatchers`. Turns all routes for a method into one regular expression, with a plain lookup table for fixed paths.
- **Router that picks a router**: [`src/router/smart-router/router.ts:4`](../../data-and-backend/backend/vendored/hono/src/router/smart-router/router.ts#L4) `SmartRouter`. Tries the fast router first, falls back when a path pattern is not supported, then replaces itself so later requests pay nothing.
- **And, or, except for middleware**: [`src/middleware/combine/index.ts:38`](../../data-and-backend/backend/vendored/hono/src/middleware/combine/index.ts#L38) `some`. Lets you write rules such as API key or signed-in user by combining existing middleware.
- Use it to: API that runs on Workers, Deno, Bun and Node; sign and verify JWTs with Web Crypto; CSRF protection without tokens; combine auth rules in middleware
- Needs: hono
- Change: Install hono. The JWT file and its neighbours in src/utils/jwt can be copied into another Web Crypto project with little change.
- Watch out: The JWKS file is fetched on every verify call with no cache in that function. Expiry is only checked when the token has an exp claim. The CSRF check only covers form-style content types. The validator returns an empty object when the content type is wrong, so make required fields strict.
- README says otherwise: The local examples have no code, only README files.

### nestjs/nest

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/backend/vendored/nest/) · [upstream](https://github.com/nestjs/nest)

The NestJS framework: modules, dependency injection, HTTP routing and message transports. The local copy only has part of packages/microservices and samples; the injector and router are upstream.

- **SSE response stream**: [`packages/core/router/sse-stream.ts:106`](../../data-and-backend/backend/vendored/nest/packages/core/router/sse-stream.ts#L106) `SseStream`. Delays headers until the first message so errors can still set a status, strips newlines from event names and ids, turns off proxy buffering, handles HTTP/2 and respects backpressure.
- **Message handler registration**: [`packages/microservices/listeners-controller.ts:73`](../../data-and-backend/backend/vendored/nest/packages/microservices/listeners-controller.ts#L73) `registerPatternHandlers`. Uses one shared handler when the dependency tree is static and builds a request-scoped one otherwise. Several event handlers on one pattern all run even if one fails.
- **Library-neutral validation pipe**: [`packages/common/pipes/standard-schema-validation.pipe.ts:77`](../../data-and-backend/backend/vendored/nest/packages/common/pipes/standard-schema-validation.pipe.ts#L77) `StandardSchemaValidationPipe`. Works with any validator that follows Standard Schema, strips prototype keys first and caps the total length of error messages.
- **Web streams to Node response**: [`packages/core/router/streaming-body.ts:95`](../../data-and-backend/backend/vendored/nest/packages/core/router/streaming-body.ts#L95) `openStreamingBody`. Accepts a Response, ReadableStream or async iterable, cancels the source on early close and drops hop-by-hop headers.
- Use it to: structure a large TypeScript backend with modules; stream server-sent events from Node; serve message queue handlers and HTTP in one app; validate input with any Standard Schema library
- Copy with it: `packages/microservices/listener-metadata-explorer.ts`; `packages/microservices/microservices-module.ts`
- Needs: @nestjs/common; @nestjs/core; rxjs; reflect-metadata
- Change: Install the packages for a backend. To copy one part, sse-stream.ts is the easiest: replace the few helpers imported from @nestjs/common/internal.
- Watch out: Listener code is tied to the injector and to RxJS, so it does not lift out alone. The validation pipe skips a parameter that has no schema, so a missing schema passes unchecked. A request-scoped handler builds a new instance per message.

### oven-sh/bun

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/backend/vendored/bun/) · [upstream](https://github.com/oven-sh/bun)

A JavaScript runtime, package manager, bundler and test runner written in native code. The local copy holds a lint tool in Rust, bundle helper code and docs snippets, not the runtime.

- **AWS Lambda custom runtime**: [`packages/bun-lambda/runtime.ts:234`](../../data-and-backend/backend/vendored/bun/packages/bun-lambda/runtime.ts#L234) `formatResponse`. Turns Lambda events into standard Request objects and Response back into the Lambda shape, including cookies and base64 bodies, and tags logs with the request id.
- **Ignore file matcher**: [`src/lint/ignore.rs:387`](../../data-and-backend/backend/vendored/bun/src/lint/ignore.rs#L387) `IgnoreRules`. Indexes simple rules by name, path and extension so most lookups skip pattern matching, and copies the quirks of both the Rust crate and the npm package.
- **Module interop helpers**: [`src/runtime.js:58`](../../data-and-backend/backend/vendored/bun/src/runtime.js#L58) `__toESM`. Small helpers a bundler needs: CommonJS to ES wrapping with a cache, private fields and decorators.
- Use it to: run TypeScript servers without a build step; run a fetch-style server on AWS Lambda; match gitignore rules in Rust; CommonJS and ES module interop helpers
- Copy with it: `src/lint/glob.rs`
- Needs: bun; aws4fetch for the Lambda runtime
- Change: Install Bun and use its built-in server, SQL and test tools. Copy only the Lambda runtime or the interop helpers. The Rust files need other Bun crates.
- Watch out: The Lambda runtime exits the whole process when a call to the Lambda API fails, and decodes base64 request bodies as UTF-8 text, which breaks binary uploads. Bun links LGPL parts of WebKit, which matters if you ship the binary. The Rust lint code uses internal crates such as bun_glob.

### spring-projects/spring-boot

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/backend/vendored/spring-boot/) · [upstream](https://github.com/spring-projects/spring-boot)

Spring Boot: auto-configuration, typed external config, embedded servers and production endpoints for Spring applications in Java or Kotlin.

- **Typed configuration binding**: [`core/spring-boot/src/main/java/org/springframework/boot/context/properties/bind/Binder.java:291`](../../data-and-backend/backend/vendored/spring-boot/core/spring-boot/src/main/java/org/springframework/boot/context/properties/bind/Binder.java#L291) `bindOrCreate`. Binds any property source to beans, constructor objects, maps or lists, guards against endless recursion, and lets handlers hook in for validation.
- **Readable startup errors**: [`core/spring-boot/src/main/java/org/springframework/boot/diagnostics/FailureAnalyzers.java:38`](../../data-and-backend/backend/vendored/spring-boot/core/spring-boot/src/main/java/org/springframework/boot/diagnostics/FailureAnalyzers.java#L38) `FailureAnalyzers`. Runs a chain of analyzers that turn an exception into a cause and an action. A broken analyzer is only logged. The pattern is easy to copy in any language.
- Use it to: Java backend service with little setup; bind config files to typed objects; explain startup errors clearly
- Needs: Java; Spring Framework
- Change: Use it through its starters, not by copying source. Add your own FailureAnalyzer for setup errors your team hits often.
- Watch out: Binder depends on many package-private helpers, so it cannot be lifted out alone. FailureAnalyzers is not public; extend it only by registering analyzers.

### laravel/laravel

**Reference only** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/laravel/laravel)

The starter skeleton for a Laravel 13 app: config files, a User model, three migrations and one welcome page. The framework code itself is in laravel/framework.

- **Single-file app setup**: [`bootstrap/app.php:17`](https://github.com/laravel/laravel/blob/a61022aaf79c999f26d5e3054ec5cd59d7cce6a2/bootstrap/app.php#L17) (upstream) `withExceptions`. Routes, middleware, a /up health check and the rule for JSON errors on api paths are all set in one short file.
- **Queue configuration**: [`config/queue.php:28`](https://github.com/laravel/laravel/blob/a61022aaf79c999f26d5e3054ec5cd59d7cce6a2/config/queue.php#L28) (upstream) `failover`. Shows every queue driver side by side, including a failover connection that tries the next driver when one fails.
- Use it to: start a new Laravel application; configure database queues in Laravel
- Needs: PHP 8.3; laravel/framework 13
- Change: Do not copy files from here. Run composer create-project laravel/laravel to get a fresh skeleton.
- Watch out: This repo has almost no reusable logic. after_commit is false for every queue, so a job sent inside a transaction can run before the data is saved. The tests are only examples. composer.json says MIT but the catalog lists the licence as unconfirmed.

---
[← REST & Web Backend Frameworks](./README.md) · [All best parts](../../BEST-PARTS.md)
