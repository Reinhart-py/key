# Best Parts: Privacy-First Web & Product Analytics

What to reuse from each project, found by reading its code. 5 projects: 2 adapt, 3 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Add simple visitor analytics to your own app | **umami-software/umami** [`src/lib/collection-session.ts:12`](../../business-operations/analytics/vendored/umami/src/lib/collection-session.ts#L12) | MIT and compact: ids without cookies, intake endpoint, schema and reports for PostgreSQL or ClickHouse. | plausible/analytics to run a finished service. |
| Design a ClickHouse schema for events | **umami-software/umami** [`db/clickhouse/schema.sql:113`](../../business-operations/analytics/examples/umami-schema/db/clickhouse/schema.sql#L113) | Raw events plus an hourly rollup in one readable file, included locally. | plausible/analytics for updating session rows with cancel and replace. |
| Calculate funnels with optional steps and time limits | **PostHog/posthog** [`funnel-udf/src/steps.rs:60`](../../business-operations/analytics/vendored/posthog/funnel-udf/src/steps.rs#L60) | Covers exclusions, optional steps and events at the same moment. | umami for a plain SQL funnel. |
| Write many events to ClickHouse | **plausible/analytics** [`lib/plausible/ingestion/write_buffer.ex:54`](https://github.com/plausible/analytics/blob/d763379c577ae33cad7c6fd57d3fa9d28d07468e/lib/plausible/ingestion/write_buffer.ex#L54) (upstream) | Short example of a buffer that flushes by size, time and shutdown. AGPL: rebuild the idea and add retries. | umami if volume is low and direct inserts are enough. |
| Keep each customer's data apart in generated SQL | **PostHog/posthog** [`posthog/hogql/printer/clickhouse.py:88`](../../business-operations/analytics/vendored/posthog/posthog/hogql/printer/clickhouse.py#L88) | The filter is added by the SQL writer to every table. | metabase/metabase to give customers dashboards from a separate service. |
| Give staff dashboards over existing databases | **metabase/metabase** [`src/metabase/query_processor/middleware/cache.clj:272`](https://github.com/metabase/metabase/blob/21c111562ef33b149748c1442751e6f9b81a4a67/src/metabase/query_processor/middleware/cache.clj#L272) (upstream) | Ready service with safe SQL templates and a cache for slow reports. | matomo-org/matomo or plausible for website traffic only. |

## Every project

### PostHog/posthog

**Adapt** · `MIT` · [local copy](../../business-operations/analytics/vendored/posthog/) · [upstream](https://github.com/PostHog/posthog)

Product analytics platform: events, funnels, flags and session replay. It has its own SQL layer that forces a team filter onto every table.

- **Safe requests to user-given URLs**: [`posthog/security/pinned_requests.py:192`](../../business-operations/analytics/vendored/posthog/posthog/security/pinned_requests.py#L192) `pinned_request`. Connects to the exact IP that was checked, keeps TLS checks on the real host name, refuses unknown hosts and never follows redirects.
- **URL and IP rules behind it**: [`posthog/security/url_validation.py:500`](../../business-operations/analytics/vendored/posthog/posthog/security/url_validation.py#L500) `validate_url_and_pin_ips`. Blocks private, shared-carrier and metadata addresses, IPv4 hidden in IPv6 and odd URL shapes, with a DNS time limit.
- **Funnel step counter**: [`funnel-udf/src/steps.rs:60`](../../business-operations/analytics/vendored/posthog/funnel-udf/src/steps.rs#L60) `AggregateFunnelRow`. Handles optional steps, excluded events, a time limit, breakdown by step and several events with the same timestamp.
- **Forced tenant filter in generated SQL**: [`posthog/hogql/printer/clickhouse.py:88`](../../business-operations/analytics/vendored/posthog/posthog/hogql/printer/clickhouse.py#L88) `team_id_guard_for_table`. The SQL writer adds the team filter to each table itself, so a query author cannot forget it.
- Use it to: block SSRF in Python requests; funnel calculation from events; product analytics platform; force tenant filter in SQL; feature flags backend
- Copy with it: `posthog/security/pinned_httpx.py`; `funnel-udf/src/types.rs`; `funnel-udf/src/parsing.rs`; `funnel-udf/src/unordered_steps.rs`
- Needs: Python; requests; dnspython; idna; Rust (funnel part); ClickHouse
- Change: For the URL guard, replace the Django settings, cloud and dev-mode checks and the logger. The funnel code is a small Rust program that reads JSON lines.
- Watch out: The URL guard turns itself off in dev mode. The pinning adapter is not thread-safe; use one session per request. The adapter changes urllib3 internals, so an upgrade can break it. The SQL layer is large and hard to lift out; learn from it. The ee folder has a different licence.

### umami-software/umami

**Adapt** · `MIT` · [local copy](../../business-operations/analytics/examples/umami-schema/) · [core code](../../business-operations/analytics/vendored/umami/) · [upstream](https://github.com/umami-software/umami)

Cookie-free web analytics on PostgreSQL or ClickHouse. Visitors are recognised by hashing site, IP, browser and a salt that rotates.

- **Visitor and visit ids without cookies**: [`src/lib/collection-session.ts:12`](../../business-operations/analytics/vendored/umami/src/lib/collection-session.ts#L12) `resolveCollectionSession`. Hashes site, IP, user agent and a rotating salt, and starts a new visit after 30 idle minutes. Its sibling resolveIdentifiedSession keeps the same session when a visitor logs in.
- **ClickHouse tables with hourly rollup**: [`db/clickhouse/schema.sql:113`](../../business-operations/analytics/examples/umami-schema/db/clickhouse/schema.sql#L113) `website_event_stats_hourly`. A materialized view keeps hourly totals per visit with entry and exit pages, so dashboards avoid raw events. This file is in the local copy.
- **Event intake endpoint**: [`src/app/api/send/route.ts:3`](../../business-operations/analytics/vendored/umami/src/app/api/send/route.ts#L3) `resolveIdentifiedSession`. Filters bots and blocked IPs, splits UTM tags and ad click ids, and drops self-referrals before saving.
- **Retention query for both databases**: [`src/queries/sql/retention/getRetention.ts:20`](../../business-operations/analytics/vendored/umami/src/queries/sql/retention/getRetention.ts#L20) `getRetention`. Day-by-day return rates up to day 31 in one query, written for PostgreSQL and for ClickHouse, with the site's timezone.
- Use it to: cookieless website analytics; ClickHouse schema for page views; retention query SQL; funnel query SQL; track page views without cookies
- Copy with it: `src/lib/crypto.ts`; `src/lib/clickhouse.ts`; `src/lib/prisma.ts`; `src/lib/detect.ts`
- Needs: Next.js; PostgreSQL; ClickHouse (optional); isbot
- Change: Take the schema and queries first. Replace the parseFilters helper with your own filters, and pass salt settings in instead of reading environment variables.
- Watch out: People sharing one IP and browser count as one visitor. A changed IP splits a visitor in two. The funnel query compares only time order unless strict mode is on.

### matomo-org/matomo

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/matomo-org/matomo)

Full web analytics suite in PHP and MySQL. Raw visits are turned into stored daily, weekly and monthly reports.

- **Mark old reports for rebuild when late data arrives**: [`core/Archive/ArchiveInvalidator.php:103`](https://github.com/matomo-org/matomo/blob/d9520763eb1431ce9c62cf65edefba97747db925/core/Archive/ArchiveInvalidator.php#L103) (upstream) `rememberToInvalidateArchivedReportsLater`. Many tracking requests can flag the same day at once without waiting on each other; the reports are rebuilt later.
- **Match a request to a known visitor**: [`core/Tracker/VisitorRecognizer.php:86`](https://github.com/matomo-org/matomo/blob/d9520763eb1431ce9c62cf65edefba97747db925/core/Tracker/VisitorRecognizer.php#L86) (upstream) `findKnownVisitor`. Looks up by visitor id, user id or device fingerprint in a time window, with clear rules for which one wins.
- Use it to: match returning visitor; invalidate cached reports for late events; self hosted Google Analytics alternative; visit window lookup
- Needs: PHP; MySQL
- Change: GPL: run it as a separate service and use its HTTP API; do not copy code into closed software.
- Watch out: The flagging trick leaves some duplicate rows by design. A shared device fingerprint can merge visitors unless cookie-only matching is on.

### metabase/metabase

**Reference only** · `AGPL-3.0 + Commercial` · link only · [upstream](https://github.com/metabase/metabase)

Business dashboards and a query builder over many databases, written in Clojure.

- **Result cache that avoids a rush of repeat queries**: [`src/metabase/query_processor/middleware/cache.clj:272`](https://github.com/metabase/metabase/blob/21c111562ef33b149748c1442751e6f9b81a4a67/src/metabase/query_processor/middleware/cache.clj#L272) (upstream) `maybe-serve-cached-results`. One request wins a lease to refresh, others get the slightly old result, and results that are too old are never served.
- **Fill SQL templates safely**: [`src/metabase/driver/sql/parameters/substitute.clj:1`](https://github.com/metabase/metabase/blob/21c111562ef33b149748c1442751e6f9b81a4a67/src/metabase/driver/sql/parameters/substitute.clj#L1) (upstream) `substitute`. Turns values into bound arguments, drops optional clauses with no value, and stops looping or oversized snippets.
- Use it to: cache slow report queries; SQL template with optional filters; embedded BI dashboards; ask questions on a database
- Needs: Java; Clojure; an application database
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service and embed dashboards, or buy its commercial licence.
- Watch out: The enterprise folder is under a commercial licence. An empty field filter outside an optional clause becomes always true, so it shows all rows.

### plausible/analytics

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/plausible/analytics)

Privacy-first web analytics in Elixir. It keeps live sessions in memory and writes events to ClickHouse in batches.

- **Turn events into sessions**: [`lib/plausible/session/cache_store.ex:16`](https://github.com/plausible/analytics/blob/d763379c577ae33cad7c6fd57d3fa9d28d07468e/lib/plausible/session/cache_store.ex#L16) (upstream) `on_event`. Handles one visitor's events in order, ends sessions after 30 idle minutes, and updates ClickHouse by writing a cancel row plus a new row instead of an update.
- **Batch writer for ClickHouse**: [`lib/plausible/ingestion/write_buffer.ex:54`](https://github.com/plausible/analytics/blob/d763379c577ae33cad7c6fd57d3fa9d28d07468e/lib/plausible/ingestion/write_buffer.ex#L54) (upstream) `do_flush`. Collects encoded rows and sends them when the buffer is full, on a timer, or at shutdown.
- Use it to: session tracking without cookies; buffered inserts into ClickHouse; privacy friendly web analytics; bounce rate and visit duration
- Needs: Elixir; ClickHouse; PostgreSQL
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service and use its stats API.
- Watch out: Rows in memory are lost if the process dies hard or an insert fails; no retry in the buffer. Reports must sum the sign column or sessions are counted twice.

---
[← Privacy-First Web & Product Analytics](./README.md) · [All best parts](../../BEST-PARTS.md)
