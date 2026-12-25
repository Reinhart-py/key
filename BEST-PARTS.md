# Best Parts Index

**Do not build it from scratch.** Find your task below, open the file named there, and reuse it. Each entry was written after reading the project's code, not its README.

152 of 955 projects read: 30 reuse as is, 52 adapt, 59 reference only, 11 skip.

```bash
python scripts/find.py --code verify webhook signature     # search every best part by task
```

- **Reuse as is**: copy or import it nearly unchanged. **Adapt**: good core that needs untangling. **Reference only**: learn from it, do not copy, usually because of its licence. **Skip**: nothing worth taking.
- Line numbers and symbols are checked against the files by `scripts/collection_best.py`. The code was read, **not run**: test what you take.
- Keep each package's `LICENSE` with the code you copy.
- Machine-readable: [`BEST-PARTS.json`](./BEST-PARTS.json). How entries are written: [contract](./collection/best-parts/CONTRACT.md).

## [Customer Relationship Management (CRM)](./commerce/crm/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Let an AI agent read CRM data safely | **marmelab/atomic-crm** [`supabase/functions/mcp/validateSql.ts:148`](./commerce/crm/examples/atomic-crm/supabase/functions/mcp/validateSql.ts#L148) | The only one read that parses the SQL and also runs it under the user's row security. |
| Merge duplicate contacts | **marmelab/atomic-crm** [`supabase/functions/merge_contacts/index.ts:80`](./commerce/crm/examples/atomic-crm/supabase/functions/merge_contacts/index.ts#L80) | MIT, short, and runs in one transaction. |
| Send webhooks to addresses users type in | **krayin/laravel-crm** [`packages/Webkul/Automation/src/Services/WebhookService.php:180`](./commerce/crm/vendored/laravel-crm/packages/Webkul/Automation/src/Services/WebhookService.php#L180) | MIT and guards against internal addresses, redirects and DNS changes. |
| Import contacts or leads from a file | **krayin/laravel-crm** [`packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php:23`](./commerce/crm/vendored/laravel-crm/packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php#L23) | Validates first and runs in queued batches with errors per row. |
| Turn incoming email into tickets or notes | **freescout-help-desk/freescout** [`app/Console/Commands/FetchEmails.php:519`](https://github.com/freescout-help-desk/freescout/blob/30dddf7de90a037b56297c5190c243c8e58ef512/app/Console/Commands/FetchEmails.php#L519) (upstream) | Covers the most mail quirks of those read. Reference only. |
| Run multi-step automations | **erxes/erxes** [`apps/api/src/modules/automations/engine.ts:309`](https://github.com/erxes/erxes/blob/c1d29caeb0ad4bcb85089762d36ac96dcedb7716/apps/api/src/modules/automations/engine.ts#L309) (upstream) | Best crash and retry design of those read. Reference only. |

## [Headless Commerce & Storefronts](./commerce/ecommerce/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Split a discount or fee across order lines to the cent | **Sylius/Sylius** [`src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributor.php:20`](https://github.com/Sylius/Sylius/blob/f7e0884f1bb149ea4e3a84097ec377acbb4bad22/src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributor.php#L20) (upstream) | Small, integer-only, permissive licence, and the parts always add up. |
| Hold stock during checkout without overselling | **saleor/saleor** [`saleor/warehouse/reservations.py:91`](./saas-and-billing/saas/vendored/saleor/saleor/warehouse/reservations.py#L91) | Permissive licence, expiring holds, ordered row locks and several warehouses. |
| Turn a Stripe payment into exactly one order | **bagisto/bagisto** [`packages/Webkul/Stripe/src/Http/Controllers/StripeController.php:179`](./saas-and-billing/saas/vendored/bagisto/packages/Webkul/Stripe/src/Http/Controllers/StripeController.php#L179) | Handles the redirect and webhook race, the amount check and early refunds in one file. |
| Deliver outgoing webhooks reliably | **shopware/shopware** [`src/Core/Framework/Webhook/Outbox/StreamLockService.php:40`](./commerce/ecommerce/vendored/shopware/src/Core/Framework/Webhook/Outbox/StreamLockService.php#L40) | Durable MySQL outbox with leases, fair order and recovery from dead workers. |
| Track authorised, charged and refunded amounts | **saleor/saleor** [`saleor/payment/transaction_item_calculations.py:352`](./saas-and-billing/saas/vendored/saleor/saleor/payment/transaction_item_calculations.py#L352) | Rebuilds every total from provider events, so late or failed events are accounted for. |
| Generate sequential order or invoice numbers | **shopware/shopware** [`src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/IncrementSqlStorage.php:30`](./commerce/ecommerce/vendored/shopware/src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/IncrementSqlStorage.php#L30) | One atomic upsert, so no duplicates under load; gaps are possible. |
| Compute booking marketplace fees and cancellation refunds | **Cocolabs-SAS/cocorico** [`src/Cocorico/CoreBundle/Model/Manager/BookingManager.php:814`](./commerce/ecommerce/vendored/cocorico/src/Cocorico/CoreBundle/Model/Manager/BookingManager.php#L814) | The only one of these projects read with fees for both sides and cancellation policies. |
| Import and validate a large product CSV | **bagisto/bagisto** [`packages/Webkul/DataTransfer/src/Helpers/Importers/Concerns/ValidatesInChunks.php:67`](./saas-and-billing/saas/vendored/bagisto/packages/Webkul/DataTransfer/src/Helpers/Importers/Concerns/ValidatesInChunks.php#L67) | Resumable chunks, parallel jobs and duplicate checks across chunks. |
| Hold stock while a shopper pays | **spree/spree** [`spree/core/app/services/spree/stock_reservations/reserve.rb:3`](./commerce/ecommerce/vendored/spree/spree/core/app/services/spree/stock_reservations/reserve.rb#L3) | The only one here with timed holds that expire, and it locks rows in a fixed order. |
| Settle orders from payment webhooks without double processing | **spree/spree** [`spree/core/app/workflows/spree/payments/handle_webhook.rb:9`](./commerce/ecommerce/vendored/spree/spree/core/app/workflows/spree/payments/handle_webhook.rb#L9) | Handles repeats, late payments and order completion around one order lock. |
| Split an order into shipments across stock locations | **solidusio/solidus** [`core/app/models/spree/stock/simple_coordinator.rb:22`](./commerce/ecommerce/vendored/solidus/core/app/models/spree/stock/simple_coordinator.rb#L22) | Every step can be replaced and it reports exactly what is short. |
| Combine promotions and discounts | **solidusio/solidus** [`promotions/app/models/solidus_promotions/order_adjuster/discount_order.rb:5`](./commerce/ecommerce/vendored/solidus/promotions/app/models/solidus_promotions/order_adjuster/discount_order.rb#L5) | Lanes make clear which discounts stack and which compete. |
| Validate EU and UK VAT numbers | **yolk/valvat** [`lib/valvat/lookup/vies.rb:11`](./commerce/ecommerce/vendored/valvat/lib/valvat/lookup/vies.rb#L11) | Complete in the local copy, with syntax, checksum and official lookups. |
| Instant cart updates in a React storefront | **vercel/commerce** [`components/cart/cart-context.tsx:207`](./commerce/ecommerce/examples/nextjs-commerce/components/cart/cart-context.tsx#L207) | Small, complete locally and uses React's own useOptimistic. |
| Re-rank search or category results from shopper clicks | **metarank/metarank** [`src/main/scala/ai/metarank/flow/TrainBuffer.scala:151`](./commerce/ecommerce/vendored/metarank/src/main/scala/ai/metarank/flow/TrainBuffer.scala#L151) | The only project here that builds leak-free training data and trains a ranking model. |
| Shopify customer login and edge caching | **Shopify/hydrogen** [`packages/hydrogen/src/customer-account/session.ts:477`](./commerce/ecommerce/vendored/hydrogen/packages/hydrogen/src/customer-account/session.ts#L477) | Covers the login edge cases that a quick OAuth flow misses. |

## [Enterprise Resource Planning (ERP) & Accounting Engines](./commerce/erp/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Post journal entries safely | **aureuserp/aureuserp** [`plugins/webkul/accounts/src/Services/JournalPoster.php:35`](./commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/JournalPoster.php#L35) | MIT, repeat-safe and checks balance. |
| Match payments to invoices | **aureuserp/aureuserp** [`plugins/webkul/accounts/src/Services/Reconciler.php:18`](./commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/Reconciler.php#L18) | The only permissive one read with partial and multi-currency matching. |
| Handle exact money in several currencies | **ledger/ledger** [`src/amount.cc:127`](./saas-and-billing/ledgers-and-accounting/vendored/ledger-ledger/src/amount.cc#L127) | BSD licence and exact fractions, not floats. |
| Value stock with FIFO | **ledgersmb/LedgerSMB** [`sql/modules/COGS.sql:144`](https://github.com/ledgersmb/LedgerSMB/blob/0dddea077bcf922e32e845400953b6391e0b26ae/sql/modules/COGS.sql#L144) (upstream) | Short and explains back orders and returns. Reference only. |

## [HRMS & India Payroll (PF, ESI, TDS, Leave)](./commerce/hr-and-payroll/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Run Indian payroll deductions | **devag7/jantahr** [`packages/backend/src/modules/payroll/engine/statutory.ts:48`](https://github.com/devag7/jantahr/blob/f4127c173a4b95bc03bca114a61f38b937adce65/packages/backend/src/modules/payroll/engine/statutory.ts#L48) (upstream) | Small, separate functions with dated rules. Reference only. |
| Spread income tax over the year | **frappe/hrms** [`hrms/payroll/doctype/salary_slip/salary_slip.py:2057`](https://github.com/frappe/hrms/blob/454b953616d6a5e15693e1d3acc3dad192999eae/hrms/payroll/doctype/salary_slip/salary_slip.py#L2057) (upstream) | Handles past tax, bonuses and unpaid days. Reference only. |
| Let admins change tax rules | **horilla-opensource/horilla** [`payroll/methods/tax_calc.py:45`](https://github.com/horilla/horilla-hr/blob/6f5811b7f0395f6279b8156e0d365b73b09711b9/payroll/methods/tax_calc.py#L45) (upstream) | Slabs, rebate and cess are data, and preview uses the same function. Reference only. |

## [Inventory Control & Warehouse Management (WMS)](./commerce/inventory-and-wms/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Change and split stock safely | **inventree/InvenTree** [`src/backend/InvenTree/stock/models.py:3012`](./commerce/inventory-and-wms/vendored/InvenTree/src/backend/InvenTree/stock/models.py#L3012) | MIT, with row locks and a history entry for each change. |
| Hold stock during checkout | **Inventoros/Inventoros** [`app/Domains/Stock/Services/StockReservationService.php:46`](https://github.com/Inventoros/Inventoros/blob/9559ed25874e8bdece55f6ac4abc99a913318c66/app/Domains/Stock/Services/StockReservationService.php#L46) (upstream) | Has expiry, repeat-safe holds and a fixed lock order. Reference only. |
| Suggest where to pick an order | **fjykTec/ModernWMS** [`backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs:573`](./commerce/inventory-and-wms/vendored/ModernWMS/backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs#L573) | Apache-2.0 and subtracts every kind of committed stock. |
| Plan production and supply | **frePPLe/frepple** [`src/solver/solverdemand.cpp:15`](./commerce/inventory-and-wms/vendored/frepple/src/solver/solverdemand.cpp#L15) | MIT and a real solver with limits and rollback. |
| Score product data completeness | **akeneo/pim-community-dev** [`src/Akeneo/Pim/Enrichment/Component/Product/Completeness/Model/CompletenessProductMask.php:42`](https://github.com/akeneo/pim-community-dev/blob/755f959efaf4844cf00c4b22b68b32e9f3238a61/src/Akeneo/Pim/Enrichment/Component/Product/Completeness/Model/CompletenessProductMask.php#L42) (upstream) | Simple idea that handles channels and languages. Reference only. |

## [Payment Gateways & Webhook Verification](./commerce/payment-gateways/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Verify Stripe webhooks | **stripe/stripe-python** [`stripe/_webhook.py:122`](./data-and-backend/integrations/vendored/stripe-python/stripe/_webhook.py#L122) | The real verifier: secret rotation, age limit, constant-time comparison and a clear reason on failure. The sample servers only call it. |
| Verify Razorpay webhooks and checkout callbacks | **razorpay/razorpay-node** [`lib/utils/razorpay-utils.js:71`](./commerce/payment-gateways/vendored/razorpay-node/lib/utils/razorpay-utils.js#L71) | Handles order, subscription and payment-link signatures plus webhooks in one dependency-free file, and refuses empty secrets. |
| Process payment events once and in a safe order | **velixio/paymux** [`internal/core/state/state.go:101`](./commerce/payment-gateways/vendored/paymux/internal/core/state/state.go#L101) | The only project here with real payment state logic: late success, duplicates, mismatched amounts and success after cancel. Pair it with internal/inbound/inbound.go. |
| Take a one-time card payment on a hosted page | **stripe-samples/checkout-one-time-payments** [`server/node/server.js:100`](./commerce/payment-gateways/examples/stripe-samples/checkout-one-time-payments/server/node/server.js#L100) | Smallest full flow, in eight server stacks, with raw-body capture done right. |
| Embed a payment form in a React or Next.js page | **stripe-samples/accept-a-payment** [`payment-element/server/nextjs/components/CheckoutForm.tsx:10`](./commerce/payment-gateways/examples/stripe-samples/accept-a-payment/payment-element/server/nextjs/components/CheckoutForm.tsx#L10) | Ready component with loading and error states around Stripe's Payment Element. |
| Sell subscriptions with plan changes in your own UI | **stripe-samples/subscription-use-cases** [`fixed-price-subscriptions/server/nextjs/app/api/create-subscription/route.ts:5`](./commerce/payment-gateways/examples/stripe-samples/subscription-use-cases/fixed-price-subscriptions/server/nextjs/app/api/create-subscription/route.ts#L5) | Covers create, preview, change and cancel with current API fields, and also has metered billing. |
| Support several payment gateways behind one API | **velixio/paymux** [`pkg/connector/httpclient.go:72`](./commerce/payment-gateways/vendored/paymux/pkg/connector/httpclient.go#L72) | Has a common connector interface, a safe provider HTTP client and rule-based routing (internal/routing, upstream) already separated from the engine. |
| Issue cards and show their details safely | **stripe-samples/issuing** [`issuing-elements/client/html/index.js:19`](./commerce/payment-gateways/vendored/issuing/issuing-elements/client/html/index.js#L19) | Shows the nonce and ephemeral-key exchange needed to display a card number without handling it. |
| Receive and verify Stripe webhooks in Next.js | **stripe/stripe-node** [`examples/webhook-signing/nextjs/app/api/webhooks/route.ts:7`](./commerce/payment-gateways/examples/stripe-node-samples/examples/webhook-signing/nextjs/app/api/webhooks/route.ts#L7) | Always verifies the raw body and fails if the secret is not set. The Next.js webhooks in stripe-samples/link and stripe-samples/identity accept unsigned events. |
| Verify an HMAC-signed payment webhook outside Stripe | **Adyen/adyen-node-api-library** [`src/utils/hmacValidator.ts:26`](./commerce/payment-gateways/vendored/adyen-node-api-library/src/utils/hmacValidator.ts#L26) | Constant-time comparison and strict key checks; Square's helper compares with ===. |
| Retry payment API calls without charging twice | **stripe/stripe-node** [`src/RequestSender.ts:63`](./commerce/payment-gateways/vendored/stripe-node/src/RequestSender.ts#L63) | Covers connection errors as well as server errors and adds idempotency keys to v1 POSTs. |
| Fail over to another processor after a decline | **juspay/hyperswitch** [`crates/router/src/core/payments/retry.rs:44`](./commerce/payment-gateways/vendored/hyperswitch/crates/router/src/core/payments/retry.rs#L44) | The only project here that decides per decline reason whether another processor is worth trying. |
| Build a card payment form in React | **stripe/react-stripe-js** [`src/components/Elements.tsx:77`](./commerce/payment-gateways/vendored/react-stripe-js/src/components/Elements.tsx#L77) | Maintained package that handles StrictMode, server rendering and cleanup. |
| Load a payment provider's script in the browser | **paypal/paypal-js** [`packages/paypal-js/src/v6/load-script-with-retry.ts:103`](./commerce/payment-gateways/vendored/paypal-js/packages/paypal-js/src/v6/load-script-with-retry.ts#L103) | Has delayed retries, a timeout and recovery of slow scripts, which the Stripe loader lacks. |
| Let an AI agent pay bills without paying twice | **stripe-samples/agents** [`invoice-payer/src/agent.ts:19`](./commerce/payment-gateways/examples/stripe-samples/agents/invoice-payer/src/agent.ts#L19) | Saves its state before acting and sends failures to a person instead of retrying. |

## [Point of Sale (POS) & India GST Billing](./commerce/pos-and-billing/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Record a payment without charging twice | **posnic/pos** [`api/src/services/invoice-sync.js:275`](https://github.com/Posnic/POS/blob/021afdf0c4d66a3a4486c071b87c4360d6b57486/api/src/services/invoice-sync.js#L275) (upstream) | Request ids and resume after a crash. Reference only. |
| Handle returns and store credit | **CRIZA-LABS/crizavoise** [`lib/database/return_service.dart:22`](https://github.com/CRIZA-LABS/crizavoise/blob/ac388830d125ea19069288b096a796a5386fc2f4/lib/database/return_service.dart#L22) (upstream) | Covers all three settlement choices with clear limits. Reference only. |
| Show invoice paid and overdue status | **CRIZA-LABS/crizavoise** [`lib/domain/invoice_calculator.dart:3`](https://github.com/CRIZA-LABS/crizavoise/blob/ac388830d125ea19069288b096a796a5386fc2f4/lib/domain/invoice_calculator.dart#L3) (upstream) | Tiny functions without database code. Reference only. |

## [Discord Bots & Slash Commands](./messaging/discord/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Call the Discord REST API safely from JavaScript | **discordjs/discord.js** [`packages/rest/src/lib/handlers/SequentialHandler.ts:26`](./messaging/discord/vendored/discord.js/packages/rest/src/lib/handlers/SequentialHandler.ts#L26) | Handles bucket hashes, global limits and hidden sub-limits. |
| Verify Discord interactions sent over HTTP | **bwmarrin/discordgo** [`interactions.go:625`](./messaging/discord/vendored/discordgo/interactions.go#L625) | One small function that also restores the request body. |
| Buttons that keep working after a restart | **Rapptz/discord.py** [`examples/views/persistent.py:40`](./messaging/discord/examples/discord-py-examples/examples/views/persistent.py#L40) | Stores the needed id in the button itself and checks the clicker. |
| Start a new bot with command and event folders | **discordjs/discord.js** [`packages/create-discord-bot/template/TypeScript/src/util/loaders.ts:21`](./messaging/discord/vendored/discord.js/packages/create-discord-bot/template/TypeScript/src/util/loaders.ts#L21) | A complete small template that is present locally. |

## [Transactional Email, Templates & Local Testing](./messaging/email/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Send transactional email through an API | **resend/resend-node** [`src/resend.ts:204`](./data-and-backend/integrations/vendored/resend-node/src/resend.ts#L204) | Complete local client that returns errors as values and supports idempotency keys |
| Verify email provider webhooks | **resend/resend-python** [`resend/webhooks/_webhooks.py:27`](./messaging/email/vendored/resend-python/resend/webhooks/_webhooks.py#L27) | Standard library only, and it checks timestamp age and key rotation, which the Mailgun and SendGrid checks do not |
| Build HTML emails that survive Gmail and Outlook | **resend/react-email** [`packages/react-email/src/components/tailwind/tailwind.tsx:115`](./messaging/email/vendored/react-email/packages/react-email/src/components/tailwind/tailwind.tsx#L115) | Handles CSS inlining and Gmail limits, and has ready templates locally |
| Send over SMTP with pooling and rate limits | **nodemailer/nodemailer** [`src/smtp-pool/index.ts:98`](./messaging/email/vendored/nodemailer/src/smtp-pool/index.ts#L98) | Pooling, requeue with backoff and cancel in one transport |
| Deliver mail yourself, with tracking | **postalserver/postal** [`app/senders/smtp_sender.rb:3`](./messaging/email/vendored/postal/app/senders/smtp_sender.rb#L3) | Only permissive project here with direct MX delivery, soft and hard failure rules and tracking |
| Design a bulk campaign sender that can resume | **knadh/listmonk** [`internal/manager/pipe.go:95`](https://github.com/knadh/listmonk/blob/41ada938d582373bf9234847a8d04cfea19bfb36/internal/manager/pipe.go#L95) (upstream) | Safe checkpoint, error pause and send window in one short file; AGPL, so reference only |
| Test email in development | **axllent/mailpit** [`internal/smtpd/chaos/chaos.go:33`](https://github.com/axllent/mailpit/blob/1f1ccd007e399c83911634a56ba42edf9ae2bbf5/internal/smtpd/chaos/chaos.go#L33) (upstream) | Catches mail and can fake SMTP failures so you can test retries |

## [Facebook Graph API & Page Integrations](./messaging/facebook/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Send Facebook leads to a CRM or sheet | **saizul/meta-lead-ads-sync** [`src/processor.ts:44`](./messaging/facebook/examples/meta-lead-ads-sync/src/processor.ts#L44) | The only one read here with claims, per-destination retry and crash recovery. |
| Verify a Meta webhook signature | **saizul/meta-lead-ads-sync** [`src/signature.ts:21`](./messaging/facebook/examples/meta-lead-ads-sync/src/signature.ts#L21) | Strict format, constant-time and no dependencies; the same header is used by WhatsApp. |
| Read lead data from the Graph API with retries | **saizul/meta-lead-ads-sync** [`src/graph.ts:48`](./messaging/facebook/examples/meta-lead-ads-sync/src/graph.ts#L48) | Separates temporary Graph codes from permanent ones. |
| Parse signed_request or exchange tokens in Python | **mobolic/facebook-sdk** [`facebook/__init__.py:478`](./messaging/facebook/examples/facebook-sdk-python/facebook/__init__.py#L478) | One file covers signed requests, paging and token exchange. |
| Send CRM events to the Conversions API | **fbsamples/lead-ads-webhook-sample** [`omni/prjOmniCapi/workers/SignalSender.cs:14`](./messaging/facebook/examples/lead-ads-webhook-sample/omni/prjOmniCapi/workers/SignalSender.cs#L14) | The only Conversions API sender in this group. |

## [Instagram Platform & Messaging](./messaging/instagram/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Log in Instagram business accounts and keep tokens fresh | **amirsarhang/instagram-php-sdk** [`src/Auth/OAuth.php:27`](./messaging/instagram/examples/instagram-php-sdk/src/Auth/OAuth.php#L27) | Covers the whole code, short token, long token and refresh chain with unit tests. The Python SDK leaves OAuth out on purpose. |
| Publish images, reels, stories and carousels | **Inoue-AI/Inoue-AI-Instagram-SDK** [`instagram/apis/publishing.py:29`](./messaging/instagram/vendored/Inoue-AI-Instagram-SDK/instagram/apis/publishing.py#L29) | The only one here that creates containers, polls them and publishes. |
| Tell expired token, rate limit and permission errors apart | **Inoue-AI/Inoue-AI-Instagram-SDK** [`instagram/exceptions.py:107`](./messaging/instagram/vendored/Inoue-AI-Instagram-SDK/instagram/exceptions.py#L107) | Maps Meta error codes to separate exception classes ready for retry rules. |

## [Meta Platform & Graph Webhooks](./messaging/meta/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Send server-side conversion events to Meta | **facebook/facebook-nodejs-business-sdk** [`src/objects/serverside/event-request.js:24`](https://github.com/meta/facebook-nodejs-business-sdk/blob/83321d06ba8c38f7f2a16df5dbaa38cca846c551/src/objects/serverside/event-request.js#L24) (upstream) | The only one here with event normalising, customer data hashing and the events endpoint built in. |
| Call the Graph API from a backend service | **huandu/facebook** [`session.go:551`](./messaging/meta/examples/facebook-go-sdk/session.go#L551) | No dependencies, removes tokens from network errors, reads all usage headers and supports cancellation. |
| Verify a Facebook signed_request | **huandu/facebook** [`app.go:59`](./messaging/meta/examples/facebook-go-sdk/app.go#L59) | Correct HMAC input, algorithm check and constant-time compare. The Node SDK files read here have no such check. |

## [SMS & Voice Telephony](./messaging/sms-telephony/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Verify Twilio webhooks | **twilio/twilio-python** [`twilio/request_validator.py:92`](./messaging/sms-telephony/vendored/twilio-python/twilio/request_validator.py#L92) | The code is local and covers ports, form data and JSON bodies |
| Send push to many mobile devices | **firebase/firebase-admin-node** [`src/messaging/messaging.ts:162`](./messaging/sms-telephony/vendored/firebase-admin-node/src/messaging/messaging.ts#L162) | 500 messages per call with a result for each, and clear codes for dead tokens |
| Send browser push notifications | **web-push-libs/web-push** [`src/web-push-lib.js:16`](https://github.com/web-push-libs/web-push/blob/5cecd530ab2a0fc1ac45210232392c8c6877b01f/src/web-push-lib.js#L16) (upstream) | Does encryption and VAPID; install it as a package |
| Digest and throttle notifications | **novuhq/novu** [`libs/application-generic/src/services/throttle/redis-throttle.service.ts:7`](./messaging/sms-telephony/vendored/novu/libs/application-generic/src/services/throttle/redis-throttle.service.ts#L7) | Atomic per-user throttle that is safe for retried jobs, next to a digest design |
| Run your own SMS gateway to carriers | **jookies/jasmin** [`jasmin/managers/listeners.py:29`](./messaging/sms-telephony/vendored/jasmin/jasmin/managers/listeners.py#L29) | Only SMPP gateway here, with carrier throttling, retries and receipts |

## [Telegram Bots & Mini Apps](./messaging/telegram/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Run a Telegram webhook on any JavaScript server | **grammyjs/grammY** [`src/convenience/webhook.ts:106`](./messaging/telegram/vendored/grammY/src/convenience/webhook.ts#L106) | Has the widest set of server adapters read here and a constant-time secret check. |
| Multi-step conversations in Node | **telegraf/telegraf** [`src/scenes/context.ts:33`](./messaging/telegram/vendored/telegraf/src/scenes/context.ts#L33) | Scenes, expiry and wizard steps are part of the core, and concurrent updates share one session. |
| Verify Telegram Mini App login | **aiogram/aiogram** [`aiogram/utils/web_app.py:111`](./messaging/telegram/vendored/aiogram/aiogram/utils/web_app.py#L111) | Short, constant-time and typed; easy to port. |
| Python bot with Redis state | **aiogram/aiogram** [`aiogram/fsm/storage/redis.py:27`](./messaging/telegram/vendored/aiogram/aiogram/fsm/storage/redis.py#L27) | State, data expiry and a per-user lock in one file, under MIT. |

## [WhatsApp Business & Cloud API](./messaging/whatsapp/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Receive WhatsApp webhooks in JavaScript or TypeScript | **Secreto31126/whatsapp-api-js** [`src/index.ts:84`](./messaging/whatsapp/vendored/whatsapp-api-js/src/index.ts#L84) | Signature checking is on by default and it runs on Node, Deno, Bun and edge servers. |
| Build a WhatsApp bot in Python | **david-lev/pywa** [`pywa/server.py:298`](./messaging/whatsapp/vendored/pywa/pywa/server.py#L298) | Checks signatures, skips duplicate updates and routes to typed handlers. |
| Encrypt and decrypt WhatsApp Flows | **david-lev/pywa** [`pywa/utils.py:447`](./messaging/whatsapp/vendored/pywa/pywa/utils.py#L447) | The only project read here with the full key exchange, reply encryption and media checks. |
| Generate types or test data for the Cloud API | **meta/openapi** [`business-messaging-api_v23.0.yaml`](./messaging/whatsapp/examples/meta-openapi/business-messaging-api_v23.0.yaml) | Meta's own description with named examples for messages and webhooks. |
| Send limited-time offers and carousels | **fbsamples/whatsapp-business-jaspers-market** [`services/message-payloads.js:45`](./messaging/whatsapp/examples/jaspers-market/services/message-payloads.js#L45) | Small builders with the exact template components. |
| Connect as WhatsApp Web without the Cloud API | **WhiskeySockets/Baileys** [`packages/baileys/src/Utils/use-sqlite-auth-state.ts:429`](./messaging/whatsapp/vendored/Baileys/packages/baileys/src/Utils/use-sqlite-auth-state.ts#L429) | No browser needed, and session storage is transactional. |
| Keep a browser login alive across servers | **pedroslopez/whatsapp-web.js** [`src/authStrategies/RemoteAuth.js:27`](./data-and-backend/integrations/vendored/whatsapp-web.js/src/authStrategies/RemoteAuth.js#L27) | Backs up only the needed profile folders to any store. |
