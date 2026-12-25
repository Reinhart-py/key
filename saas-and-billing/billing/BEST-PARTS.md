# Best Parts: Subscription & Usage-Based Billing

What to reuse from each project, found by reading its code. 12 projects: 6 adapt, 6 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Prorate plan, seat and quantity changes | **polarsource/polar** [`server/polar/subscription/update.py:473`](../../saas-and-billing/billing/vendored/polar/server/polar/subscription/update.py#L473) | Permissive licence, covers products, seats and units, and treats discounts correctly on both sides of the change. | For day-based hosting plans in Laravel use Paymenter/Paymenter. If past invoices must be corrected after back-dated changes, use killbill/killbill. |
| Generate recurring invoices without double billing | **killbill/killbill** [`invoice/src/main/java/org/killbill/billing/invoice/tree/SubscriptionItemTree.java:39`](../../saas-and-billing/billing/vendored/killbill/invoice/src/main/java/org/killbill/billing/invoice/tree/SubscriptionItemTree.java#L39) | The most defensive permissive code here: re-running it yields only the difference, and overlaps raise an error. | If AGPL is acceptable or you only want a cleaner design to study, read meteroid-oss/meteroid. |
| Prepaid credits and usage allowances | **openmeterio/openmeter** [`openmeter/credit/engine/run.go:122`](../../saas-and-billing/billing/vendored/openmeter/openmeter/credit/engine/run.go#L122) | Handles priority, expiry, recurrence, resets and overage in an engine that takes usage from a callback. | If credits are limited to certain products or subscriptions, study the allocation in meteroid-oss/meteroid. |
| Ingest usage events and store them for metering | **openmeterio/openmeter** [`openmeter/sink/sink.go:260`](../../saas-and-billing/billing/vendored/openmeter/openmeter/sink/sink.go#L260) | Permissive, with batching, deduplication and a deliberate write order. | For per-record retries and a dead letter queue, study the Go processor in getlago/lago. |
| Send webhooks to customers | **polarsource/polar** [`server/polar/webhook/tasks.py:116`](../../saas-and-billing/billing/vendored/polar/server/polar/webhook/tasks.py#L116) | Database-backed, ordered, signed with Standard Webhooks and aware of Retry-After. | In .NET with one server, btcpayserver/btcpayserver has a smaller sender, but its retries are lost on restart. |
| Calculate invoice tax | **SolidInvoice/SolidInvoice** [`src/TaxBundle/Calculator/LineTaxCalculator.php:51`](../../saas-and-billing/billing/vendored/SolidInvoice/src/TaxBundle/Calculator/LineTaxCalculator.php#L51) | Exact decimals, compound and inclusive tax, rate snapshots and unit tests. | For tax rates and rules by country you still need a tax service; this only does the arithmetic. |
| Bill hosting services and suspend non-payers | **Paymenter/Paymenter** [`app/Console/Commands/CronJob.php:23`](../../saas-and-billing/billing/vendored/Paymenter/app/Console/Commands/CronJob.php#L23) | The only project here with the full invoice, charge, suspend and terminate cycle for hosting. | For general SaaS subscriptions start from polarsource/polar. |
| Accept Bitcoin or Lightning | **btcpayserver/btcpayserver** [`BTCPayServer/HostedServices/InvoiceWatcher.cs:79`](../../saas-and-billing/billing/vendored/btcpayserver/BTCPayServer/HostedServices/InvoiceWatcher.cs#L79) | The only one here that handles confirmations, replaced transactions, late and partial crypto payments. | For card payments use one of the other projects with a card gateway. |

## Every project

### btcpayserver/btcpayserver

**Adapt** · `MIT` · [local copy](../../saas-and-billing/billing/vendored/btcpayserver/) · [upstream](https://github.com/btcpayserver/btcpayserver)

ASP.NET Core server for Bitcoin and Lightning payments. A watcher moves invoices between new, processing, settled, expired and invalid as payments arrive; a small rule language computes exchange rates; payouts are handled by a queue-driven service.

- **Crypto invoice state machine**: [`BTCPayServer/HostedServices/InvoiceWatcher.cs:79`](../../saas-and-billing/billing/vendored/btcpayserver/BTCPayServer/HostedServices/InvoiceWatcher.cs#L79) `UpdateInvoice`. Covers partial, over and late payment, goes back to new when a replaced transaction cancels a payment, waits for enough confirmed value to settle, and marks an invoice invalid after the monitoring deadline.
- **Safe exchange rate rule language**: [`BTCPayServer.Rating/RateRules.cs:36`](../../saas-and-billing/billing/vendored/btcpayserver/BTCPayServer.Rating/RateRules.cs#L36) `RateRules`. Parses merchant rules with Roslyn but evaluates the tree itself, so no user code runs. Limits script length, nesting and expansion, supports wildcard pairs, inverse rates and a spread.
- **Payout approval and state changes**: [`BTCPayServer/HostedServices/PullPaymentHostedService.cs:447`](../../saas-and-billing/billing/vendored/btcpayserver/BTCPayServer/HostedServices/PullPaymentHostedService.cs#L447) `HandleMarkPaid`. Checks the expected state and proof before a change, forbids leaving completed or cancelled, and allows resetting an in-progress payout only when asked.
- **Queue that keeps order per key**: [`BTCPayServer.Common/MultiProcessingQueue.cs:15`](../../saas-and-billing/billing/vendored/btcpayserver/BTCPayServer.Common/MultiProcessingQueue.cs#L15) `MultiProcessingQueue`. Runs work with the same name one after another and different names in parallel, and removes idle queues. Only 116 lines.
- Use it to: accept Bitcoin and Lightning payments; crypto invoice status state machine; let merchants script exchange rates safely; run background work in order per key; approve and track crypto payouts
- Copy with it: `BTCPayServer.Rating/CurrencyPair.cs`; `BTCPayServer.Rating/ExchangeRates.cs`; `BTCPayServer.Rating/Extensions.cs`
- Needs: ASP.NET Core; PostgreSQL; NBXplorer and a Bitcoin node; Microsoft.CodeAnalysis for rate rules
- Change: For payments, run BTCPay Server and use its API and webhooks. MultiProcessingQueue lifts out alone; RateRules needs the Rating project. Copy the invoice watcher only as a model for your own states.
- Watch out: An exception from queued work ends that key's loop in MultiProcessingQueue, so handlers must catch their own. Webhook retries wait in memory: they are lost on restart and hold back later events for that endpoint for over an hour. The invoice watcher keeps its queue and timers in memory and reloads pending invoices at start, so it assumes one instance.

### killbill/killbill

**Adapt** · `Apache-2.0` · [local copy](../../saas-and-billing/billing/vendored/killbill/) · [upstream](https://github.com/killbill/killbill)

Java billing platform. Each invoice run proposes every recurring item since the beginning of time, merges them with the items already invoiced in an interval tree, and outputs only the missing charges and the repair credits. A separate janitor task re-checks payments left pending or unknown.

- **Invoice repair tree: diff what should be billed against what was billed**: [`invoice/src/main/java/org/killbill/billing/invoice/tree/SubscriptionItemTree.java:39`](../../saas-and-billing/billing/vendored/killbill/invoice/src/main/java/org/killbill/billing/invoice/tree/SubscriptionItemTree.java#L39) `SubscriptionItemTree`. Existing items are reversed and merged with proposed ones, so matching periods cancel out and changed periods become a new charge plus a REPAIR_ADJ credit. getView then asserts that no two recurring items and no two repairs overlap.
- **Billing period maths for in-advance and in-arrears plans**: [`invoice/src/main/java/org/killbill/billing/invoice/generator/BillingIntervalDetail.java:27`](../../saas-and-billing/billing/vendored/killbill/invoice/src/main/java/org/killbill/billing/invoice/generator/BillingIntervalDetail.java#L27) `BillingIntervalDetail`. Clamps a bill cycle day of 29-31 to short months without losing the original day, handles mid-period change or cancel, and has a greedy arrears mode. Separate upstream tests cover advance, arrears and greedy arrears.
- **Safety limits before an invoice is saved**: [`invoice/src/main/java/org/killbill/billing/invoice/generator/FixedAndRecurringInvoiceItemGenerator.java:134`](../../saas-and-billing/billing/vendored/killbill/invoice/src/main/java/org/killbill/billing/invoice/generator/FixedAndRecurringInvoiceItemGenerator.java#L134) `safetyBounds`. Aborts when a run would create two fixed items on one date, two recurring items for the same service period, or more items per subscription per day than the configured limit.
- **Repair of payments stuck in PENDING or UNKNOWN**: [`payment/src/main/java/org/killbill/billing/payment/core/janitor/IncompletePaymentTransactionTask.java:98`](../../saas-and-billing/billing/vendored/killbill/payment/src/main/java/org/killbill/billing/payment/core/janitor/IncompletePaymentTransactionTask.java#L98) `updatePaymentAndTransactionIfNeeded2`. Takes an account lock, re-reads the status inside it, maps the gateway's answer to the state machine, and keeps the current status when the gateway still says unknown.
- Use it to: generate subscription invoices idempotently; prorate and repair invoice on plan change; compute billing periods from bill cycle day; repair stuck pending payments; stop double billing
- Copy with it: `invoice/src/main/java/org/killbill/billing/invoice/tree`; `invoice/src/main/java/org/killbill/billing/invoice/generator/InvoiceDateUtils.java`
- Needs: Joda-Time; killbill-api artifacts; Guice; MySQL or PostgreSQL for the full server
- Change: For one feature, lift the tree package and BillingIntervalDetail and replace the InvoiceItem, BillingPeriod and InternalCallContext types with yours. Otherwise run Kill Bill as a service and call its API.
- Watch out: The full rebuild from the first event makes work grow with account history. In ItemsNodeInterval the comparator that joins split items compares one item's start date with the other's end date, so it is not a consistent ordering. Periods have day granularity, so nothing is billed for less than a day.

### openmeterio/openmeter

**Adapt** · `Apache-2.0` · [local copy](../../saas-and-billing/billing/vendored/openmeter/) · [upstream](https://github.com/openmeterio/openmeter)

Go metering and billing service. Events go from Kafka in batches to ClickHouse with Redis deduplication; a pure credit engine burns grants against usage; rating code turns quantities into priced lines.

- **Credit grant burn-down engine**: [`openmeter/credit/engine/run.go:122`](../../saas-and-billing/billing/vendored/openmeter/openmeter/credit/engine/run.go#L122) `runBetweenResets`. Splits time into phases at every grant start, expiry, void and recurrence, re-sorts priorities at each change, carries overage forward and records a history of which grant paid. Usage comes from a callback, so it is not tied to ClickHouse.
- **Batch flush from Kafka to storage**: [`openmeter/sink/sink.go:260`](../../saas-and-billing/billing/vendored/openmeter/openmeter/sink/sink.go#L260) `flush`. Pauses partitions, writes storage first, then stores offsets, then dedupe keys with retry, and commits offsets itself if Redis fails. This order avoids losing events and narrows the window for double counting.
- **Graduated tier pricing for split invoices**: [`openmeter/billing/rating/service/rate/tieredgraduated.go:194`](../../saas-and-billing/billing/vendored/openmeter/openmeter/billing/rating/service/rate/tieredgraduated.go#L194) `TieredPriceCalculator`. Prices only the range between already billed and new quantity, splits tiers at both ends, and avoids charging a tier's flat fee twice when one period is billed in parts.
- **ClickHouse meter query builder**: [`openmeter/streaming/clickhouse/meter_query.go:112`](../../saas-and-billing/billing/vendored/openmeter/openmeter/streaming/clickhouse/meter_query.go#L112) `toSQL`. Builds sum, count, unique, latest, min, max and average queries with time-zone windows and bound parameters, and casts month windows to DateTime so they do not shift by the zone offset.
- Use it to: burn down prepaid credits by priority and expiry; meter usage events into ClickHouse; deduplicate usage events with Redis; graduated tiered pricing; flush Kafka to ClickHouse without double counting
- Copy with it: `openmeter/credit/engine`; `openmeter/credit/balance`; `openmeter/credit/grant`; `pkg/timeutil`
- Needs: ClickHouse; Kafka; Redis; PostgreSQL; alpacadecimal; samber/lo
- Change: The credit engine is the easiest to lift: take the four copy_with folders, supply QueryUsage and replace the meter type. Take the sink only if you already run Kafka and ClickHouse.
- Watch out: Credit balances are float64 at the edges and a FIXME warns of rounding errors. Grant activity times are truncated to the minute. In Redis dedupe, IsUnique in keyhash-migration mode returns an 'unknown status' error for a duplicate instead of false. A crash after the ClickHouse write but before offsets are stored can still store events twice.

### Paymenter/Paymenter

**Adapt** · `MIT` · [local copy](../../saas-and-billing/billing/vendored/Paymenter/) · [upstream](https://github.com/Paymenter/Paymenter)

Laravel billing panel for hosting. A daily command creates renewal invoices, uses account credit, charges saved cards, then suspends and terminates overdue services. Gateways are plug-in classes that report payments through one helper.

- **Record a gateway payment or refund safely**: [`app/Helpers/ExtensionHelper.php:469`](../../saas-and-billing/billing/vendored/Paymenter/app/Helpers/ExtensionHelper.php#L469) `addPayment`. Locks the invoice row and upserts by gateway transaction id, so a repeated webhook does not add a second payment. The refund method beside it locks the transaction and refuses more than the refundable amount.
- **Daily billing lifecycle**: [`app/Console/Commands/CronJob.php:23`](../../saas-and-billing/billing/vendored/Paymenter/app/Console/Commands/CronJob.php#L23) `CronJob`. Covers renewal invoice, automatic credit use, saved-card charge after commit, unpaid order cancel, suspend with a hold date, terminate and stock return, each with a configurable number of days and run statistics.
- **Sequential invoice numbers**: [`app/Listeners/InvoiceNumberListener.php:35`](../../saas-and-billing/billing/vendored/Paymenter/app/Listeners/InvoiceNumberListener.php#L35) `setNumber`. Takes the counter row with a lock inside a transaction, supports year, month and day in the format, and can delay numbering until payment for pro forma invoices.
- **Prorated service upgrade price**: [`app/Models/ServiceUpgrade.php:76`](../../saas-and-billing/billing/vendored/Paymenter/app/Models/ServiceUpgrade.php#L76) `calculatePrice`. Prorates plan and option differences by remaining days, applies tax and quantity, and caps a refund at what was really paid.
- Use it to: suspend service when invoice is overdue; hosting billing panel in Laravel; record gateway payment once; gapless invoice numbers in Laravel; prorated service upgrade
- Copy with it: `app/Models/InvoiceTransaction.php`; `app/Models/Invoice.php`; `app/Enums/InvoiceTransactionStatus.php`; `app/Services/Service/RenewServiceService.php`
- Needs: Laravel; Livewire and Filament for the interface; MySQL or MariaDB
- Change: Lift addPayment and InvoiceNumberListener with your own models. For the cron, split the steps into separate transactions or queued jobs. Use Stripe's official library instead of the included webhook check.
- Watch out: addPayment overwrites the status, so a late processing event can undo a succeeded payment. Amounts are floats, and the Stripe gateway multiplies by 100 for every currency, which is wrong for zero-decimal ones. Its signature check ignores the timestamp age, so old webhooks can be replayed. The cron runs all steps in one database transaction and dispatches suspend jobs inside it. Proration counts a month as 30 days.

### polarsource/polar

**Adapt** · `Apache-2.0` · [local copy](../../saas-and-billing/billing/vendored/polar/) · [upstream](https://github.com/polarsource/polar)

Python FastAPI billing server on Postgres, Redis and Dramatiq. It signs and delivers webhooks in order, turns plan, seat and unit changes into prorated credit and debit entries, and drives renewals by reading due dates straight from the subscriptions table.

- **Ordered webhook delivery with retries and rate-limit cooldown**: [`server/polar/webhook/tasks.py:116`](../../saas-and-billing/billing/vendored/polar/server/polar/webhook/tasks.py#L116) `_webhook_event_send`. Holds an event back while earlier ones are pending, honours Retry-After on 429 through a shared Redis cooldown per tenant and host, counts only real HTTP attempts for back-off, and stores each response cut to 2,048 characters with null bytes removed.
- **HTTP transport that blocks private addresses**: [`server/polar/kit/http.py:181`](../../saas-and-billing/billing/vendored/polar/server/polar/kit/http.py#L181) `SSRFSafeTransport`. Resolves the host, rejects private, loopback, link-local and reserved IPs, then connects to that same checked IP, which stops DNS rebinding. Redirect targets are checked too, while SNI and Host stay unchanged.
- **Proration for plan, seat and unit changes**: [`server/polar/subscription/update.py:473`](../../saas-and-billing/billing/vendored/polar/server/polar/subscription/update.py#L473) `generate_subscription_update`. Makes a credit for unused time and a debit for the new plan, applies the discount to both old and new amounts instead of the difference, and supports invoice now, prorate, next period and cycle reset.
- **Renewal scheduler with no separate job table**: [`server/polar/subscription/scheduler.py:161`](../../saas-and-billing/billing/vendored/polar/server/polar/subscription/scheduler.py#L161) `SubscriptionJobStore`. An APScheduler store that reads the next period end from the subscription rows. A conditional update of scheduler_locked_at lets only one of several schedulers enqueue each renewal.
- Use it to: send signed webhooks with retries in order; prorate subscription upgrade or downgrade; block SSRF in outgoing webhooks; schedule subscription renewals from the database; seat based billing proration
- Copy with it: `server/polar/webhook/service.py`; `server/polar/webhook/repository.py`; `server/polar/webhook/constants.py`; `server/polar/worker`; `server/polar/models/subscription_update.py`; `server/polar/models/discount.py`
- Needs: PostgreSQL; Redis; dramatiq; apscheduler; SQLAlchemy; httpx2 and httpcore2; standardwebhooks
- Change: SSRFSafeTransport and retry_after_seconds lift out almost alone; drop the settings import. For webhooks, swap the actor decorator, the middleware getters and settings for yours. For proration, replace the ORM models with plain records.
- Watch out: The scheduler commits its lock before sending the job, so a crash between the two leaves that subscription locked; no release was seen in the files read. update.py imports Decimal from the third-party parse package instead of decimal. Product prorations use round while seat and unit ones truncate with int. Development mode records deliveries as 200 without sending.

### SolidInvoice/SolidInvoice

**Adapt** · `MIT` · [local copy](../../saas-and-billing/billing/vendored/SolidInvoice/) · [upstream](https://github.com/SolidInvoice/SolidInvoice)

Symfony invoicing application using exact decimal numbers. Tax is worked out per line and per invoice from saved tax snapshots; manual payments are recorded and voided with client credit kept in step.

- **Line tax calculator**: [`src/TaxBundle/Calculator/LineTaxCalculator.php:51`](../../saas-and-billing/billing/vendored/SolidInvoice/src/TaxBundle/Calculator/LineTaxCalculator.php#L51) `LineTaxCalculator`. Handles inclusive, exclusive, flat and compound taxes in sequence, keeps exempt and zero-rated categories apart, and reads rate snapshots so later rate changes do not alter old invoices.
- **Record and void manual payments**: [`src/PaymentBundle/Manager/ManualPaymentManager.php:56`](../../saas-and-billing/billing/vendored/SolidInvoice/src/PaymentBundle/Manager/ManualPaymentManager.php#L56) `ManualPaymentManager`. Locks client credit and payment rows, checks currency, status and date, credits overpayment, and on void reverses that credit or refuses if it was already spent. Reopens the invoice without sending its notifications again.
- **Invoice-level and withholding tax**: [`src/TaxBundle/Calculator/InvoiceTaxCalculator.php:47`](../../saas-and-billing/billing/vendored/SolidInvoice/src/TaxBundle/Calculator/InvoiceTaxCalculator.php#L47) `InvoiceTaxCalculator`. Separates taxes added to the total, taxes withheld by the client and information-only rows, which simple calculators merge.
- Use it to: calculate inclusive and compound invoice tax; record and void a manual payment; withholding tax on invoice; recurring invoice schedule in PHP
- Copy with it: `src/TaxBundle/Calculator`; `src/TaxBundle/Tests/Calculator`
- Needs: Symfony; Doctrine ORM; brick/math
- Change: The two tax calculators depend mostly on brick/math and small value objects; map your line and tax records to their interfaces. The payment manager is tied to Doctrine, Symfony Workflow and event listeners that settle invoices.
- Watch out: The document discount is taken from the total after tax and the tax amount is not reduced, which may be wrong for your tax rules. Auto-increment numbering is the highest number plus one without a lock. The next-run lookup counts from now, so an 'after N times' limit is not applied there. The recurring handler checks for today's invoice and then creates it with no lock seen.

### akaunting/akaunting

**Reference only** · `BUSL-1.1` · link only · [upstream](https://github.com/akaunting/akaunting)

Laravel accounting application. A console command expands each recurrence rule into dates, removes the dates that already have a document, and clones the template invoice or transaction for each missing date up to today.

- **Recurring documents that catch up without duplicates**: [`app/Console/Commands/RecurringCheck.php:262`](https://github.com/akaunting/akaunting/blob/3ca1adde3374ab1c761eba3ea5e4c57d762184ab/app/Console/Commands/RecurringCheck.php#L262) (upstream) `getRemainingSchedules`. Works out missing dates from existing child records, so a stopped cron catches up later. A child whose date a user edited is matched to the nearest due date, so it is not created a second time.
- **Recurrence rule with end-of-month handling**: [`app/Traits/Recurring.php:98`](https://github.com/akaunting/akaunting/blob/3ca1adde3374ab1c761eba3ea5e4c57d762184ab/app/Traits/Recurring.php#L98) (upstream) `getRecurringSchedule`. Uses the last-day-of-month fix and raises the expansion limit by the periods already passed, so old unlimited schedules do not end on their own.
- Use it to: create recurring invoices and catch up missed dates; recurrence rules for invoices in PHP; avoid duplicate recurring invoices
- Needs: Laravel; simshaun/recurr
- Change: BUSL-1.1: do not copy. Use the recurr library directly and rewrite the idea: compute due dates, subtract created ones, create the rest inside a transaction that also takes the next number.
- Watch out: Nothing seen in the code read stops two overlapping runs from creating the same date. Errors for one document are reported and skipped. Totals elsewhere in the project use floats with rounding.

### crater-invoice-inc/crater

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/crater-invoice-inc/crater)

Laravel invoicing application. Invoice numbers come from a format string with placeholders, and each active recurring invoice is registered as its own cron entry that clones itself into a draft invoice.

- **Invoice number format with placeholders**: [`app/Services/SerialNumberFormatter.php:13`](https://github.com/crater-invoice-inc/crater/blob/05d5ce26fdd8d9466009163444e944259bc0cc2a/app/Services/SerialNumberFormatter.php#L13) (upstream) `SerialNumberFormatter`. Supports padded company and customer sequences, date parts, random parts, customer prefix and fixed text in one format string that users can edit.
- Use it to: format invoice numbers with placeholders; invoice number per customer sequence; recurring invoice from cron expression
- Needs: Laravel; dragonmantank/cron-expression; vinkla/hashids
- Change: AGPL-3.0: do not copy into closed code. Reuse only the placeholder idea and allocate the number from a locked counter row.
- Watch out: The next number is the highest existing one plus one with no lock, so parallel requests can get the same number. Any request carrying a format parameter overrides the company format. Recurring runs depend on the scheduler firing in the right minute, so missed runs are not caught up. The next run date is computed from the start date, not from now.

### flexprice/flexprice

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/flexprice/flexprice)

Go billing backend with metering, wallets and subscriptions. The proration package turns a change into credit and charge lines; the wallet repository spends prepaid credit lots in priority and expiry order.

- **Proration calculator with refund cap**: [`internal/domain/proration/calculator.go:37`](https://github.com/flexprice/flexprice/blob/810b81d1e1a269bf28412ac2dacb497cd4c4da85/internal/domain/proration/calculator.go#L37) (upstream) `Calculate`. Credits only plans paid in advance, caps the credit at what was paid minus credits already given, rounds to the currency's precision and treats immediate and end-of-period cancellation differently.
- **Find and spend prepaid credit lots**: [`internal/repository/ent/wallet.go:300`](https://github.com/flexprice/flexprice/blob/810b81d1e1a269bf28412ac2dacb497cd4c4da85/internal/repository/ent/wallet.go#L300) (upstream) `FindEligibleCredits`. Reads from the writer database, skips expired lots, orders by priority, then expiry, then largest amount, and pages until the debit is covered. The wallet service takes a lock per wallet around operations.
- Use it to: prorate a subscription change in Go; spend prepaid wallet credits by expiry; cap refund credit at amount paid; timezone safe billing proration
- Needs: PostgreSQL; ent; shopspring/decimal
- Change: AGPL-3.0, and internal/ee has a separate enterprise licence that requires a paid agreement for production use. Do not copy; run it as a service or write the rules again.
- Watch out: Calculate always passes the second-based strategy, although its comments say the strategy comes from the parameters. Quantity changes skip the refund cap. ConsumeCredits returns without error when the lots do not cover the full amount, so the caller must check. Core services such as invoice, billing and wallet sit in the enterprise-licensed folder.

### getlago/lago

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/getlago/lago)

The repository holds deployment files, connectors and a Go events processor. The billing engine itself is not here: api and front are git submodules. The processor reads raw usage events from Kafka, enriches them with subscription and charge data, and produces enriched and pay-in-advance events.

- **Per-record retry that remembers finished steps**: [`events-processor/processors/pipeline/records.go:22`](https://github.com/getlago/lago/blob/3a56e4a8910dc379553bd8d7b9be13a45372c4e1/events-processor/processors/pipeline/records.go#L22) (upstream) `Batch`. Only failed records are retried, each keeping a bitmask of steps already done so nothing is produced twice within the process. Records older than the maximum retry age go to a dead letter queue, and each kind of failure is reported once.
- **Kafka partition consumer that never blocks the poll loop**: [`events-processor/config/kafka/consumer.go:64`](https://github.com/getlago/lago/blob/3a56e4a8910dc379553bd8d7b9be13a45372c4e1/events-processor/config/kafka/consumer.go#L64) (upstream) `PartitionConsumer`. Pauses only the partition being retried, commits the finished prefix during the retry, doubles the back-off up to a cap, and leaves work uncommitted for the next owner when the partition is taken away.
- Use it to: process usage events from Kafka; retry failed Kafka records without blocking partitions; dead letter queue for billing events; enrich metering events in Go
- Needs: Kafka; Redis; PostgreSQL; franz-go
- Change: AGPL-3.0: do not copy into closed code. Run Lago as a separate service through its API, or write the pattern again: step bitmask per record, pause one partition, commit the done prefix.
- Watch out: Step progress lives in memory, so after a crash or rebalance already-produced events can be sent again and consumers must deduplicate. Records that are not valid JSON are logged and committed, not sent to the dead letter queue.
- README says otherwise: The billing engine is not in this repository; .gitmodules points to lago-api and lago-front, which were not read.

### invoiceninja/invoiceninja

**Reference only** · `Elastic-2.0` · link only · [upstream](https://github.com/invoiceninja/invoiceninja)

Laravel invoicing application. Auto billing uses client credits and unapplied payments first, then charges a saved gateway token; the bank job turns imported bank transactions into payments against one or more invoices.

- **Auto billing with credits first and a try limit**: [`app/Services/Invoice/AutoBillInvoice.php:43`](https://github.com/invoiceninja/invoiceninja/blob/40a67c46068791a36990b208e1f189a3cf83e392/app/Services/Invoice/AutoBillInvoice.php#L43) (upstream) `AutoBillInvoice`. Counts the attempt before charging, stores a payment hash with the exact invoices and fee, resets the counter on success and turns auto billing off after three failures.
- **Bank transaction to invoice payment**: [`app/Jobs/Bank/MatchBankTransactions.php:318`](https://github.com/invoiceninja/invoiceninja/blob/40a67c46068791a36990b208e1f189a3cf83e392/app/Jobs/Bank/MatchBankTransactions.php#L318) (upstream) `createPayment`. Locks each invoice row, spreads one bank amount over several invoices including partial payment, and links payment, invoices and bank record.
- Use it to: auto bill saved card for an invoice; match bank transactions to invoices; apply client credits before charging a card; stop retrying failed auto payments
- Needs: Laravel; MySQL; a payment gateway
- Change: Elastic-2.0 forbids offering it as a hosted service and is not a normal open-source licence. Do not copy; use its API or rewrite the flow: count the try, save intent, charge, confirm by webhook.
- Watch out: After credits are applied, the balance is cast to int before the zero check, so a remainder below 1.00 is treated as paid and never charged. The bank job checks whether a transaction was already converted without locking that row, and creates the payment after the invoice transaction has committed. Amounts are floats.

### meteroid-oss/meteroid

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/meteroid-oss/meteroid)

Rust billing platform whose billing-core crate declares itself free of database, clock and network. It derives every charge due at an instant from subscription facts, compares that with issued lines, and plans bills, credits and prepaid credit draws in whole minor units.

- **Prepaid credit allocation across restricted grants**: [`modules/meteroid/crates/billing-core/src/credit/allocation.rs:452`](https://github.com/meteroid-oss/meteroid/blob/242471359506253c5bb4a5096b136d2fc4a0caf8/modules/meteroid/crates/billing-core/src/credit/allocation.rs#L452) (upstream) `allocate`. Orders grants by scope, priority, expiry, promotional before paid, then age. A second pass with augmenting paths reroutes credit so overlapping product or subscription limits do not strand usable balance. Sums are overflow checked.
- **Reconcile what should have been billed with what was**: [`modules/meteroid/crates/billing-core/src/reconcile.rs:98`](https://github.com/meteroid-oss/meteroid/blob/242471359506253c5bb4a5096b136d2fc4a0caf8/modules/meteroid/crates/billing-core/src/reconcile.rs#L98) (upstream) `reconcile`. Returns bill, credit-this-line or short-by amounts. Credits never exceed what a line has left, voided lines are not billed again, and unused time is split by largest remainder so the parts add up exactly.
- Use it to: design a pure billing engine; apply prepaid credits to an invoice; reconcile expected charges with issued invoices; credit back unused time across invoice lines
- Needs: Rust; rust_decimal; chrono; common-domain and common-utils crates from the same workspace
- Change: AGPL-3.0: do not copy into closed code. Run Meteroid as a service, or build your own from the same design: facts in, charges out, then a diff against issued lines.
- Watch out: The code cites internal rule numbers such as R-079 whose text was not found in the files read. evaluate.rs is over 2,100 lines and only its first 420 were read. The crate depends on other crates in the workspace.

---
[← Subscription & Usage-Based Billing](./README.md) · [All best parts](../../BEST-PARTS.md)
