# Best Parts: Architecture Patterns

What to reuse from each project, found by reading its code. 13 projects: 8 adapt, 5 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Start a multi-tenant SaaS with teams and single sign-on | **boxyhq/saas-starter-kit** [`lib/nextAuth.ts:261`](../../data-and-backend/architecture-patterns/vendored/saas-starter-kit/lib/nextAuth.ts#L261) | The only one here that already has teams, invites, roles, SAML, SCIM and Stripe together. | juicycleff/ultimate-backend for ideas on one database per tenant. |
| Start a .NET API with clean layers | **ardalis/CleanArchitecture** [`src/Clean.Architecture.Web/Extensions/ResultExtensions.cs:10`](../../data-and-backend/architecture-patterns/vendored/ardalis-CleanArchitecture/src/Clean.Architecture.Web/Extensions/ResultExtensions.cs#L10) | Small, typed results become proper HTTP answers, and tests run on a real database container. | jasontaylordev/CleanArchitecture if you want MediatR with role checks in the pipeline. |
| Publish events reliably with an outbox | **kgrzybek/modular-monolith-with-ddd** [`src/BuildingBlocks/Infrastructure/DomainEventsDispatching/DomainEventsDispatcher.cs:12`](../../data-and-backend/architecture-patterns/vendored/modular-monolith-with-ddd/src/BuildingBlocks/Infrastructure/DomainEventsDispatching/DomainEventsDispatcher.cs#L12) | Writes events in the same save as the data, inside your own app. | dapr/dapr if services use different languages and can run a sidecar. |
| Run long jobs that survive crashes | **temporalio/temporal** [`service/history/queues/executable.go:278`](../../data-and-backend/architecture-patterns/vendored/temporal/service/history/queues/executable.go#L278) | A full durable workflow server with retries and a dead letter queue. Run it, do not copy it. | dapr/dapr if you also need state, secrets and pub/sub from one sidecar. |
| Add timeouts, retries and circuit breakers in Go | **dapr/dapr** [`pkg/resiliency/policy.go:199`](../../data-and-backend/architecture-patterns/vendored/dapr/pkg/resiliency/policy.go#L199) | One runner combines all three around any function. | temporalio/temporal common/backoff if you only need deadline-aware retries. |
| Structure a NestJS service with domain-driven design | **Sairyss/domain-driven-hexagon** [`src/libs/ddd/aggregate-root.base.ts:7`](../../data-and-backend/architecture-patterns/vendored/domain-driven-hexagon/src/libs/ddd/aggregate-root.base.ts#L7) | Compact base classes for aggregates, repositories and request transactions. | juicycleff/ultimate-backend only for tenancy ideas, as it is old and has bugs. |
| Model business rules that are easy to test | **ddd-by-examples/library** [`src/main/java/io/pillopl/library/lending/patron/model/PlacingOnHoldPolicy.java:13`](../../data-and-backend/architecture-patterns/vendored/library/src/main/java/io/pillopl/library/lending/patron/model/PlacingOnHoldPolicy.java#L13) | Each rule is a small pure function that returns allowed or a reason. | kgrzybek/modular-monolith-with-ddd for event sourced aggregates in .NET. |

## Every project

### ardalis/CleanArchitecture

**Adapt** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/ardalis-CleanArchitecture/) · [upstream](https://github.com/ardalis/CleanArchitecture)

A .NET solution template with one sample aggregate (Contributor). FastEndpoints classes send commands through a source-generated Mediator, handlers return Ardalis.Result, and an EF Core interceptor publishes domain events after a save.

- **Test host with a real database when Docker exists**: [`tests/Clean.Architecture.FunctionalTests/CustomWebApplicationFactory.cs:10`](https://github.com/ardalis/CleanArchitecture/blob/871e44bb1733ccd087d1ae4d825d1894ab326b09/tests/Clean.Architecture.FunctionalTests/CustomWebApplicationFactory.cs#L10) (upstream) `CustomWebApplicationFactory`. Starts a SQL Server container, falls back to a per-run SQLite file only when Docker is unavailable and the provider is Auto, disposes a half-started container, removes the app's DbContext registrations and re-adds the event interceptor.
- **Result to typed HTTP response mapping**: [`src/Clean.Architecture.Web/Extensions/ResultExtensions.cs:10`](../../data-and-backend/architecture-patterns/vendored/ardalis-CleanArchitecture/src/Clean.Architecture.Web/Extensions/ResultExtensions.cs#L10) `ToCreatedResult`. Groups validation errors by field into a ValidationProblem and keeps typed Results&lt;> unions so OpenAPI knows each status. Sibling methods cover get, update, delete and list.
- **Domain event dispatch after commit**: [`src/Clean.Architecture.Infrastructure/Data/EventDispatcherInterceptor.cs:6`](../../data-and-backend/architecture-patterns/vendored/ardalis-CleanArchitecture/src/Clean.Architecture.Infrastructure/Data/EventDispatcherInterceptor.cs#L6) `EventDispatchInterceptor`. Hooks SavedChangesAsync, so handlers such as email run only once the save has succeeded, and clears events as it dispatches.
- **Paged list endpoint with Link header**: [`src/Clean.Architecture.Web/Contributors/List.cs:59`](../../data-and-backend/architecture-patterns/vendored/ardalis-CleanArchitecture/src/Clean.Architecture.Web/Contributors/List.cs#L59) `AddLinkHeader`. Emits first, prev, next and last links GitHub-style, with a validator that bounds page and per_page.
- Use it to: start a .NET Clean Architecture API; map Result objects to HTTP responses; dispatch EF Core domain events after save; integration test against SQL Server container with SQLite fallback
- Copy with it: `src/Clean.Architecture.Infrastructure/Data/AppDbContext.cs`; `src/Clean.Architecture.Infrastructure/InfrastructureServiceExtensions.cs`; `src/Clean.Architecture.Web/Configurations/MediatorConfig.cs`; `tests/Clean.Architecture.FunctionalTests/DockerEnvironment.cs`; `tests/Clean.Architecture.FunctionalTests/TestDatabaseProvider.cs`
- Needs: Ardalis.SharedKernel; Ardalis.Result; Mediator (source generator); FastEndpoints; EF Core; Testcontainers.MsSql for the tests
- Change: Rename the namespace, replace the Contributor aggregate, remove AllowAnonymous from every endpoint, and add ToConflict or ToForbidden mappings, since every other failed Result becomes a 400.
- Watch out: Events are dispatched after commit with no outbox, so a crash or a failing handler loses them. The sync SaveChanges blocks on the async one. The List endpoint does not pass its cancellation token to the mediator. The name-updated handler emails hard-coded to@test.com addresses. Link URLs come from the request Host header. The test container password is hard-coded.

### boxyhq/saas-starter-kit

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/architecture-patterns/vendored/saas-starter-kit/) · [upstream](https://github.com/boxyhq/saas-starter-kit)

A Next.js Pages Router SaaS starter with teams, invitations, roles, SAML and SCIM through Jackson, API keys, Stripe and Svix webhooks. The local copy has components and lib but not the models, API routes or Prisma schema.

- **One auth setup for six login methods**: [`lib/nextAuth.ts:261`](../../data-and-backend/architecture-patterns/vendored/saas-starter-kit/lib/nextAuth.ts#L261) `getAuthOptions`. Covers password, GitHub, Google, SAML, IdP-initiated SAML and magic link, and makes database sessions work with password login, which NextAuth does not do by itself.
- **Team invitations**: [`pages/api/teams/[slug]/invitations.ts:22`](../../data-and-backend/architecture-patterns/vendored/saas-starter-kit/pages/api/teams/%5Bslug%5D/invitations.ts#L22) `acceptInvitationSchema`. Supports email-bound invites and shareable links limited to email domains, checks expiry and the signed-in email, and sends audit and webhook events.
- **Role change guard**: [`lib/rbac.ts:5`](../../data-and-backend/architecture-patterns/vendored/saas-starter-kit/lib/rbac.ts#L5) `validateMembershipOperation`. Stops members and admins from changing owners or promoting people above themselves, on top of the permission matrix in lib/permissions.ts.
- **Account lockout**: [`lib/accountLock.ts:13`](../../data-and-backend/architecture-patterns/vendored/saas-starter-kit/lib/accountLock.ts#L13) `incrementLoginAttempts`. Counts failures atomically, locks the account and emails an unlock link that expires.
- Use it to: team accounts with roles and invitations in Next.js; SAML single sign-on login; SCIM user provisioning; lock accounts after failed logins; sync Stripe subscriptions by webhook
- Copy with it: `lib/permissions.ts`; `lib/env.ts`; `lib/svix.ts`; `lib/errors.ts`
- Needs: next-auth; @boxyhq/saml-jackson; prisma; stripe; svix; zod
- Change: Take lib/ with the upstream models, API routes and Prisma schema. Turn off email account linking for providers you do not trust, apply the role guard when creating invitations, and compare webhook signatures in constant time.
- Watch out: allowDangerousEmailAccountLinking is on for GitHub, Google and SAML. The invitation route takes the role from the body and only checks permission to create invites. A created subscription is stored as active whatever its status. The Stripe route sends no reply when the signature or secret is missing. The SCIM webhook compares signatures with ===, never checks timestamp age and answers 200 on errors. Unverified-email and locked errors are returned before the password check, so they reveal accounts.

### dapr/dapr

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/architecture-patterns/vendored/dapr/) · [upstream](https://github.com/dapr/dapr)

A Go sidecar that gives apps HTTP and gRPC APIs for calls, pub/sub, state, actors and workflows. The parts read here are its resiliency policies, its outbox and its tracing setup.

- **Timeout, breaker and retry runner**: [`pkg/resiliency/policy.go:199`](../../data-and-backend/architecture-patterns/vendored/dapr/pkg/resiliency/policy.go#L199) `NewRunnerWithOptions`. Wraps one generic operation with a per-attempt timeout, then breaker, then backoff. Disposes results that arrive after the timeout, and treats an open breaker as permanent so it does not retry into it.
- **Outbox without a shared table**: [`pkg/runtime/pubsub/outbox.go:161`](../../data-and-backend/architecture-patterns/vendored/dapr/pkg/runtime/pubsub/outbox.go#L161) `PublishInternal`. Publishes to an internal topic first and adds a marker key to the state transaction. The subscriber forwards the event only once the marker exists, so an aborted transaction never leaks an event, and it rejects ids that are not outbox keys.
- **Retry matching by code range**: [`pkg/resiliency/retry.go:67`](../../data-and-backend/architecture-patterns/vendored/dapr/pkg/resiliency/retry.go#L67) `RetryConditionMatch`. Parses patterns such as single codes and ranges separately for HTTP and gRPC, and retries everything when none is set.
- **Swappable tracer provider**: [`pkg/runtime/trace.go:35`](../../data-and-backend/architecture-patterns/vendored/dapr/pkg/runtime/trace.go#L35) `forwardingTracerProvider`. Lets cached tracers pick up a new provider after a restart in the same process, which the global OpenTelemetry API does only once.
- Use it to: combine timeout, retry and circuit breaker in Go; outbox between a state store and a message broker; configurable retry by status code; swap the OpenTelemetry provider at runtime
- Copy with it: `pkg/resiliency/breaker/circuitbreaker.go`; `pkg/outbox/outbox.go`
- Needs: github.com/dapr/kit; github.com/sony/gobreaker; github.com/cenkalti/backoff; github.com/dapr/components-contrib
- Change: Run Dapr as a sidecar if you want the whole set. To lift the runner, take pkg/resiliency/policy.go with the breaker and retry files and drop the metric hooks and the CRD parsing in resiliency.go.
- Watch out: The timed-out operation keeps running in its goroutine if it ignores the context. PublishInternal removes projection operations from the slice while looping over it, which looks unsafe with more than one. The outbox subscriber waits up to about 10 seconds for the marker and ignores the Subscribe error. The path trie in pkg/config/acl_trie.go returns the first match in insertion order and never backtracks.

### ddd-by-examples/library

**Adapt** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/library/) · [upstream](https://github.com/ddd-by-examples/library)

A Spring app for library book holds. Patron decides through a list of policy functions and returns Either a failure event or success events; Book, a daily sheet and other listeners react to those events.

- **Business rules as policy functions**: [`src/main/java/io/pillopl/library/lending/patron/model/PlacingOnHoldPolicy.java:13`](../../data-and-backend/architecture-patterns/vendored/library/src/main/java/io/pillopl/library/lending/patron/model/PlacingOnHoldPolicy.java#L13) `PlacingOnHoldPolicy`. Each rule is a separate function returning a reasoned rejection or an allowance, so rules can be added, removed and tested alone. Patron.placeOnHold stops at the first rejection.
- **Duplicate hold compensation**: [`src/main/java/io/pillopl/library/lending/book/application/PatronEventsHandler.java:63`](../../data-and-backend/architecture-patterns/vendored/library/src/main/java/io/pillopl/library/lending/book/application/PatronEventsHandler.java#L63) `raiseDuplicateHoldFoundEvent`. When two patrons hold one book, the loser gets a duplicate event that cancels the hold, and a repeat by the same patron is ignored.
- **Optimistic locking in plain SQL**: [`src/main/java/io/pillopl/library/lending/book/infrastructure/BookDatabaseRepository.java:47`](../../data-and-backend/architecture-patterns/vendored/library/src/main/java/io/pillopl/library/lending/book/infrastructure/BookDatabaseRepository.java#L47) `updateOptimistically`. Updates with a version check for each book state class and throws AggregateRootIsStale when no row matched.
- **Event-fed read model**: [`src/main/java/io/pillopl/library/lending/dailysheet/infrastructure/SheetsReadModel.java:37`](../../data-and-backend/architecture-patterns/vendored/library/src/main/java/io/pillopl/library/lending/dailysheet/infrastructure/SheetsReadModel.java#L37) `SheetsReadModel`. Tolerates replays by catching duplicate event ids, and inserts a returned row even if the checkout event never arrived.
- Use it to: model business rules as composable policies in Java; optimistic locking without JPA; build a read model from domain events; resolve conflicting reservations between aggregates
- Copy with it: `src/main/java/io/pillopl/library/lending/patron/model`; `src/main/java/io/pillopl/library/lending/book/model`; `src/main/java/io/pillopl/library/commons`
- Needs: Spring Boot; Spring Data JDBC; Vavr; Lombok; Micrometer
- Change: Copy the shape of the patron model, not the library domain. Put a real event store behind StoreAndForwardDomainEventPublisher and change the sequence syntax (nextval on the table sequence) for your database.
- Watch out: The configured publisher forwards events in memory; the store-and-forward one is not wired and its storage exists only in tests. The read model's hold-cancelled handler lacks @EventListener, so cancelled holds appear to stay active. findBookOnHold ignores its patronId argument. findBookById swallows every exception, so a database error looks like a missing book and triggers an insert.

### jasontaylordev/CleanArchitecture

**Adapt** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/jasontaylordev-CleanArchitecture/) · [upstream](https://github.com/jasontaylordev/CleanArchitecture)

An ASP.NET Core template (todo lists) where MediatR behaviours do validation and authorization, EF Core interceptors stamp audit fields and publish domain events, and minimal API groups are found by reflection.

- **Authorization in the command pipeline**: [`src/Application/Common/Behaviours/AuthorizationBehaviour.cs:8`](../../data-and-backend/architecture-patterns/vendored/jasontaylordev-CleanArchitecture/src/Application/Common/Behaviours/AuthorizationBehaviour.cs#L8) `AuthorizationBehaviour`. Reads [Authorize] on the command itself, so a rule holds whichever endpoint sends it. Any one listed role passes, every policy must pass, and it separates 401 from 403.
- **Audit field stamping**: [`src/Infrastructure/Data/Interceptors/AuditableEntityInterceptor.cs:9`](../../data-and-backend/architecture-patterns/vendored/jasontaylordev-CleanArchitecture/src/Infrastructure/Data/Interceptors/AuditableEntityInterceptor.cs#L9) `AuditableEntityInterceptor`. Covers sync and async saves, uses TimeProvider so tests can fix the clock, and treats a changed owned value object as a change to its parent.
- **Exceptions to problem details**: [`src/Web/Infrastructure/ProblemDetailsExceptionHandler.cs:13`](../../data-and-backend/architecture-patterns/vendored/jasontaylordev-CleanArchitecture/src/Web/Infrastructure/ProblemDetailsExceptionHandler.cs#L13) `ProblemDetailsExceptionHandler`. Maps validation, not found, unauthorized and forbidden exceptions to standard bodies and leaves unknown ones to the default handler, so internals are not leaked here.
- **Endpoint group discovery**: [`src/Web/Infrastructure/WebApplicationExtensions.cs:12`](../../data-and-backend/architecture-patterns/vendored/jasontaylordev-CleanArchitecture/src/Web/Infrastructure/WebApplicationExtensions.cs#L12) `MapEndpoints`. Finds every IEndpointGroup, sets a route prefix and tag. The companion extensions name routes after the handler and refuse anonymous lambdas, which would give broken names.
- Use it to: MediatR authorization pipeline behaviour; stamp created and modified audit fields in EF Core; return RFC problem details from exceptions; auto-register minimal API endpoint groups
- Copy with it: `src/Application/Common/Behaviours/ValidationBehaviour.cs`; `src/Application/Common/Exceptions/ValidationException.cs`; `src/Domain/Common/BaseEntity.cs`; `src/Infrastructure/Data/Interceptors/DispatchDomainEventsInterceptor.cs`; `src/Infrastructure/DependencyInjection.cs`; `src/Web/Infrastructure/EndpointRouteBuilderExtensions.cs`; `src/Web/Infrastructure/IEndpointGroup.cs`; `src/Web/Infrastructure/MethodInfoExtensions.cs`
- Needs: MediatR; FluentValidation; Ardalis.GuardClauses; EF Core; ASP.NET Core Identity
- Change: Install the dotnet template rather than copying, since source files contain #if template switches. Replace the startup database reset with migrations and change the seeded administrator account.
- Watch out: InitialiseAsync deletes and recreates the database each time it is called. The seed creates administrator@localhost with a fixed password. Roles are split on commas without trimming, so 'A, B' never matches B. Domain events are published before the save, so an outside side effect can happen even if the save then fails, and changes made by those handlers are not audit-stamped because the audit interceptor is registered first.

### kgrzybek/modular-monolith-with-ddd

**Adapt** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/modular-monolith-with-ddd/) · [upstream](https://github.com/kgrzybek/modular-monolith-with-ddd)

A .NET modular monolith (meetings, payments, users) where each module has its own schema, outbox, inbox and internal command queue, drained by Quartz jobs. Payments stores aggregates as event streams with SqlStreamStore.

- **Domain events to outbox in one save**: [`src/BuildingBlocks/Infrastructure/DomainEventsDispatching/DomainEventsDispatcher.cs:12`](../../data-and-backend/architecture-patterns/vendored/modular-monolith-with-ddd/src/BuildingBlocks/Infrastructure/DomainEventsDispatching/DomainEventsDispatcher.cs#L12) `DomainEventsDispatcher`. Runs in-process handlers first, then writes a named, serialised notification to the outbox, so both land in the same SaveChanges.
- **Outbox name map check**: [`src/Modules/Meetings/Infrastructure/Configuration/Processing/Outbox/OutboxModule.cs:27`](../../data-and-backend/architecture-patterns/vendored/modular-monolith-with-ddd/src/Modules/Meetings/Infrastructure/Configuration/Processing/Outbox/OutboxModule.cs#L27) `CheckMappings`. Throws at startup if a notification type has no stable name, instead of failing later when a stored row cannot be read.
- **Unprotected endpoint check**: [`src/API/CompanyName.MyMeetings.API/Configuration/Authorization/AuthorizationChecker.cs:9`](../../data-and-backend/architecture-patterns/vendored/modular-monolith-with-ddd/src/API/CompanyName.MyMeetings.API/Configuration/Authorization/AuthorizationChecker.cs#L9) `CheckAllEndpoints`. Lists every controller action that has neither HasPermission nor an explicit NoPermissionRequired, then refuses to start.
- **Event sourced aggregate store**: [`src/Modules/Payments/Infrastructure/AggregateStore/SqlStreamAggregateStore.cs:11`](../../data-and-backend/architecture-patterns/vendored/modular-monolith-with-ddd/src/Modules/Payments/Infrastructure/AggregateStore/SqlStreamAggregateStore.cs#L11) `SqlStreamAggregateStore`. Appends with the aggregate version as expected version, so concurrent edits conflict, and rebuilds aggregates page by page.
- Use it to: transactional outbox in .NET; split a monolith into isolated modules; fail startup when an endpoint has no permission rule; event sourced aggregates on SQL Server
- Copy with it: `src/BuildingBlocks`; `src/Modules/Meetings/Infrastructure/Configuration/Processing`; `src/Database/CompanyName.MyMeetings.Database/Scripts/CreateStructure.sql`
- Needs: Autofac; MediatR; EF Core; Dapper; Quartz; Polly; Newtonsoft.Json; SqlStreamStore; SQL Server
- Change: Copy BuildingBlocks plus one module's Processing folder and rename the schema in its SQL. Remove the #if !DEBUG block in HasPermissionAuthorizationHandler before anything else, and add attempt counts to the outbox and inbox.
- Watch out: HasPermissionAuthorizationHandler returns true for every permission in non-DEBUG builds, so release builds skip permission checks. Outbox and inbox stop at the first failing message and retry it forever, and the outbox has no row lock for several servers. InMemoryEventBus.Publish throws when an event has no subscriber. The inbox prints errors with Console.WriteLine.
- README says otherwise: Permission-based authorization is implemented but switched off by a compile flag in release builds.

### Sairyss/domain-driven-hexagon

**Adapt** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/domain-driven-hexagon/) · [upstream](https://github.com/Sairyss/domain-driven-hexagon)

A small NestJS example (users and wallets) with base classes for entities, aggregates and value objects, a slonik SQL repository, and a request context that carries the request id and the open transaction.

- **SQL repository base with event publishing**: [`src/libs/db/sql-repository.base.ts:24`](../../data-and-backend/architecture-patterns/vendored/domain-driven-hexagon/src/libs/db/sql-repository.base.ts#L24) `SqlRepositoryBase`. Validates aggregates before writing, validates rows with zod on typed reads, turns unique violations into ConflictException, and awaits domain event handlers inside the caller's transaction.
- **Request-scoped transaction**: [`src/libs/application/context/AppRequestContext.ts:13`](../../data-and-backend/architecture-patterns/vendored/domain-driven-hexagon/src/libs/application/context/AppRequestContext.ts#L13) `RequestContextService`. Any repository used in the same request picks up the open transaction without it being passed as an argument, so an event handler's insert rolls back with the original.
- **Aggregate root**: [`src/libs/ddd/aggregate-root.base.ts:7`](../../data-and-backend/architecture-patterns/vendored/domain-driven-hexagon/src/libs/ddd/aggregate-root.base.ts#L7) `AggregateRoot`. Collects events, awaits all handlers through emitAsync so a failing handler fails the command, then clears them.
- **Error interceptor**: [`src/libs/application/interceptors/exception.interceptor.ts:14`](../../data-and-backend/architecture-patterns/vendored/domain-driven-hexagon/src/libs/application/interceptors/exception.interceptor.ts#L14) `ExceptionInterceptor`. Reshapes class-validator errors into one format and puts the correlation id on every error.
- Use it to: DDD base classes in TypeScript; repository with domain events in NestJS; share one database transaction across a request; correlation id on every NestJS error
- Copy with it: `src/libs/ddd`; `src/libs/exceptions`; `src/libs/guard.ts`; `src/libs/utils/convert-props-to-object.util.ts`; `src/libs/application/context/ContextInterceptor.ts`; `.dependency-cruiser.js`
- Needs: @nestjs/common 9; @nestjs/cqrs; @nestjs/event-emitter; nestjs-request-context; slonik 31; nestjs-slonik; zod; oxide.ts
- Change: Fix the insert and paging bugs below, move the context to AsyncLocalStorage that is also opened for queue and CLI entry points, and add an outbox for anything outside the database.
- Watch out: generateInsertQuery uses only models[0], so inserting an array writes one row but publishes events for all. Paginated count is the rows on this page, not the total, and there is no ORDER BY. A nested transaction() call clears the shared connection, so later outer writes leave the transaction. The request id is taken from the request body. Built on NestJS 9.

### temporalio/temporal

**Adapt** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/temporal/) · [upstream](https://github.com/temporalio/temporal)

The Temporal server in Go: a durable workflow engine with history, matching and frontend services. The local copy holds the matching client, schemas and test server, not the history engine.

- **Task retry and dead letter state machine**: [`service/history/queues/executable.go:278`](../../data-and-backend/architecture-patterns/vendored/temporal/service/history/queues/executable.go#L278) `executableImpl`. Sorts errors into drop, expected retry, throttled and unexpected, catches panics, only counts unexpected errors toward the dead letter limit, and picks a backoff per kind. It has a large test file.
- **Deadline-aware retry**: [`common/backoff/retry.go:50`](../../data-and-backend/architecture-patterns/vendored/temporal/common/backoff/retry.go#L50) `ThrottleRetryContext`. Stops early when the next wait would pass the context deadline and uses a slower backoff for resource-exhausted errors.
- **Priority rate limiter**: [`common/quotas/priority_rate_limiter_impl.go:54`](../../data-and-backend/architecture-patterns/vendored/temporal/common/quotas/priority_rate_limiter_impl.go#L54) `NewPriorityRateLimiter`. High-priority requests also use up tokens of lower priorities, so background work slows first. Reservations are cancelled if they cannot be met in time.
- **Poller and backlog balancing**: [`client/matching/loadbalancer.go:315`](../../data-and-backend/architecture-patterns/vendored/temporal/client/matching/loadbalancer.go#L315) `pickReadPartitionWithFewestPolls`. Sends pollers to the partition with the fewest waiting polls, starting at a random one, with writes weighted by backlog headroom.
- Use it to: retry with backoff that respects a deadline in Go; priority rate limiter; per-key mutex; send failing tasks to a dead letter queue; in-process Temporal server for tests
- Copy with it: `client/matching/partition_counts.go`; `temporaltest/server.go`
- Needs: go.temporal.io/server; golang.org/x/time/rate; google.golang.org/grpc
- Change: For durable workflows run the server and use an SDK. Copy only the small packages: common/backoff, common/quotas and common/locks. For executable.go, keep the error sorting and replace Temporal's metrics, namespace and scheduler types.
- Watch out: The priority limiter panics on an unknown priority and the per-key mutex panics when unlocking an unknown key. executable.go is tied to many internal packages. The test server sleeps 100 ms and is for tests only.

### event-catalog/eventcatalog

**Reference only** · `BUSL-1.1` · link only · [upstream](https://github.com/event-catalog/eventcatalog)

A documentation platform for event-driven systems: Markdown files with front matter describe events, services and domains. The monorepo also has an SDK, a linter and a schema diff package.

- **JSON Schema structural diff**: [`packages/diff/src/json-schema/compare.ts:19`](https://github.com/event-catalog/eventcatalog/blob/f33485ac14b187b363e771523120ccebe8f5d1c3/packages/diff/src/json-schema/compare.ts#L19) (upstream) `compareJsonSchemas`. Labels each change as widened, narrowed, tightened or loosened with its JSON pointer, follows local refs with a cycle guard, and treats adding a field to a closed object as its own case.
- **Cross-file reference checker**: [`packages/linter/src/validators/reference-validator.ts:120`](https://github.com/event-catalog/eventcatalog/blob/f33485ac14b187b363e771523120ccebe8f5d1c3/packages/linter/src/validators/reference-validator.ts#L120) (upstream) `buildResourceIndex`. Indexes every resource by type, id and version first, so broken references in front matter can be reported by field name.
- Use it to: detect breaking changes between JSON Schemas; check references between docs files; document events, services and domains; publish an architecture catalog site
- Needs: Node.js
- Change: Run it as a separate docs site or use its npm packages under their licence. To build your own schema diff, take only the idea of a fixed list of change kinds.
- Watch out: BUSL-1.1 is not an open source licence, so do not copy code and read its terms before production use. The schema diff only follows refs that start with #/ and treats an unresolved ref as an always-true schema.

### farid-labs/modular-architecture-laravel

**Reference only** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/modular-architecture-laravel/) · [upstream](https://github.com/farid-labs/modular-architecture-laravel)

A Laravel API with Users, Workspace and Notifications modules. Each has DTOs, readonly entities, a repository over Eloquent and one service class that checks membership and fires events.

- **Workspace service with membership checks**: [`Modules/Workspace/Application/Services/WorkspaceService.php:34`](https://github.com/farid-labs/modular-architecture-laravel/blob/333ea2c4c970440d22986e48f2b9b0b78f661873/Modules/Workspace/Application/Services/WorkspaceService.php#L34) (upstream) `WorkspaceService`. Shows where checks belong in this layout: most project, task and comment methods confirm the caller is a workspace member before touching data.
- **Upload value object**: [`Modules/Workspace/Domain/ValueObjects/AttachmentUpload.php:23`](../../data-and-backend/architecture-patterns/vendored/modular-architecture-laravel/Modules/Workspace/Domain/ValueObjects/AttachmentUpload.php#L23) `AttachmentUpload`. Checks the upload succeeded and allow-lists the detected MIME type rather than the client's claim, and derives the extension from content.
- **Cross-module notification listener**: [`Modules/Workspace/Infrastructure/Listeners/SendTaskNotificationListener.php:23`](https://github.com/farid-labs/modular-architecture-laravel/blob/333ea2c4c970440d22986e48f2b9b0b78f661873/Modules/Workspace/Infrastructure/Listeners/SendTaskNotificationListener.php#L23) (upstream) `SendTaskNotificationListener`. Turns task events into a notification DTO sent through the other module's service, with a logged exit when the workspace is missing.
- Use it to: organise a Laravel app into modules; validate uploaded files with value objects; workspace, project and task API in Laravel; send notifications from domain events
- Copy with it: `Modules/Workspace`; `Modules/Notifications`; `Modules/Users`; `config/modules.php`
- Needs: Laravel; Laravel Sanctum; Carbon
- Change: Use it for folder layout. If you take WorkspaceService, add a membership check to uploads, replace the policy placeholder and split the class.
- Watch out: uploadAttachmentsToTask has no membership check and its form request allows everyone, so a signed-in user who knows a task id appears able to attach files to it. TaskPolicy ends in return true, marked as a placeholder, and attachment view always returns true. Uploads are not in a transaction, so a failure midway leaves earlier files. Domain value objects depend on Laravel's UploadedFile. WorkspaceService is 993 lines.
- README says otherwise: It presents enterprise-grade layering, but the task policies are placeholders that allow everything.

### juicycleff/ultimate-backend

**Reference only** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/ultimate-backend/) · [upstream](https://github.com/juicycleff/ultimate-backend)

NestJS 7 multi-tenant SaaS services with GraphQL, gRPC and CQRS. The working code is in upstream libs/ and apps/; the local copy only holds small app modules and Casbin config.

- **GraphQL filter to Mongo query parser**: [`libs/repo-orm/src/utils/mongo-parser.utils.ts:266`](https://github.com/juicycleff/ultimate-backend/blob/0ae62a4b894c0e46baf75228ec88fae98f6abe06/libs/repo-orm/src/utils/mongo-parser.utils.ts#L266) (upstream) `GraphqlMongoParser`. Turns nested _AND, _OR and comparison operators into a Mongo filter with dotted paths, and accepts custom keywords and resolvers.
- **Per-tenant database choice**: [`libs/core/src/mutiltenancy/service/mongo-multitenant-config.service.ts:16`](https://github.com/juicycleff/ultimate-backend/blob/0ae62a4b894c0e46baf75228ec88fae98f6abe06/libs/core/src/mutiltenancy/service/mongo-multitenant-config.service.ts#L16) (upstream) `MongoMultiTenantConfigService`. Request scoped. Supports a separate database per tenant, a shared database, or a mix, with an optional host of its own per tenant.
- **Tenant lookup from the request**: [`libs/core/src/mutiltenancy/build-tenant-info.helper.ts:4`](https://github.com/juicycleff/ultimate-backend/blob/0ae62a4b894c0e46baf75228ec88fae98f6abe06/libs/core/src/mutiltenancy/build-tenant-info.helper.ts#L4) (upstream) `BuildTenantInfoHelper`. One place that reads the tenant from domain, header, query, cookie or path, chosen by config.
- **Stripe subscription command**: [`apps/service-billing/src/billings/cqrs/command/handlers/subscription/create-subscription.handler.ts:14`](https://github.com/juicycleff/ultimate-backend/blob/0ae62a4b894c0e46baf75228ec88fae98f6abe06/apps/service-billing/src/billings/cqrs/command/handlers/subscription/create-subscription.handler.ts#L14) (upstream) `CreateSubscriptionHandler`. Checks for a card, applies coupon and trial, puts the tenant in Stripe metadata, then publishes an event.
- Use it to: resolve the tenant of a request; one Mongo database per tenant in NestJS; turn GraphQL filter input into a Mongo query; create a Stripe subscription with a coupon and trial
- Needs: @nestjs/common 7; mongodb 3.6; stripe 7; @nestjs/cqrs
- Change: Borrow the tenancy design and the filter parser idea, then rewrite on current NestJS and Mongo drivers. Check the tenant against the signed-in user, and add the tenant to every query and cache key.
- Watch out: findManyById adds no tenant filter, and find() lets the caller's conditions override the tenant id. findById returns the cached value even when it is a miss, so it may never reach the database. The invite handler pushes the Member class instead of the new member, reads a name from a null tenant and gives the inviter the owner role. The filter parser turns strings such as 2020 into dates. Tenant ids from headers are not verified in the helper. Dependencies are several major versions old and many specs are stubs.

### serverless/serverless

**Reference only** · `Serverless customer agreement` · link only · [upstream](https://github.com/serverless/serverless)

The Serverless Framework v4 CLI. It turns a YAML service into CloudFormation, packages functions, uploads artifacts to S3 and deploys.

- **Skip unchanged deployments**: [`packages/serverless/lib/plugins/aws/deploy/lib/check-for-changes.js:53`](https://github.com/serverless/serverless/blob/06864f54e54ef9a3f77ac844f49e915373657469/packages/serverless/lib/plugins/aws/deploy/lib/check-for-changes.js#L53) (upstream) `checkIfDeploymentIsNecessary`. Compares SHA-256 hashes of a normalised template, state file and zips with metadata on the last upload, and also checks function modified dates to spot failed or manual changes.
- Use it to: deploy AWS Lambda from YAML; skip a deploy when nothing changed; package functions for Lambda
- Needs: AWS SDK; Node.js
- Change: Use the CLI if its customer agreement fits. Otherwise use the same idea in your own deploy script: hash normalised inputs and keep the hash as object metadata.
- Watch out: The licence file only points to a customer agreement, so code must not be copied. Change detection is given up when lambda:GetFunction is denied, and it reads whole zip files into memory.

### thangchung/go-coffeeshop

**Reference only** · `MIT` · [local copy](../../data-and-backend/architecture-patterns/vendored/go-coffeeshop/) · [upstream](https://github.com/thangchung/go-coffeeshop)

Five Go services for a coffee shop. The counter service takes orders over gRPC, saves them with sqlc, and publishes to barista and kitchen services over RabbitMQ, which reply when an item is ready.

- **RabbitMQ consumer**: [`pkg/rabbitmq/consumer/consumer.go:72`](../../data-and-backend/architecture-patterns/vendored/go-coffeeshop/pkg/rabbitmq/consumer/consumer.go#L72) `StartConsumer`. Declares a durable exchange, queue and binding, sets prefetch, and runs a configurable pool of workers with manual acknowledgement.
- **Order aggregate**: [`internal/counter/domain/order.go:37`](../../data-and-backend/architecture-patterns/vendored/go-coffeeshop/internal/counter/domain/order.go#L37) `CreateOrderFrom`. Prices come from the product service rather than the request, and each line raises its own event for the right station.
- **Dependency wiring example**: [`internal/counter/app/wire.go:23`](../../data-and-backend/architecture-patterns/vendored/go-coffeeshop/internal/counter/app/wire.go#L23) `InitApp`. Shows compile-time injection for one service: database, broker, gRPC client, use case and handlers in one place.
- Use it to: lay out Go microservices with Wire; RabbitMQ consumer worker pool in Go; gRPC plus event driven order flow; sqlc repository with transactions
- Copy with it: `pkg/rabbitmq/rabbitmq.go`; `pkg/rabbitmq/publisher/publisher.go`; `internal/counter/app`; `internal/counter/infras`; `internal/pkg`
- Needs: github.com/rabbitmq/amqp091-go; github.com/google/wire; google.golang.org/grpc; sqlc generated code; PostgreSQL
- Change: Copy the layout. For the consumer, return when the channel closes and reconnect; for handlers, roll back on every error and publish through an outbox.
- Watch out: After the channel closes, StartConsumer waits on a channel nobody writes to, so it hangs instead of reconnecting. Failed handlers return without rolling back the transaction, leaking connections. PlaceOrder ignores publish errors, so an order can be saved and never made. Apply matches by item type, so an order with two of one item never completes. Orders are joined on 32 bits of the UUID. The broker URL is logged on connection failure. The only Go test in the repo is one tiny file.

---
[← Architecture Patterns](./README.md) · [All best parts](../../BEST-PARTS.md)
