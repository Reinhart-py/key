# Best Parts: Multi-Tenant SaaS Starters & Reference Apps

What to reuse from each project, found by reading its code. 16 projects: 6 reuse as is, 7 adapt, 3 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Start a Next.js SaaS with sign-in and working Stripe billing | **openstarterkit/nextjs-saas-starter-kit** [`src/app/api/webhooks/stripe/route.ts:160`](../../saas-and-billing/saas/examples/nextjs-saas-starter-kit/src/app/api/webhooks/stripe/route.ts#L160) | Of the plain Next.js starters read here, the only one that stores subscriptions. It waits for slow payments, handles refunds and turns it all into one access answer. | Take wasp-lang/open-saas for several payment companies or credits. next-forge and ixartz/SaaS-Boilerplate have no stored subscriptions. |
| Process payment webhooks safely when they repeat or arrive late | **wasp-lang/open-saas** [`template/app/src/payment/subscription.ts:40`](../../saas-and-billing/saas/vendored/open-saas/template/app/src/payment/subscription.ts#L40) | Fetches the current state from the payment company on every event, so order does not matter, and records each one-off event id once. | openstarterkit's webhook is easier to drop into plain Next.js but trusts the event contents. |
| Keep each customer's data separate with teams, roles and invitations | **apptension/saas-boilerplate** [`packages/backend/apps/multitenancy/middleware.py:113`](../../saas-and-billing/saas/vendored/apptension-saas-boilerplate/packages/backend/apps/multitenancy/middleware.py#L113) | Checks accepted membership on every request and has roles, permissions and signed invitations in code you own (Django). | In a Next.js and Payload project use payloadcms/payload's tenant plugin. The Clerk-based starters leave teams to Clerk. |
| Run background jobs without a separate queue server | **payloadcms/payload** [`packages/payload/src/queues/operations/runJobs/index.ts:85`](../../saas-and-billing/saas/vendored/payload/packages/payload/src/queues/operations/runJobs/index.ts#L85) | Uses your existing database, recovers jobs from crashed workers and limits jobs that must not overlap. | If you do not use Payload, copy the claim-by-expiry idea into your own SQL. |
| Build an admin panel with tables, filters and forms | **refinedev/refine** [`packages/core/src/hooks/data/useUpdate.ts:169`](../../saas-and-billing/saas/vendored/refine/packages/core/src/hooks/data/useUpdate.ts#L169) | Covers lists, edits, undo and caching for any API once you write one data provider. | For only a filterable table in Next.js, copy Kiranism/next-shadcn-dashboard-starter's use-data-table hook. |
| Show bookable times across time zones | **calcom/cal.com** [`packages/features/schedules/lib/date-ranges.ts:226`](../../saas-and-billing/saas/vendored/cal.com/packages/features/schedules/lib/date-ranges.ts#L226) | Handles clock changes, date overrides, days off and common free time, with tests to copy. | No other project here does scheduling. |
| Start a Python API with a React front end | **fastapi/full-stack-fastapi-template** [`backend/app/api/deps.py:30`](../../saas-and-billing/saas/vendored/full-stack-fastapi-template/backend/app/api/deps.py#L30) | Small and readable, with sign-in, settings and a typed client generated from the API. | Choose apptension/saas-boilerplate when you need teams and billing in Python from the start. |
| Send webhooks to your customers | **vercel/next-forge** [`packages/webhooks/lib/svix.ts:8`](../../saas-and-billing/saas/vendored/next-forge/packages/webhooks/lib/svix.ts#L8) | A few lines give each organisation delivery, retries and a portal through Svix. | Without Svix you must build signing and retries yourself; no copyable version was read in this group. |

## Every project

### epicweb-dev/epic-stack

**Reuse as is** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/epic-stack/) · [upstream](https://github.com/epicweb-dev/epic-stack)

React Router app on Express with Prisma and SQLite. Hand-written auth with sessions in the database, one verification system for sign-up, reset, email change and 2FA, and a cache that forwards writes to the primary LiteFS node.

- **Safe remote file download**: [`app/utils/download.server.ts:144`](../../saas-and-billing/saas/vendored/epic-stack/app/utils/download.server.ts#L144) `assertSafeRemoteUrl`. HTTPS only, refuses private and reserved IPv4 and IPv6 including mapped and NAT64 forms, checks every DNS answer. downloadFile follows redirects by hand, with a time limit and a size cap while streaming.
- **2FA-aware sign-in**: [`app/routes/_auth/login.server.ts:17`](../../saas-and-billing/saas/vendored/epic-stack/app/routes/_auth/login.server.ts#L17) `handleNewSession`. Keeps the session id in a separate verify cookie until the code passes, checks that the session belongs to the target user, and shouldRequestTwoFA asks again after two hours for sensitive pages.
- **One verification flow for every code**: [`app/routes/_auth/verify.server.ts:76`](../../saas-and-billing/saas/vendored/epic-stack/app/routes/_auth/verify.server.ts#L76) `prepareVerification`. Same TOTP table serves onboarding, reset, email change and 2FA; codes avoid 0, O and I, an upsert cancels the older code, and email codes are deleted once used.
- **Two-level cache**: [`app/utils/cache.server.ts:42`](../../saas-and-billing/saas/vendored/epic-stack/app/utils/cache.server.ts#L42) `cache`. SQLite store for cachified that keeps buffers, rebuilds a corrupt database file, and sends writes from replicas to the primary; an LRU version sits beside it.
- Use it to: download a remote image without SSRF; two-factor step before a session is active; SQLite cache with stale-while-revalidate; email verification codes; role and permission checks in React Router
- Copy with it: `app/utils/download.server.test.ts`; `app/utils/auth.server.ts`; `app/utils/permissions.server.ts`; `app/utils/user.ts`; `app/utils/totp.server.ts`; `app/utils/session.server.ts`; `app/utils/verification.server.ts`; `server/index.ts`; `prisma/schema.prisma`
- Needs: react-router; express; @prisma/client; @epic-web/cachified; @epic-web/totp; lru-cache; remix-utils; node:sqlite
- Change: download.server.ts copies out alone. For auth take the _auth routes and the listed utils together. Replace the Fly.io client IP header in server/index.ts with your proxy's.
- Watch out: The download check resolves DNS and then fetch resolves again, so a fast-changing DNS record can still slip through. The cache treats stored 0, false and empty string as a miss. A 2FA code is not marked used, so it works again within its period. trust proxy is true and the rate limiter trusts fly-client-ip, which anyone can send when not on Fly. Unknown usernames return faster than wrong passwords.

### fastapi/full-stack-fastapi-template

**Reuse as is** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/full-stack-fastapi-template/) · [upstream](https://github.com/fastapi/full-stack-fastapi-template)

FastAPI and SQLModel backend with a React front end that uses a client generated from the OpenAPI schema. Auth is a bearer JWT checked in a dependency; settings refuse placeholder secrets outside development.

- **Login check that hides unknown emails and upgrades hashes**: [`backend/app/crud.py:45`](../../saas-and-billing/saas/vendored/full-stack-fastapi-template/backend/app/crud.py#L45) `authenticate`. Runs a dummy Argon2 verification when the email does not exist so timing does not reveal accounts, and stores a new hash when an old bcrypt one verifies.
- **Auth and session dependencies**: [`backend/app/api/deps.py:30`](../../saas-and-billing/saas/vendored/full-stack-fastapi-template/backend/app/api/deps.py#L30) `get_current_user`. Annotated dependencies for session, current user and superuser, pinned to one JWT algorithm, reloading the user on each request so a disabled account stops working at once.
- **Settings with a startup guard**: [`backend/app/core/config.py:15`](../../saas-and-billing/saas/vendored/full-stack-fastapi-template/backend/app/core/config.py#L15) `Settings`. Raises at startup if the secret key, database password or first admin password is still the placeholder, and rewrites postgres:// addresses to the psycopg driver.
- **Typed client generation settings**: [`frontend/openapi-ts.config.ts:1`](../../saas-and-billing/saas/vendored/full-stack-fastapi-template/frontend/openapi-ts.config.ts#L1) `defineConfig`. Turns the API's OpenAPI file into one service class per tag with clean method names; scripts/generate-client.sh dumps the schema without starting a server.
- Use it to: FastAPI login with JWT; upgrade old password hashes on login; refuse to start with default secrets; generate a TypeScript client from FastAPI; password reset by email in FastAPI
- Copy with it: `backend/app/core/security.py`; `backend/app/core/db.py`; `backend/app/models.py`; `backend/app/utils.py`; `backend/app/email-templates`; `scripts/generate-client.sh`
- Needs: python 3.14 syntax; fastapi; sqlmodel; pydantic-settings; pyjwt; pwdlib with argon2 and bcrypt; psycopg; emails; jinja2; @hey-api/openapi-ts
- Change: Start a project from it. Add rate limits on login, a refresh or revocation scheme, and move the browser token out of localStorage if XSS worries you.
- Watch out: deps.py uses 'except A, B:' without brackets, which only parses on Python 3.14 or later. Access tokens last 8 days and cannot be revoked, even after a password reset. Reset tokens last 48 hours, carry no purpose claim and can be reused until they expire. The new-account email contains the plain password. No login rate limit. The front end treats every 403 as signed out.

### ixartz/Next-js-Boilerplate

**Reuse as is** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/Next-js-Boilerplate/) · [upstream](https://github.com/ixartz/Next-js-Boilerplate)

Next.js starter whose strongest part is its test and tooling setup: unit tests in Node, component tests in real Chromium and end-to-end tests against an in-memory Postgres. Sign-in is Clerk.

- **End-to-end tests with no external database**: [`playwright.config.ts:2`](../../saas-and-billing/saas/vendored/Next-js-Boilerplate/playwright.config.ts#L2) `defineConfig`. Starts the app on its own port together with an in-memory PGlite server and migrations, so tests need no Docker or shared database.
- **Split unit and browser component tests**: [`vitest.config.ts:4`](../../saas-and-billing/saas/vendored/Next-js-Boilerplate/vitest.config.ts#L4) `defineConfig`. Runs plain tests in Node and component tests in real Chromium as two projects of one command, and only exposes NEXT_PUBLIC variables to the browser side.
- **Proxy with bot check before sign-in**: [`src/proxy.ts:34`](../../saas-and-billing/saas/vendored/Next-js-Boilerplate/src/proxy.ts#L34) `proxy`. Rejects bots first, then runs Clerk only where needed, then translation routing, in one readable file.
- **Atomic counter route**: [`src/app/api/counter/route.ts:10`](../../saas-and-billing/saas/vendored/Next-js-Boilerplate/src/app/api/counter/route.ts#L10) `PUT`. Small example of a validated body and an upsert that increments in the database instead of read-then-write.
- Use it to: Vitest setup with real browser component tests; Playwright tests against an in-memory Postgres; Next.js proxy with bot check and login; Next.js project configuration
- Copy with it: `src/libs/Arcjet.ts`; `src/libs/Env.ts`; `src/libs/DB.ts`; `package.json`
- Needs: next; vitest; @playwright/test; @electric-sql/pglite-socket; @clerk/nextjs; @arcjet/next
- Change: Copy the two test configs and the matching package.json scripts into your app, then change the port and the migrate command.
- Watch out: The counter route trusts an x-e2e-random-id header in production too, so any caller can choose the row. The proxy matcher skips API routes, so they get no bot or sign-in check there. Playwright runs Firefox only in CI.
- README says otherwise: Catalogue text says Auth.js; the code uses Clerk.

### Kiranism/next-shadcn-dashboard-starter

**Reuse as is** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/next-shadcn-dashboard-starter/) · [upstream](https://github.com/Kiranism/next-shadcn-dashboard-starter)

Admin dashboard starter for Next.js and shadcn. The best code is a data-table layer that keeps page, sort and filters in the URL and parses them back against a list of allowed columns.

- **Table state hook tied to the URL**: [`src/hooks/use-data-table.ts:75`](../../saas-and-billing/saas/vendored/next-shadcn-dashboard-starter/src/hooks/use-data-table.ts#L75) `useDataTable`. Debounces filter typing but throws the draft away if the URL changed meanwhile (back button), resets to page 1 on filter change, and switches to server mode when a page count is given.
- **Filter and sort parser**: [`src/lib/data-table-parsers.ts:207`](../../saas-and-billing/saas/vendored/next-shadcn-dashboard-starter/src/lib/data-table-parsers.ts#L207) `getDataTableQuery`. Accepts only known column ids and operators, supports quoted list values, and round-trips, so server code gets a clean query from an untrusted URL.
- **Column filter codec**: [`src/lib/data-table-parsers.ts:64`](../../saas-and-billing/saas/vendored/next-shadcn-dashboard-starter/src/lib/data-table-parsers.ts#L64) `parseColumnFilter`. Compact readable format such as an operator prefix before the value, with safe handling of commas and quotes; useful even without the table.
- Use it to: data table with filters in the URL; server-side table sorting and paging; parse table filters from query parameters safely; shareable filtered table links
- Copy with it: `src/lib/data-table-utils.ts`; `src/lib/data-table-filters.ts`; `src/lib/data-table-features.ts`; `src/lib/data-table-types.ts`; `src/hooks/use-debounced-callback.ts`; `src/components/data-table`
- Needs: next; react; @tanstack/react-table; nuqs; zod
- Change: Copy the hook, the data-table lib files and the table components together, then turn getDataTableQuery's result into your own database query.
- Watch out: No upper limit on rows per page was seen in the parser, so cap it on the server. The hook uses the newer useTable and features API of TanStack Table, so an older installed version will not fit.
- README says otherwise: Billing is one page that shows Clerk's ready-made pricing table; there is no billing code of its own. Treat it as a dashboard interface.

### openstarterkit/nextjs-saas-starter-kit

**Reuse as is** · `MIT` · [local copy](../../saas-and-billing/saas/examples/nextjs-saas-starter-kit/) · [upstream](https://github.com/openstarterkit/nextjs-saas-starter-kit)

Next.js starter with Better Auth, Prisma and Stripe. Webhooks write Subscription and Purchase rows, one helper turns those rows into an entitlement, and the auth config closes the ways around two-factor sign-in.

- **Stripe webhook that grants and revokes access**: [`src/app/api/webhooks/stripe/route.ts:160`](../../saas-and-billing/saas/examples/nextjs-saas-starter-kit/src/app/api/webhooks/stripe/route.ts#L160) `handleOneTimeCheckout`. Does not grant on checkout.session.completed while payment_status is unpaid (SEPA, ACH), waits for async_payment_succeeded, keys the purchase on the PaymentIntent id so replays do nothing, and only revokes on a full refund. The subscription handlers read the period dates and invoice parent from their new places in recent Stripe API versions.
- **Entitlement and trial rules**: [`src/lib/billing.ts:17`](../../saas-and-billing/saas/examples/nextjs-saas-starter-kit/src/lib/billing.ts#L17) `getEntitlement`. Returns lifetime, subscription or free in one typed result, and treats PAST_DUE and UNPAID as still managed by Stripe so checkout cannot create a second subscription. trialDaysFor in the same file gives one trial per customer because cancelled rows stay.
- **Checkout session route**: [`src/app/api/checkout/route.ts:9`](../../saas-and-billing/saas/examples/nextjs-saas-starter-kit/src/app/api/checkout/route.ts#L9) `POST`. Checks the client's price id against active Plan rows, blocks a second subscription or a second lifetime purchase, omits quantity for metered prices and copies metadata to the PaymentIntent for refunds.
- **Rule that stops Google sign-in from skipping 2FA**: [`src/lib/account-linking.ts:31`](../../saas-and-billing/saas/examples/nextjs-saas-starter-kit/src/lib/account-linking.ts#L31) `refusesAutomaticLink`. Automatic linking by verified email would let whoever controls that Google address enter a 2FA account without a code. This refuses only that case; auth.ts shows how to feed it the live session.
- Use it to: handle Stripe subscription and one-time webhooks; decide what plan a user is entitled to; create Stripe checkout with one trial per customer; stop OAuth account linking from bypassing 2FA; Better Auth setup for Next.js
- Copy with it: `prisma/schema.prisma`; `src/auth.ts`; `src/lib/rate-limit.ts`; `src/app/api/webhooks/stripe/route.test.ts`; `src/lib/billing.test.ts`
- Needs: next; better-auth; @prisma/client; stripe; zod; PostgreSQL
- Change: Map your prices to Plan rows and replace the email calls. For a team product, move Subscription and Purchase from userId to an organisation id. Decide in your own gate whether PAST_DUE and UNPAID keep access.
- Watch out: Billing belongs to a single user; the code read has no organisations. Webhook handlers find then upsert without a transaction or an event id table, so two simultaneous deliveries could both send the confirmation email. subscription.updated writes the event payload as is, so a late event can overwrite newer state. A checkout whose price has no Plan row is silently acknowledged. getEntitlement counts UNPAID as a live subscription. Two parallel checkouts by a new user can create two Stripe customers.

### t3-oss/create-t3-app

**Reuse as is** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/create-t3-app/) · [upstream](https://github.com/t3-oss/create-t3-app)

Command-line scaffolder that copies template files chosen by your answers (auth, ORM, router, linter). The value is in the templates: tRPC server setup, React Server Component helpers and environment validation.

- **tRPC server core with auth**: [`cli/template/extras/src/server/api/trpc-app/with-better-auth-db.ts:122`](../../saas-and-billing/saas/vendored/create-t3-app/cli/template/extras/src/server/api/trpc-app/with-better-auth-db.ts#L122) `protectedProcedure`. Narrows the session to non-null for typed handlers, returns flattened Zod errors to the client, and adds a random delay in development so request waterfalls show up.
- **tRPC provider for client components**: [`cli/template/extras/src/trpc/react.tsx:41`](../../saas-and-billing/saas/vendored/create-t3-app/cli/template/extras/src/trpc/react.tsx#L41) `TRPCReactProvider`. New query client per server render but one in the browser, which avoids leaking one user's cache to another; streams batched replies.
- **tRPC in server components**: [`cli/template/extras/src/trpc/server.ts:3`](../../saas-and-billing/saas/vendored/create-t3-app/cli/template/extras/src/trpc/server.ts#L3) `createHydrationHelpers`. Calls procedures directly without HTTP, caches context and query client per request, and hydrates pending queries on the client.
- **Template picker**: [`cli/src/installers/trpc.ts:8`](../../saas-and-billing/saas/vendored/create-t3-app/cli/src/installers/trpc.ts#L8) `trpcInstaller`. Shows the pattern of picking one prebuilt file per option combination rather than editing code with string replacement.
- Use it to: tRPC setup for Next.js app router; share tRPC cache between server and client components; validate environment variables at build; scaffold a typed Next.js app; protected tRPC procedure
- Copy with it: `cli/template/extras/src/trpc/query-client.ts`; `cli/template/extras/src/server/api/root.ts`; `cli/template/extras/src/env/with-better-auth-db.js`; `cli/src/installers`
- Needs: next; @trpc/server; @trpc/client; @trpc/react-query; @tanstack/react-query; superjson; zod; @t3-oss/env-nextjs
- Change: Run npm create t3-app instead of copying by hand. In an existing app, copy the four template files and fix the ~/ alias.
- Watch out: Timing middleware logs every procedure to the console in production too. The GitHub client id and secret are required by the environment schema even if you drop GitHub sign-in. No rate limits, roles or tenant scope.

### apptension/saas-boilerplate

**Adapt** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/apptension-saas-boilerplate/) · [upstream](https://github.com/apptension/saas-boilerplate)

Django and GraphQL backend where each request resolves a tenant lazily after checking accepted membership. Permissions are declared per app and seeded into role templates; billing runs on Stripe subscription schedules through dj-stripe.

- **Tenant resolver for GraphQL requests**: [`packages/backend/apps/multitenancy/middleware.py:113`](../../saas-and-billing/saas/vendored/apptension-saas-boilerplate/packages/backend/apps/multitenancy/middleware.py#L113) `TenantUserRoleMiddleware`. Only sets the tenant when the user has an accepted membership, refuses password sessions on tenants that enforce SSO, never treats a generic id argument as the tenant id, and loads tenant and role lazily.
- **Permission registry with role templates**: [`packages/backend/apps/multitenancy/permissions.py:33`](../../saas-and-billing/saas/vendored/apptension-saas-boilerplate/packages/backend/apps/multitenancy/permissions.py#L33) `register_app_permissions`. Each Django app declares its own permission codes, categories and extra role grants; they are found by importing apps.*.permissions, seeded with update_or_create and turned into Owner, Admin and Member roles per tenant.
- **Invitation token**: [`packages/backend/apps/multitenancy/tokens.py:10`](../../saas-and-billing/saas/vendored/apptension-saas-boilerplate/packages/backend/apps/multitenancy/tokens.py#L10) `TenantInvitationTokenGenerator`. Reuses Django's reset-token HMAC, binds the token to the email and membership row, compares in constant time, accepts rotated secrets and expires by setting.
- **Subscription schedule service**: [`packages/backend/apps/finances/services/subscriptions.py:31`](../../saas-and-billing/saas/vendored/apptension-saas-boilerplate/packages/backend/apps/finances/services/subscriptions.py#L31) `create_schedule`. Starts every tenant on a free price through a schedule and syncs the Stripe reply into dj-stripe models, so later plan changes are schedule phases instead of ad hoc edits.
- Use it to: multi-tenant Django membership check; role-based permissions registry in Django; tenant invitation token; Stripe subscription schedules with dj-stripe; GraphQL tenant context middleware
- Copy with it: `packages/backend/apps/multitenancy`; `packages/backend/apps/finances`; `packages/backend/common/acl`; `packages/backend/common/graphql/acl`
- Needs: Django; graphene-django; graphql-relay; dj-stripe; six; PostgreSQL
- Change: Lift the multitenancy app with common/acl first. Remove the apps.sso import in the middleware if you do not take SSO. Rewrite the finance webhooks for your Stripe API version.
- Watch out: _load_app_permission_modules swallows ImportError and every other exception, so a broken permissions file silently drops its permissions. The payment-failure webhook reads invoice.subscription at the top level, which recent Stripe API versions moved, and then does an unguarded get. Phase helpers index phases[0] and raise when no phase is left.

### calcom/cal.com

**Adapt** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/cal.diy/) · [core code](../../saas-and-billing/saas/vendored/cal.com/) · [upstream](https://github.com/calcom/cal.diy)

Scheduling engine from the community edition (cal.diy). It expands weekly hours and overrides into date ranges in the organiser's time zone, subtracts busy time, intersects several people and cuts the result into slots.

- **Working hours to date ranges**: [`packages/features/schedules/lib/date-ranges.ts:226`](../../saas-and-billing/saas/vendored/cal.com/packages/features/schedules/lib/date-ranges.ts#L226) `buildDateRanges`. Corrects the hour shift on daylight-saving days, applies travel time zones by date, lets a date override replace that day's hours (a zero-length override blocks the day), treats 23:59 as midnight and removes out-of-office days.
- **Common free time and busy-time removal**: [`packages/features/schedules/lib/date-ranges.ts:354`](../../saas-and-billing/saas/vendored/cal.com/packages/features/schedules/lib/date-ranges.ts#L354) `intersect`. Sorted two-pointer intersection across any number of people with cached timestamps and early exit. subtract in the same file removes busy blocks and keeps extra fields on the range.
- **Slot generator**: [`packages/features/schedules/lib/slots.ts:232`](../../saas-and-billing/saas/vendored/cal.com/packages/features/schedules/lib/slots.ts#L232) `getSlots`. Applies minimum notice, rounds starts in the viewer's time zone so half-hour offsets such as India work, avoids duplicate or overlapping starts across ranges and marks out-of-office slots.
- **Weighted round-robin host picker**: [`packages/features/bookings/lib/getLuckyUser.ts:156`](../../saas-and-billing/saas/vendored/cal.com/packages/features/bookings/lib/getLuckyUser.ts#L156) `LuckyUserService`. Picks the host furthest below their weighted share, with calibration so new hosts and people back from leave are not flooded, then falls back to priority and least recently booked.
- Use it to: generate bookable time slots; weekly working hours with date overrides and time zones; find common free time between people; round-robin assign meetings fairly; subtract busy times from availability
- Copy with it: `packages/features/schedules/lib/date-ranges.test.ts`; `packages/features/schedules/lib/slots.test.ts`; `packages/prisma/schema.prisma`
- Needs: dayjs with utc, timezone, minMax and isBetween plugins; Prisma types (Availability)
- Change: Copy date-ranges.ts and slots.ts with their tests, replace @calcom/dayjs with your own configured dayjs, define the Availability type locally and drop withReporting. Take getLuckyUser only for the weighting maths; it is tied to repositories and calendars.
- Watch out: The slot path sorts the caller's dateRanges array in place. processDateOverride uses the base time zone, not the travel one, when an override ends at 23:59. A TODO in buildDateRanges admits a one-day padding workaround for UTC and local date mismatches. Slot interval reads a NEXT_PUBLIC environment variable.
- README says otherwise: The local README is for cal.diy, which itself says it is for personal, non-production use and points companies to the commercial Cal.com.

### ixartz/SaaS-Boilerplate

**Adapt** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/SaaS-Boilerplate/) · [upstream](https://github.com/ixartz/SaaS-Boilerplate)

Next.js starter with Clerk sign-in and organisations, Drizzle and translated routes. The useful part is the request proxy that combines sign-in, organisation choice and locale; there is no billing code.

- **Proxy combining sign-in, organisation and locale**: [`src/proxy.ts:23`](../../saas-and-billing/saas/vendored/SaaS-Boilerplate/src/proxy.ts#L23) `proxy`. Runs Clerk only on routes that need it, sends signed-out users to the sign-in page in their language, and sends signed-in users with no organisation to the picker before the dashboard.
- **Database connection factory**: [`src/utils/DBConnection.ts:9`](../../saas-and-billing/saas/vendored/SaaS-Boilerplate/src/utils/DBConnection.ts#L9) `createDbConnection`. Keeps connection creation in one place so the app and scripts share the same Drizzle setup.
- Use it to: Next.js proxy with login and translated routes; force users to pick an organisation; one Postgres connection for dev and production; validated environment variables
- Copy with it: `src/libs/DB.ts`; `src/libs/Env.ts`; `src/libs/I18nRouting.ts`; `src/models/Schema.ts`; `src/types/Auth.ts`
- Needs: next; @clerk/nextjs; next-intl; drizzle-orm; pg
- Change: Take proxy.ts and rename the protected routes. Add billing from another project. Widen the locale pattern so it also covers the onboarding path.
- Watch out: The redirect to the organisation picker drops the locale, because the locale pattern only matches the dashboard path. The logging token is a NEXT_PUBLIC variable, so it is shipped to browsers. The database schema holds only a todo table.
- README says otherwise: Described as having Auth.js, Stripe and roles. The code uses Clerk, has no Stripe dependency or billing code, hard-codes the price list, and roles are two constants; the README's own table marks Stripe as not in the free version.

### payloadcms/payload

**Adapt** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/payload/) · [upstream](https://github.com/payloadcms/payload)

Headless CMS and app framework that lives inside a Next.js project. Beyond content it has a database-backed job queue, a tenant plugin and full local sign-in, all in TypeScript.

- **Database job queue with leases**: [`packages/payload/src/queues/operations/runJobs/index.ts:85`](../../saas-and-billing/saas/vendored/payload/packages/payload/src/queues/operations/runJobs/index.ts#L85) `runJobs`. Claims jobs by writing a token and an expiry time in one update, so a crashed worker's jobs return by themselves; one job at a time per concurrency key, and jobs whose handler was removed fail for good instead of looping.
- **Lease renewal**: [`packages/payload/src/queues/operations/runJobs/heartbeat.ts:16`](../../saas-and-billing/saas/vendored/payload/packages/payload/src/queues/operations/runJobs/heartbeat.ts#L16) `startProcessingLeaseHeartbeat`. Renews at a third of the lease and only if this worker still owns it with a safety margin, so a stalled worker cannot take back a job that moved on.
- **Tenant rule added to any access result**: [`packages/plugin-multi-tenant/src/utilities/getTenantAccessResult.ts:8`](../../saas-and-billing/saas/vendored/payload/packages/plugin-multi-tenant/src/utilities/getTenantAccessResult.ts#L8) `getTenantAccessResult`. Combines the existing rule with the user's tenants, denies when the user has none, and still lets users see themselves. enforceTenantMembership beside it stops writes that name someone else's tenant.
- **Login lockout that survives parallel guesses**: [`packages/payload/src/auth/strategies/local/incrementLoginAttempts.ts:14`](../../saas-and-billing/saas/vendored/payload/packages/payload/src/auth/strategies/local/incrementLoginAttempts.ts#L14) `incrementLoginAttempts`. Increments in the database, rechecks the returned count and removes sessions made in the last 20 seconds, so a correct guess hidden in a burst does not get through.
- Use it to: job queue stored in your own database; run background jobs without two workers taking the same one; multi-tenant access rules for a CMS; lock an account after failed logins; headless CMS inside Next.js
- Copy with it: `packages/payload/src/queues/utilities/updateJob.ts`; `packages/payload/src/queues/errors`; `packages/plugin-multi-tenant/src/hooks/enforceTenantMembership.ts`; `packages/plugin-multi-tenant/src/utilities`
- Needs: payload; next; Postgres, MongoDB or SQLite adapter
- Change: Easiest is to install payload and @payloadcms/plugin-multi-tenant and configure them. To lift only the queue idea, keep the where clause and token logic and swap payload.db for your own atomic update that returns rows.
- Watch out: Running jobs with the same concurrency key are looked up before the claim, so two workers starting together could both pass that check. Exclusive claiming relies on the database adapter's update being atomic; that adapter code was not read. Tenant rules are skipped for users from another auth collection than the admin one. Local API calls without a user skip the tenant write check.

### refinedev/refine

**Adapt** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/refine/) · [upstream](https://github.com/refinedev/refine)

React framework for admin panels. Hooks handle lists, forms and changes against any backend through one data-provider interface, with optimistic or undoable updates.

- **Update hook with undo**: [`packages/core/src/hooks/data/useUpdate.ts:169`](../../saas-and-billing/saas/vendored/refine/packages/core/src/hooks/data/useUpdate.ts#L169) `useUpdate`. Three modes: wait for the server, show the change at once, or hold the request while an undo countdown runs. It patches list, many and detail caches, keeps the previous data and refetches afterwards.
- **Undo queue**: [`packages/core/src/contexts/undoableQueue/index.tsx:23`](../../saas-and-billing/saas/vendored/refine/packages/core/src/contexts/undoableQueue/index.tsx#L23) `undoableQueueReducer`. Small reducer that keeps one pending change per record and replaces it when the same record is changed again.
- **Merge fixed, new and old filters**: [`packages/core/src/definitions/table/index.ts:112`](../../saas-and-billing/saas/vendored/refine/packages/core/src/definitions/table/index.ts#L112) `unionFilters`. Forced filters always win over user ones, an empty value removes a filter, and nested and/or groups work; includes URL parse and write with a set depth.
- **REST provider to start from**: [`packages/simple-rest/src/provider.ts:9`](../../saas-and-billing/saas/vendored/refine/packages/simple-rest/src/provider.ts#L9) `dataProvider`. Whole backend contract in about 200 lines, so writing one for your API is mostly renaming parameters.
- Use it to: admin panel for any API; update with undo countdown; optimistic list and detail updates; table filters and sorting in the URL; REST data provider
- Copy with it: `packages/core/src/components/undoableQueue`; `packages/core/src/contexts/undoableQueue/types.ts`; `packages/simple-rest/src/utils`
- Needs: @refinedev/core; @tanstack/react-query; react; qs; lodash
- Change: Install @refinedev/core and write only a data provider. Copy the undo reducer or the filter merge on their own if you do not want the framework.
- Watch out: An undoable update is sent only when the browser countdown reaches zero, so closing the tab early loses it. The REST provider uses the list length as total when the x-total-count header is missing, which breaks paging. Forced filters live in the browser and are not access control.

### vercel/next-forge

**Adapt** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/next-forge/) · [upstream](https://github.com/vercel/next-forge)

Next.js monorepo starter that wraps hosted services (Clerk, Stripe, Svix, PostHog, Arcjet, Liveblocks) in small packages. The packages are thin glue; the Stripe webhook only sends analytics events and stores nothing.

- **Outgoing webhooks per organisation**: [`packages/webhooks/lib/svix.ts:8`](../../saas-and-billing/saas/vendored/next-forge/packages/webhooks/lib/svix.ts#L8) `send`. Gives each organisation its own Svix application keyed by org id, so customers get delivery, retries and a portal (getAppPortal in the same file) without you building them.
- **Clerk webhook to analytics identity**: [`apps/api/app/webhooks/auth/route.ts:147`](../../saas-and-billing/saas/vendored/next-forge/apps/api/app/webhooks/auth/route.ts#L147) `POST`. Shows the full list of user, organisation and membership events to handle and how each maps to PostHog identify and group calls.
- **Per-user feature flag helper**: [`packages/feature-flags/lib/create-flag.ts:5`](../../saas-and-billing/saas/vendored/next-forge/packages/feature-flags/lib/create-flag.ts#L5) `createFlag`. Turns one flag key into a typed server-side flag that asks PostHog for the signed-in user and falls back to a default when nobody is signed in.
- **Bot and attack shield wrapper**: [`packages/security/index.ts:12`](../../saas-and-billing/saas/vendored/next-forge/packages/security/index.ts#L12) `secure`. One call per route with an allow-list of bots, so crawlers you want still get through.
- Use it to: send webhooks to customers per organisation; receive Clerk webhooks in Next.js; feature flags per user with PostHog; bot protection with Arcjet; upgrade a project from a newer template version
- Copy with it: `packages/webhooks`; `packages/feature-flags`; `packages/security`; `packages/analytics`
- Needs: next; svix; @clerk/nextjs; posthog-node; flags; @arcjet/next; stripe
- Change: Copy single packages instead of the monorepo. In the auth webhook verify the raw request text, not re-serialised JSON. Write your own Stripe webhook that stores subscriptions; take one from openstarterkit or open-saas.
- Watch out: The payments webhook never saves a subscription, looks the customer up in only the first page of Clerk users, returns the whole event in the response and answers 500 for every error. The auth webhook verifies JSON.stringify of the parsed body and logs the full body. secure does nothing when the Arcjet key is missing. scripts/update.ts copies changed template files over yours with no merge.
- README says otherwise: Payments are presented as included, but the code only has a checkout client and an analytics webhook; no plan or access logic was found in what was read.

### wasp-lang/open-saas

**Adapt** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/open-saas/) · [upstream](https://github.com/wasp-lang/open-saas)

Wasp (React, Node, Prisma) SaaS template. Payment webhooks do not trust event payloads for subscriptions: they refetch the customer's subscription and overwrite the user's copy, while one-off credit payments are recorded once by event id.

- **Subscription sync that ignores event order**: [`template/app/src/payment/subscription.ts:40`](../../saas-and-billing/saas/vendored/open-saas/template/app/src/payment/subscription.ts#L40) `syncUserSubscription`. Late, repeated or out-of-order events cannot corrupt state because every event refetches from the processor. selectCurrentSubscriptionState prefers an active subscription over a newer cancelled one.
- **Run-once guard for webhook events**: [`template/app/src/payment/processedWebhookEvent.ts:21`](../../saas-and-billing/saas/vendored/open-saas/template/app/src/payment/processedWebhookEvent.ts#L21) `processWebhookEventOnce`. Inserts the event id under a unique constraint before doing the work, so a retry that overlaps the first attempt is skipped, and deletes the row if the handler throws so the processor can retry.
- **Lemon Squeezy webhook**: [`template/app/src/payment/lemonSqueezy/webhook.ts:34`](../../saas-and-billing/saas/vendored/open-saas/template/app/src/payment/lemonSqueezy/webhook.ts#L34) `lemonSqueezyWebhook`. Verifies the HMAC on the raw body with a length check and timingSafeEqual, and builds its own dedupe key from the order id because Lemon Squeezy sends no stable event id.
- **One interface over four payment processors**: [`template/app/src/payment/paymentProcessor.ts:31`](../../saas-and-billing/saas/vendored/open-saas/template/app/src/payment/paymentProcessor.ts#L31) `PaymentProcessor`. Checkout (redirect or in-page), portal, state fetch, webhook and revenue sit behind one type, so changing processor is one line on the server and one in the client file.
- Use it to: process a payment webhook only once; sync subscription state from Stripe; swap Stripe, Lemon Squeezy, Polar or Paddle; verify Lemon Squeezy webhook signature; sell credits and subscriptions
- Copy with it: `template/app/src/payment/stripe`; `template/app/src/payment/lemonSqueezy`; `template/app/src/payment/polar`; `template/app/src/payment/paddle`; `template/app/src/payment/user.ts`; `template/app/src/payment/plans.ts`; `template/app/src/payment/paymentProcessorPlans.ts`; `template/app/src/payment/errors.ts`; `template/app/schema.prisma`
- Needs: wasp; @prisma/client; express; stripe or another processor SDK
- Change: Outside Wasp, replace the wasp/server imports (env, emailSender, types) and pass a Prisma client. Keep the raw-body middleware. Replace the placeholder cancellation email.
- Watch out: If the process dies after inserting the event row and before finishing, that payment is never applied: insert and work are not one transaction. findUniqueOrThrow fails for processor customers that are not in your users table, giving a 400 and endless retries. A cancellation email failure also fails the webhook, and the email text is a placeholder. The Stripe list call reads only the first page.

### directus/directus

**Reference only** · `MSCL-1.0-GPL` · link only · [upstream](https://github.com/directus/directus)

Data platform that puts an API and admin app on an existing SQL database. Permissions are checked against the parsed query, and user-built flows run on events, webhooks or schedules.

- **Permission check on the parsed query**: [`api/src/permissions/modules/process-ast/process-ast.ts:20`](https://github.com/directus/directus/blob/7ef25318fc81c6d713b03e8ba2cc78ee1989facf/api/src/permissions/modules/process-ast/process-ast.ts#L20) (upstream) `processAst`. Walks every field, relation, filter and sort in the request, checks it exists and is allowed, then adds row rules; fields whose rule depends on the row become SQL CASE expressions so one query stays correct per column.
- **Flow runner**: [`api/src/flows.ts:44`](https://github.com/directus/directus/blob/7ef25318fc81c6d713b03e8ba2cc78ee1989facf/api/src/flows.ts#L44) (upstream) `FlowManager`. Loads flows once, reloads them on all instances through a message bus, chains steps by success or failure branch, passes each step's output on by key, and hides secrets in saved run logs.
- Use it to: field-level permissions on any query; row-level rules in SQL; run automation flows from events and schedules; user-defined workflow engine
- Needs: knex
- Change: The licence (MSCL-1.0-GPL) is source-available with limits: do not copy the code. Run Directus as its own service and call its API, after checking the licence covers your use.
- Watch out: If a reload of flows fails, that instance keeps old flows, which its own TODO notes. The step loop shows no limit on the number of steps.

### midday-ai/midday

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/midday-ai/midday)

Finance app for small businesses. Its matching engine scores a receipt against bank transactions by name, amount, date and currency, then adjusts with the team's own history of confirmed and declined matches.

- **Receipt to transaction scoring**: [`packages/db/src/utils/transaction-matching.ts:371`](https://github.com/midday-ai/midday/blob/51587319f26a0ffaa9dfccab1920373cb65689b7/packages/db/src/utils/transaction-matching.ts#L371) (upstream) `scoreMatch`. Amount counts most, exact amount plus a decent name and date sets a floor, missing name cuts the score, and foreign-currency matches with a known vendor shift weight to the date so monthly charges are told apart. The helpers also recognise a tax-only difference and strip company suffixes.
- **Match decision with team history**: [`packages/db/src/queries/transaction-matching.ts:610`](https://github.com/midday-ai/midday/blob/51587319f26a0ffaa9dfccab1920373cb65689b7/packages/db/src/queries/transaction-matching.ts#L610) (upstream) `findMatches`. Auto-matches only pairs confirmed at least three times with high accuracy, gives old rejections a fading penalty, and tunes thresholds from labelled feedback.
- Use it to: match receipts to bank transactions; score invoice and payment similarity; learn match thresholds from user feedback; retry bank API rate limits
- Needs: drizzle-orm; date-fns
- Change: AGPL-3.0: read it for the idea and write your own scorer; do not copy code into closed software. There is no package to install for this part, so the alternative is running Midday itself as a separate service.
- Watch out: Auto-matching is off unless MATCH_AUTO_ENABLED is true. The per-team branch for accurate teams uses a maximum that raises the suggestion threshold above the default instead of lowering it. Every foreign-currency comparison logs amounts at info level. The bank retry helper honours only seconds in Retry-After although its comment also promises dates.

### outline/outline

**Reference only** · `BUSL-1.1` · link only · [upstream](https://github.com/outline/outline)

Team wiki with live editing. The server saves shared documents carefully around locks and concurrent editors, and one small policy engine answers permission questions for both the API and the interface.

- **Saving live-edited documents**: [`server/collaboration/PersistenceExtension.ts:26`](https://github.com/outline/outline/blob/3ef5259a4ceddcbba4d05654983ef9f2e4e242c3/server/collaboration/PersistenceExtension.ts#L26) (upstream) `PersistenceExtension`. Loads state under a row lock with a second check, takes a snapshot before any await, credits edits to the people who made them, and stops after repeated save failures instead of losing work quietly.
- **Policy engine with serialised answers**: [`server/policies/cancan.ts:140`](https://github.com/outline/outline/blob/3ef5259a4ceddcbba4d05654983ef9f2e4e242c3/server/policies/cancan.ts#L140) (upstream) `serialize`. Sends the client the exact list of allowed actions for each record so buttons match the server; answers are cached only for the duration of one check, and a rule that throws counts as no.
- Use it to: save collaborative documents safely; permission rules shared by server and interface; realtime editor persistence; know who edited a document
- Needs: @hocuspocus/server; yjs; sequelize; redis
- Change: Business Source License: no copying, and no use for a competing hosted document service. Self-host it, or build the same ideas on Hocuspocus and Yjs. The policy engine derives from the MIT-licensed cancan by Vadim Demedes, which can be used directly.
- Watch out: Policy checks return either true or a list of membership ids, so code must not compare strictly with true.

---
[← Multi-Tenant SaaS Starters & Reference Apps](./README.md) · [All best parts](../../BEST-PARTS.md)
