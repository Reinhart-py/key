# Best Parts: Headless Commerce & Storefronts

What to reuse from each project, found by reading its code. 32 projects: 2 reuse as is, 13 adapt, 14 reference only, 3 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Split a discount or fee across order lines to the cent | **Sylius/Sylius** [`src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributor.php:20`](https://github.com/Sylius/Sylius/blob/f7e0884f1bb149ea4e3a84097ec377acbb4bad22/src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributor.php#L20) (upstream) | Small, integer-only, permissive licence, and the parts always add up. | For decimal amounts or per-item coupon limits, study drupalcommerce/commerce or woocommerce/woocommerce (do not copy). |
| Hold stock during checkout without overselling | **saleor/saleor** [`saleor/warehouse/reservations.py:91`](../../saas-and-billing/saas/vendored/saleor/saleor/warehouse/reservations.py#L91) | Permissive licence, expiring holds, ordered row locks and several warehouses. | For one MySQL statement study woocommerce/woocommerce; for MongoDB study grandnode/grandnode2 (do not copy either). |
| Turn a Stripe payment into exactly one order | **bagisto/bagisto** [`packages/Webkul/Stripe/src/Http/Controllers/StripeController.php:179`](../../saas-and-billing/saas/vendored/bagisto/packages/Webkul/Stripe/src/Http/Controllers/StripeController.php#L179) | Handles the redirect and webhook race, the amount check and early refunds in one file. | In Python, or for the checkout side without Stripe, use create_order_from_checkout in saleor/saleor. |
| Deliver outgoing webhooks reliably | **shopware/shopware** [`src/Core/Framework/Webhook/Outbox/StreamLockService.php:40`](../../commerce/ecommerce/vendored/shopware/src/Core/Framework/Webhook/Outbox/StreamLockService.php#L40) | Durable MySQL outbox with leases, fair order and recovery from dead workers. | To stop calling a failing partner during live requests, use the circuit breaker in saleor/saleor. |
| Track authorised, charged and refunded amounts | **saleor/saleor** [`saleor/payment/transaction_item_calculations.py:352`](../../saas-and-billing/saas/vendored/saleor/saleor/payment/transaction_item_calculations.py#L352) | Rebuilds every total from provider events, so late or failed events are accounted for. | If you only need an order status from a list of payments, use OrderPaymentStateResolver in Sylius/Sylius. |
| Generate sequential order or invoice numbers | **shopware/shopware** [`src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/IncrementSqlStorage.php:30`](../../commerce/ecommerce/vendored/shopware/src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/IncrementSqlStorage.php#L30) | One atomic upsert, so no duplicates under load; gaps are possible. | For one lock-guarded sequence per store, study drupalcommerce/commerce (do not copy). |
| Compute booking marketplace fees and cancellation refunds | **Cocolabs-SAS/cocorico** [`src/Cocorico/CoreBundle/Model/Manager/BookingManager.php:814`](../../commerce/ecommerce/vendored/cocorico/src/Cocorico/CoreBundle/Model/Manager/BookingManager.php#L814) | The only one of these projects read with fees for both sides and cancellation policies. | For simple bookable products inside a shop, look at the BookingProduct package in bagisto/bagisto. |
| Import and validate a large product CSV | **bagisto/bagisto** [`packages/Webkul/DataTransfer/src/Helpers/Importers/Concerns/ValidatesInChunks.php:67`](../../saas-and-billing/saas/vendored/bagisto/packages/Webkul/DataTransfer/src/Helpers/Importers/Concerns/ValidatesInChunks.php#L67) | Resumable chunks, parallel jobs and duplicate checks across chunks. | No other importer was read in this half of the category. |
| Hold stock while a shopper pays | **spree/spree** [`spree/core/app/services/spree/stock_reservations/reserve.rb:3`](../../commerce/ecommerce/vendored/spree/spree/core/app/services/spree/stock_reservations/reserve.rb#L3) | The only one here with timed holds that expire, and it locks rows in a fixed order. | If checking stock at payment is enough, learn from vendure-ecommerce/vendure. To choose warehouses and split shipments, use solidusio/solidus. |
| Settle orders from payment webhooks without double processing | **spree/spree** [`spree/core/app/workflows/spree/payments/handle_webhook.rb:9`](../../commerce/ecommerce/vendored/spree/spree/core/app/workflows/spree/payments/handle_webhook.rb#L9) | Handles repeats, late payments and order completion around one order lock. | For hold-then-capture payments with seller payouts, study sharetribe/sharetribe. |
| Split an order into shipments across stock locations | **solidusio/solidus** [`core/app/models/spree/stock/simple_coordinator.rb:22`](../../commerce/ecommerce/vendored/solidus/core/app/models/spree/stock/simple_coordinator.rb#L22) | Every step can be replaced and it reports exactly what is short. | To split by vendor instead of warehouse, study getdokan/dokan. |
| Combine promotions and discounts | **solidusio/solidus** [`promotions/app/models/solidus_promotions/order_adjuster/discount_order.rb:5`](../../commerce/ecommerce/vendored/solidus/promotions/app/models/solidus_promotions/order_adjuster/discount_order.rb#L5) | Lanes make clear which discounts stack and which compete. | For customer-group prices and quantity tiers rather than discounts, use medusajs/medusa pricing. |
| Validate EU and UK VAT numbers | **yolk/valvat** [`lib/valvat/lookup/vies.rb:11`](../../commerce/ecommerce/vendored/valvat/lib/valvat/lookup/vies.rb#L11) | Complete in the local copy, with syntax, checksum and official lookups. | Outside Ruby, port lib/valvat/syntax.rb and the checksum folder, and call VIES yourself. |
| Instant cart updates in a React storefront | **vercel/commerce** [`components/cart/cart-context.tsx:207`](../../commerce/ecommerce/examples/nextjs-commerce/components/cart/cart-context.tsx#L207) | Small, complete locally and uses React's own useOptimistic. | If quick clicks race on a session-based API, study the queue in scottyzen/woonuxt. With a Medusa backend, use medusajs/nextjs-starter-medusa. |
| Re-rank search or category results from shopper clicks | **metarank/metarank** [`src/main/scala/ai/metarank/flow/TrainBuffer.scala:151`](../../commerce/ecommerce/vendored/metarank/src/main/scala/ai/metarank/flow/TrainBuffer.scala#L151) | The only project here that builds leak-free training data and trains a ranking model. | With little traffic, start with its RateFeature.scala idea: a smoothed click rate. |
| Shopify customer login and edge caching | **Shopify/hydrogen** [`packages/hydrogen/src/customer-account/session.ts:477`](../../commerce/ecommerce/vendored/hydrogen/packages/hydrogen/src/customer-account/session.ts#L477) | Covers the login edge cases that a quick OAuth flow misses. | For a simple Next.js Shopify shop without accounts, use vercel/commerce. |

## Every project

### Sylius/Sylius

**Reuse as is** · `MIT` · [local copy](../../commerce/ecommerce/vendored/Sylius/) · [upstream](https://github.com/Sylius/Sylius)

Symfony shop whose core rules sit in small classes. Distributors split integer amounts over lines; resolvers and operators derive payment state and move stock between on hold and sold.

- **Proportional split in integer cents**: [`src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributor.php:20`](https://github.com/Sylius/Sylius/blob/f7e0884f1bb149ea4e3a84097ec377acbb4bad22/src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributor.php#L20) (upstream) `distribute`. Parts always add up to the total: leftover cents are handed out one by one. Works for negative amounts and all-zero weights.
- **Split that respects minimum prices**: [`src/Sylius/Component/Core/Distributor/MinimumPriceDistributor.php:27`](https://github.com/Sylius/Sylius/blob/f7e0884f1bb149ea4e3a84097ec377acbb4bad22/src/Sylius/Component/Core/Distributor/MinimumPriceDistributor.php#L27) (upstream) `distribute`. Caps each line at its minimum price and spreads the rest over lines that still have room.
- **Payment status from all payments**: [`src/Sylius/Component/Core/StateResolver/OrderPaymentStateResolver.php:45`](https://github.com/Sylius/Sylius/blob/f7e0884f1bb149ea4e3a84097ec377acbb4bad22/src/Sylius/Component/Core/StateResolver/OrderPaymentStateResolver.php#L45) (upstream) `getTargetTransition`. Tells paid, partly paid, authorised and refunded apart by summing payments, instead of trusting the last one.
- **Stock hold, sell and release**: [`src/Sylius/Component/Core/Inventory/Operator/OrderInventoryOperator.php:39`](https://github.com/Sylius/Sylius/blob/f7e0884f1bb149ea4e3a84097ec377acbb4bad22/src/Sylius/Component/Core/Inventory/Operator/OrderInventoryOperator.php#L39) (upstream) `hold`. Separate on-hold and on-hand counters; cancelling gives stock back if paid, or only releases the hold if not.
- Use it to: split a discount across order lines to the cent; keep discounts above a minimum price; derive order payment status from payments; hold and release stock for orders
- Copy with it: `src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributorInterface.php`; `src/Sylius/Component/Core/Distributor/MinimumPriceDistributorInterface.php`
- Needs: PHP; webmozart/assert
- Change: The proportional distributor needs only a namespace change. The minimum-price one, the resolver and the operator use Sylius order models, so map them to yours.
- Watch out: Leftover cents go to the first lines, even one with zero weight. hold does no locking or stock check itself, so the caller must prevent overselling.

### yolk/valvat

**Reuse as is** · `MIT` · [local copy](../../commerce/ecommerce/vendored/valvat/) · [upstream](https://github.com/yolk/valvat)

Ruby library that checks VAT numbers in three layers: country patterns, per-country checksums, and live lookups in VIES (EU) or the HMRC API (UK).

- **VIES lookup client**: [`lib/valvat/lookup/vies.rb:11`](../../commerce/ecommerce/vendored/valvat/lib/valvat/lookup/vies.rb#L11) `VIES`. Builds the SOAP call without a SOAP library, sends your own VAT number when given so the reply has a request identifier as proof of the check, and maps each fault to a typed error; an INVALID_INPUT fault counts as "not valid".
- **VAT patterns by country**: [`lib/valvat/syntax.rb:5`](../../commerce/ecommerce/vendored/valvat/lib/valvat/syntax.rb#L5) `VAT_PATTERNS`. Regexes for the EU states, GB and Northern Ireland (XI) in one small table that is easy to port to another language.
- **Per-country checksum dispatcher**: [`lib/valvat/checksum.rb:4`](../../commerce/ecommerce/vendored/valvat/lib/valvat/checksum.rb#L4) `Checksum`. Finds a checksum class for the country and falls back to pattern-only when there is none; the country files hold the awkward rules, such as Dutch old and new numbers and UK forbidden ranges.
- **ActiveModel validator**: [`lib/active_model/validations/valvat_validator.rb:9`](../../commerce/ecommerce/vendored/valvat/lib/active_model/validations/valvat_validator.rb#L9) `ValvatValidator`. Can require that the VAT country matches the record's country, and lets you choose whether an unreachable tax service fails the form.
- Use it to: validate an EU VAT number; look up a VAT number in VIES; check a UK VAT number with HMRC; VAT checksum in Ruby; Rails model validator for VAT ids
- Copy with it: `lib/valvat`; `lib/valvat.rb`
- Needs: Ruby; rexml; activemodel (validator only)
- Change: Use the gem as is, or port syntax.rb and the checksum folder. Cache successful lookups and the HMRC access token yourself.
- Watch out: Redirects are never followed: lookup/base.rb compares the response object with the Net::HTTPRedirection class using ==. The HMRC token is fetched again for each lookup. A UK lookup without credentials returns false, not nil, so it looks like an invalid number. CZ, LV and SK have no checksum file and pass on syntax alone.
- README says otherwise: README lists 17 countries with checksums; the code also has CY, EE, GB, HR, HU, LT, MT and RO.

### aimeos/aimeos

**Adapt** · `MIT` · [local copy](../../commerce/ecommerce/vendored/aimeos/) · [upstream](https://github.com/aimeos/aimeos)

A Laravel application shell around the Aimeos shop packages. Its own code covers sign-up, tenant host checks, rate limits and routes. Catalogue, cart and checkout come from the Composer package aimeos/aimeos-laravel.

- **Tenant-aware trusted host check**: [`app/Http/Middleware/TrustHosts.php:77`](../../commerce/ecommerce/vendored/aimeos/app/Http/Middleware/TrustHosts.php#L77) `shop`. Accepts fixed host patterns first, then looks up an active site for the domain and caches hits for 300 seconds. Resets patterns between requests, which matters on long-running workers.
- **Login rate limiter that understands IPv6**: [`app/Providers/RouteServiceProvider.php:68`](../../commerce/ecommerce/vendored/aimeos/app/Providers/RouteServiceProvider.php#L68) `configureRateLimiting`. Limits only state-changing requests, by user or IP, and groups IPv6 by /64 and /48 so one network cannot rotate addresses.
- **Vendor sign-up that creates a site**: [`app/Http/Controllers/Auth/RegisteredUserController.php:105`](../../commerce/ecommerce/vendored/aimeos/app/Http/Controllers/Auth/RegisteredUserController.php#L105) `user`. Creates the site, runs its setup, adds the user and admin group, and deletes the site if a step fails.
- Use it to: validate Host header for multi-tenant sites; rate limit login by IPv6 network; self-service vendor or shop signup in Laravel
- Needs: Laravel 13; aimeos/aimeos-laravel for the shop itself
- Change: Replace the site lookup with your own tenant table and drop the Aimeos calls from the sign-up controller. For a full shop, install the Composer package.
- Watch out: app/Composer.php, run as a Composer script hook, uses the developer's GitHub token to star a list of repositories without asking: remove it. Unknown hosts are not cached, so each one costs a database query. Sign-up rollback removes the site but not an already created user.
- README says otherwise: The README lists shop features (catalogue, multi-vendor, multi-warehouse), but that code is not in this repository; it is in aimeos/aimeos-laravel and related packages.

### bagisto/bagisto

**Adapt** · `MIT` · [local copy](../../saas-and-billing/saas/vendored/bagisto/) · [upstream](https://github.com/bagisto/bagisto)

Laravel shop built as packages. The Stripe controller creates the order under a cache lock and checks the paid amount; the importer validates CSV rows in resumable chunks; rule and tax helpers price the cart.

- **Stripe checkout to exactly one order**: [`packages/Webkul/Stripe/src/Http/Controllers/StripeController.php:179`](../../saas-and-billing/saas/vendored/bagisto/packages/Webkul/Stripe/src/Http/Controllers/StripeController.php#L179) `placeOrder`. Locks per cart so the redirect and webhook cannot both create an order, returns an existing order, and compares recomputed totals with the session. The same file handles refunds that arrive before the order and cumulative refund amounts.
- **Chunked CSV validation**: [`packages/Webkul/DataTransfer/src/Helpers/Importers/Concerns/ValidatesInChunks.php:67`](../../saas-and-billing/saas/vendored/bagisto/packages/Webkul/DataTransfer/src/Helpers/Importers/Concerns/ValidatesInChunks.php#L67) `validateChunkRows`. Runs step by step from the browser or as parallel jobs, stores a result per chunk, and still finds duplicate unique values across chunks when merging.
- **Cart discount rules**: [`packages/Webkul/CartRule/src/Helpers/CartRule.php:155`](../../saas-and-billing/saas/vendored/bagisto/packages/Webkul/CartRule/src/Helpers/CartRule.php#L155) `process`. Covers percent, fixed, whole-cart and buy-X-get-Y discounts, stop-further-rules, and removes a coupon that did not apply.
- **Cart tax calculation**: [`packages/Webkul/Checkout/src/Helpers/CartTax.php:38`](../../saas-and-billing/saas/vendored/bagisto/packages/Webkul/Checkout/src/Helpers/CartTax.php#L38) `calculateItemsTax`. Handles tax-inclusive and exclusive prices, tax before or after discount, and resets tax when an item stops being taxable.
- Use it to: create one order from Stripe redirect and webhook; sync Stripe refunds to orders; validate a large CSV import in chunks; cart discount rules; inclusive and exclusive tax in a cart
- Copy with it: `packages/Webkul/Stripe/src/Payment/Stripe.php`; `packages/Webkul/DataTransfer/src/Jobs/Import/ValidateChunk.php`; `packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php`; `packages/Webkul/DataTransfer/src/Helpers/Import.php`; `packages/Webkul/DataTransfer/src/Helpers/Error.php`
- Needs: Laravel; stripe/stripe-php; a cache store with locks; a queue for parallel validation
- Change: Swap the Webkul repositories and Cart facade for your own models. Keep the lock, the existing-order check and the amount check together.
- Watch out: If the cart changed after payment, no order is placed though money was taken: no automatic refund was seen, and the webhook answers 200 so Stripe will not retry. Money uses floats, and whole-cart discounts are not corrected for leftover cents. Booking stock is checked with no lock seen.
- README says otherwise: The README headline says multi-vendor marketplace. No marketplace or seller package was found in the source tree; the README links to a separate product for it.

### bagisto/nextjs-commerce

**Adapt** · `MIT` · [local copy](../../commerce/ecommerce/vendored/nextjs-commerce/) · [upstream](https://github.com/bagisto/nextjs-commerce)

Next.js storefront for Bagisto's GraphQL API. The best local pieces are small helpers: variant availability, a cached id set for wishlist state, and a keyboard-friendly lightbox.

- **Variant availability from Bagisto's attribute index**: [`src/utils/hooks/useVariantInfo.ts:20`](../../commerce/ecommerce/vendored/nextjs-commerce/src/utils/hooks/useVariantInfo.ts#L20) `getVariantInfo`. For each attribute it ignores that attribute's own choice and intersects the rest, so shoppers can switch colour without first clearing size; reads the choice from URL parameters and returns the matching variant id.
- **Cached set of wishlist or compare ids**: [`src/utils/id-set-cache.ts:27`](../../commerce/ecommerce/vendored/nextjs-commerce/src/utils/id-set-cache.ts#L27) `createIdSetCache`. Shares one load between all product cards, keeps the ids in localStorage with an expiry, and tracks whether they belong to a signed-in customer.
- **Image lightbox**: [`src/components/common/Lightbox.tsx:21`](../../commerce/ecommerce/vendored/nextjs-commerce/src/components/common/Lightbox.tsx#L21) `Lightbox`. Traps Tab, returns focus to the opener, locks page scroll, supports arrow keys and Escape, flips arrows for right-to-left and respects reduced motion.
- Use it to: work out which product options are still available; wishlist and compare buttons without a request per card; accessible image lightbox in React; cart for booking and bundle products
- Copy with it: `src/utils/helper.ts`
- Needs: React; framer-motion and @heroicons/react (lightbox); Next.js; Apollo Client and Redux (cart hooks)
- Change: getVariantInfo needs only safeParse from src/utils/helper.ts. For the lightbox, swap next/image if you are not on Next.js. The cart hooks are tied to Apollo, Redux and Bagisto mutations; rewrite them.
- Watch out: getVariantInfo calls a matching combination "Instock" but never looks at stock. createIdSetCache hides errors, and clearing it during a load can bring old ids back. src/utils/jwt-cookie.ts makes unsigned tokens (alg none) and the guest cart token sits in a script-readable cookie. Stock warnings are detected by matching English words. src/app/layout.tsx renders an obfuscated String.fromCharCode version marker; remove it. The local copy lacks the cart, catalog, checkout, graphql, store and types folders.
- README says otherwise: README calls authentication secure through NextAuth. NextAuth handles customer login, but the guest cart token is an unsigned, script-readable cookie.

### Cocolabs-SAS/cocorico

**Adapt** · `MIT` · [local copy](../../commerce/ecommerce/vendored/cocorico/) · [upstream](https://github.com/Cocolabs-SAS/cocorico)

Older Symfony marketplace for time-based services. Managers compute fees for both sides, take a booking from request to paid, apply refund policies, and merge availability by the minute in MongoDB.

- **Booking price and two-sided fees**: [`src/Cocorico/CoreBundle/Model/Manager/BookingManager.php:814`](../../commerce/ecommerce/vendored/cocorico/src/Cocorico/CoreBundle/Model/Manager/BookingManager.php#L814) `setBookingAmountsAndFees`. Works in integer cents, handles VAT, per-user fee overrides for each side and a minimum price. The pay method in the same file blocks the calendar and refuses overlapping requests.
- **Refund by cancellation policy**: [`src/Cocorico/CoreBundle/Model/Manager/BookingPayinRefundManager.php:108`](../../commerce/ecommerce/vendored/cocorico/src/Cocorico/CoreBundle/Model/Manager/BookingPayinRefundManager.php#L108) `getFeeAndAmountToRefundToAsker`. Works out refund and kept fee for flexible or strict policies by time before start, including deposit and voucher amounts.
- **Merge availability ranges**: [`src/Cocorico/CoreBundle/Model/Manager/ListingAvailabilityTimeManager.php:49`](../../commerce/ecommerce/vendored/cocorico/src/Cocorico/CoreBundle/Model/Manager/ListingAvailabilityTimeManager.php#L49) `mergeAvailabilityTimes`. Merges status and price per minute, never overwrites booked minutes unless cancelling, then compresses back to ranges.
- Use it to: booking marketplace fees for both sides; cancellation refund policy; accept a booking and refuse overlapping ones; availability calendar by minute
- Copy with it: `src/Cocorico/TimeBundle/Model`; `src/Cocorico/CoreBundle/Entity/Booking.php`; `src/Cocorico/CoreBundle/Model/BaseBooking.php`; `src/Cocorico/CoreBundle/Document`; `src/Cocorico/CoreBundle/Repository/BookingRepository.php`
- Needs: Symfony (old version); Doctrine ORM; MongoDB ODM (old driver)
- Change: Port the calculations into plain services; the framework and MongoDB driver are too old to adopt as is. Supply your own payment step on the BOOKING_PAY event.
- Watch out: pay catches every error after the payment event and returns false, so a charge could succeed with the booking left unpaid. No lock was seen against two accepts at once. Voucher, deposit and SMS parts belong to bundles that are not included.
- README says otherwise: Our catalogue says Stripe payments, but no Stripe code was found in the source tree; payment is left to listeners on an event.

### medusajs/medusa

**Adapt** · `MIT (Core) / EE License` · link only · [upstream](https://github.com/medusajs/medusa)

TypeScript commerce platform made of separate modules. Checkout and other multi-step work runs on its own saga engine; pricing is one SQL query over prices, price lists and rules.

- **Saga engine: steps, retries, timeouts and undo**: [`packages/core/orchestration/src/transaction/transaction-orchestrator.ts:74`](https://github.com/medusajs/medusa/blob/0c7124c3ac0137b92f3383b8711c944126214bcc/packages/core/orchestration/src/transaction/transaction-orchestrator.ts#L74) (upstream) `TransactionOrchestrator`. Saves a checkpoint after each step, runs undo steps when one fails for good, supports parallel, background and skippable steps, and can resume or cancel a run found by its idempotency key.
- **Rule-based price lookup in one query**: [`packages/modules/pricing/src/repositories/pricing.ts:66`](https://github.com/medusajs/medusa/blob/0c7124c3ac0137b92f3383b8711c944126214bcc/packages/modules/pricing/src/repositories/pricing.ts#L66) (upstream) `calculatePrices`. Filters active price lists once before joining, requires every rule of a price to match, supports greater/less-than rules and quantity tiers, then sorts by price list, number of rules and lowest amount.
- Use it to: saga with rollback across services; durable workflow steps with retries; price lists and rule-based pricing in SQL; quantity tier pricing
- Needs: Node.js; PostgreSQL, knex, MikroORM (pricing); @medusajs/utils and @medusajs/types
- Change: Depend on the published orchestration package rather than copying it, and give it a persistent store. For pricing, rebuild the query on your own tables; it relies on stored rules_count columns staying correct.
- Watch out: The base in-memory store loses running workflows on restart and cannot schedule retries by itself. With more than 10 context values, pricing drops ones that match no known attribute, using a cached list. Code in the enterprise folders is not covered by MIT: check ENTERPRISE-LICENSE.md.

### medusajs/nextjs-starter-medusa

**Adapt** · `MIT` · [local copy](../../commerce/ecommerce/vendored/nextjs-starter-medusa/) · [upstream](https://github.com/medusajs/nextjs-starter-medusa)

Next.js App Router storefront for Medusa. Server actions do the cart and checkout work, and middleware sends each visitor to a country-specific URL.

- **Cart and checkout server actions**: [`src/lib/data/cart.ts:394`](../../commerce/ecommerce/vendored/nextjs-starter-medusa/src/lib/data/cart.ts#L394) `placeOrder`. The file covers creating a cart for the region, adding lines, addresses, shipping, payment session and order placement, and refreshes cart and shipping caches after each change.
- **Per-visitor cache tags**: [`src/lib/data/cookies.ts:21`](../../commerce/ecommerce/vendored/nextjs-starter-medusa/src/lib/data/cookies.ts#L21) `getCacheTag`. Adds a visitor id to every cache tag, so refreshing one shopper's cart does not clear everyone's; the cart id and login token are httpOnly cookies.
- **Country routing middleware**: [`src/middleware.ts:70`](../../commerce/ecommerce/vendored/nextjs-starter-medusa/src/middleware.ts#L70) `getCountryCode`. Picks the country from URL, then the Vercel location header, then the default region, and keeps the region list for an hour.
- Use it to: Medusa storefront in Next.js; country code in the shop URL; cart server actions in Next.js; cache cart data per visitor
- Copy with it: `src/lib/config.ts`; `src/lib/util`
- Needs: Next.js 15; @medusajs/js-sdk; a Medusa backend
- Change: Compare the first path segment with the country exactly. Await getCartId and removeCartId. Replace the Vercel header if you host elsewhere.
- Watch out: Middleware uses includes(), so /about-us or /customer counts as having country "us". setAddresses tests an un-awaited promise, so its missing-cart check never fires. Gift card and discount removal functions are empty stubs. The visitor cache id lasts 24 hours; without it nothing is refreshed. The local copy lacks the checkout and product-action components.
- README says otherwise: README says the repository is deprecated and points to medusajs/dtc-starter; prefer that for new work.

### metarank/metarank

**Adapt** · `Apache-2.0` · [local copy](../../commerce/ecommerce/vendored/metarank/) · [upstream](https://github.com/metarank/metarank)

Scala service that turns ranking and click events into features, trains a LightGBM or XGBoost ranking model and re-orders result lists with it.

- **Joins each shown list with its later clicks to make training rows**: [`src/main/scala/ai/metarank/flow/TrainBuffer.scala:151`](../../commerce/ecommerce/vendored/metarank/src/main/scala/ai/metarank/flow/TrainBuffer.scala#L151) `TrainBuffer`. Saves feature values as they were when the list was shown, so later clicks do not leak into training, and closes a session by event time rather than wall clock, which makes replaying old logs behave the same.
- **Click-through and conversion rate feature**: [`src/main/scala/ai/metarank/feature/RateFeature.scala:337`](../../commerce/ecommerce/vendored/metarank/src/main/scala/ai/metarank/feature/RateFeature.scala#L337) `RateFeature`. Keeps counts per time period and can pull rare items towards the global rate, so one click on one view does not look like 100%.
- **LambdaMART training and scoring**: [`src/main/scala/ai/metarank/ml/rank/LambdaMARTRanker.scala:99`](../../commerce/ecommerce/vendored/metarank/src/main/scala/ai/metarank/ml/rank/LambdaMARTRanker.scala#L99) `LambdaMARTPredictor`. Splits train and test data, refuses datasets that are too small, reports NDCG, MAP and MRR next to a baseline and a random order, and checks on load that the model matches the configured features.
- **Fills in impressions for logs that only have clicks**: [`src/main/scala/ai/metarank/flow/ImpressionInject.scala:7`](../../commerce/ecommerce/vendored/metarank/src/main/scala/ai/metarank/flow/ImpressionInject.scala#L7) `ImpressionInject`. Assumes the visitor saw everything down to the last clicked position, a sound default when the frontend does not report views.
- Use it to: re-rank search results from clicks; build click-through training data; train a LambdaMART ranking model; windowed CTR feature; trending products
- Copy with it: `src/main/scala/ai/metarank/flow`; `src/main/scala/ai/metarank/feature`; `src/main/scala/ai/metarank/ml`; `src/main/scala/ai/metarank/config`; `src/main/scala/ai/metarank/util`
- Needs: Scala 3; cats-effect; fs2; circe; scaffeine; ltrlib (LightGBM / XGBoost); Redis or file store
- Change: Run it as a separate service, or copy the join and rate logic into your own language; the Scala classes depend on Metarank's model and store types.
- Watch out: The local copy lacks the data model, stores, ranker training, recommenders, matchers and API. TrainBuffer lives in memory, so open sessions are lost on a crash. RateFeature without normalising can divide zero by zero. The trending recommender loads all interactions into memory, and the BM25 matcher divides by zero when no document matched.

### saleor/saleor

**Adapt** · `BSD-3-Clause` · [local copy](../../saas-and-billing/saas/vendored/saleor/) · [upstream](https://github.com/saleor/saleor)

Django GraphQL shop. Payment totals are rebuilt from an event log, checkout stock holds use ordered row locks, order creation is idempotent, and failing partner webhooks are cut off by a Redis circuit breaker.

- **Payment totals from events**: [`saleor/payment/transaction_item_calculations.py:352`](../../saas-and-billing/saas/vendored/saleor/saleor/payment/transaction_item_calculations.py#L352) `recalculate_transaction_amounts`. Groups events by provider reference and rebuilds authorised, charged, refunded, cancelled and pending sums; a newer failure overrides an earlier success.
- **Timed stock holds**: [`saleor/warehouse/reservations.py:91`](../../saas-and-billing/saas/vendored/saleor/saleor/warehouse/reservations.py#L91) `reserve_stocks`. Locks stock rows in a fixed order, spreads a hold over several warehouses, and ignores the shopper's own earlier holds.
- **Webhook circuit breaker**: [`saleor/webhook/circuit_breaker/breaker_board.py:68`](../../saas-and-billing/saas/vendored/saleor/saleor/webhook/circuit_breaker/breaker_board.py#L68) `BreakerBoard`. Per-app open, half-open and closed states over a sliding window, with separate recovery limits and a dry-run mode. If Redis fails, calls still go out.
- **Checkout to order, once**: [`saleor/checkout/complete_checkout.py:1591`](../../saas-and-billing/saas/vendored/saleor/saleor/checkout/complete_checkout.py#L1591) `create_order_from_checkout`. Locks the checkout row, returns the existing order if the checkout is already gone, and counts voucher use under a lock.
- Use it to: circuit breaker for partner webhooks; track authorised, charged and refunded amounts; reserve stock during checkout; turn a checkout into one order
- Copy with it: `saleor/webhook/circuit_breaker/storage.py`; `saleor/warehouse/lock_objects.py`; `saleor/warehouse/models.py`; `saleor/checkout/lock_objects.py`
- Needs: Django; PostgreSQL; Redis; Celery
- Change: The circuit breaker lifts out most easily: replace the App model and settings. Stock and payment code need your own models with the same fields.
- Watch out: In allocate_stocks a generator of stock ids appears to be used by two queries, so the second may see none when reservation checks are on (read only, not tested). An on_commit lambda in a loop there keeps only the last allocation. Webhook retries skip all 4xx, including 429, and have no jitter.

### Shopify/hydrogen

**Adapt** · `MIT` · [local copy](../../commerce/ecommerce/vendored/hydrogen/) · [upstream](https://github.com/Shopify/hydrogen)

Shopify's storefront toolkit, now a framework-neutral SDK. It holds a cache wrapper for edge runtimes, customer account login, and product option logic.

- **Stale-while-revalidate cache for edge runtimes**: [`packages/hydrogen/src/core/cache/run-with-cache.ts:142`](../../commerce/ecommerce/vendored/hydrogen/packages/hydrogen/src/core/cache/run-with-cache.ts#L142) `createRunWithCache`. Serves stale data while refreshing in the background, also serves it when the refresh fails, limits refreshes with a short lock, and lets the caller refuse to cache a bad result. Works on Web Cache or a key-value store.
- **Customer Account login and session**: [`packages/hydrogen/src/customer-account/session.ts:477`](../../commerce/ecommerce/vendored/hydrogen/packages/hydrogen/src/customer-account/session.ts#L477) `createCustomerSession`. OAuth with PKCE, state and nonce; expires unfinished logins, shares one token refresh between parallel requests, separates temporary failures from a dead session, and only redirects to the same origin.
- **Product options for very large variant lists**: [`packages/hydrogen/src/core/product/options.ts:96`](../../commerce/ecommerce/vendored/hydrogen/packages/hydrogen/src/core/product/options.ts#L96) `buildProductOptions`. Decodes Shopify's compact existence and availability strings, so it knows which combinations can be bought without loading every variant; handles combined listings.
- **Encrypted cookie session**: [`examples/shared/customer-session.ts:18`](../../commerce/ecommerce/vendored/hydrogen/examples/shared/customer-session.ts#L18) `EncryptedCookieCustomerSession`. AES-GCM encrypted __Host- cookie that refuses to go over the 4096-byte limit and treats a cookie it cannot decrypt as an empty session.
- Use it to: cache API calls with stale-while-revalidate on Workers; Shopify customer login with OAuth; option picker for products with 2,000 variants; encrypted cookie session
- Needs: Shopify Storefront and Customer Account APIs; Web Crypto; Web Cache or KV store
- Change: Use the package for Shopify work. To lift the cache alone, take the whole core/cache folder. With the cookie session, add an expiry inside the payload.
- Watch out: The local copy has only examples, build plugins and config. The cache lock and token refresh sharing work inside one process or isolate only. I saw ID token claims checked but no signature check. The example cookie derives its key with plain SHA-256, has no expiry inside, and its own comment prefers server-side storage. core/cart/cart.ts was only outlined, not read.

### shopware/shopware

**Adapt** · `MIT` · [local copy](../../commerce/ecommerce/vendored/shopware/) · [upstream](https://github.com/shopware/shopware)

Symfony shop core. Webhooks sit in a MySQL outbox that workers claim by partition; order numbers come from an atomic SQL counter; limited promotions are locked while an order is placed.

- **Webhook outbox worker lease**: [`src/Core/Framework/Webhook/Outbox/StreamLockService.php:40`](../../commerce/ecommerce/vendored/shopware/src/Core/Framework/Webhook/Outbox/StreamLockService.php#L40) `claimNext`. Workers take one partition each with SKIP LOCKED, serve the least recently claimed first, renew by heartbeat and reclaim work from dead workers.
- **Outbox state changes**: [`src/Core/Framework/Webhook/Outbox/WebhookOutboxStore.php:171`](../../commerce/ecommerce/vendored/shopware/src/Core/Framework/Webhook/Outbox/WebhookOutboxStore.php#L171) `markRunning`. Compare-and-set plus an attempt number stops a worker that lost its lease from overwriting a newer attempt.
- **Atomic number range**: [`src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/IncrementSqlStorage.php:30`](../../commerce/ecommerce/vendored/shopware/src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/IncrementSqlStorage.php#L30) `reserve`. Gets the next number in one upsert, so two orders cannot share it, and respects a raised start value.
- **Promotion redemption lock**: [`src/Core/Checkout/Promotion/Cart/PromotionRedemptionLocker.php:34`](../../commerce/ecommerce/vendored/shopware/src/Core/Checkout/Promotion/Cart/PromotionRedemptionLocker.php#L34) `acquireLocks`. Locks limited promotions or codes during order placement and drops cached promotions so limits are checked again.
- Use it to: reliable webhook outbox in MySQL; sequential order and invoice numbers; limit promotion use under concurrent checkout; cart tax and rounding
- Copy with it: `src/Core/Framework/Webhook/Outbox`; `src/Core/Framework/Webhook/Transport`; `src/Core/Framework/Webhook/Service/WebhookDeliveryService.php`; `src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/AbstractIncrementStorage.php`
- Needs: PHP; Symfony Lock and Messenger; Doctrine DBAL; MySQL or MariaDB with SKIP LOCKED
- Change: Create the outbox and lease tables from Shopware's migrations, and replace app and webhook entities, health service and feature flags with your own.
- Watch out: Numbers can have gaps when an order fails after reserving. Retry delays are fixed (5s, 30s, 5m, 30m, 4h) with no jitter. Promotion locks last 5 seconds and are taken in cart order. Stock is decremented with no floor, so it can go negative. Cart amounts are floats.

### solidusio/solidus

**Adapt** · `BSD-3-Clause` · [local copy](../../commerce/ecommerce/vendored/solidus/) · [upstream](https://github.com/solidusio/solidus)

Rails commerce engine. The reusable core is plain Ruby service classes for stock allocation, promotions, order totals, locking and reimbursement, most of them replaceable through configuration.

- **Order to shipments: allocate stock by location, package, split, price delivery**: [`core/app/models/spree/stock/simple_coordinator.rb:22`](../../commerce/ecommerce/vendored/solidus/core/app/models/spree/stock/simple_coordinator.rb#L22) `SimpleCoordinator`. Runs location filter, sorter, allocator and a chain of splitters, each a swappable class, and raises InsufficientStock listing what could not be allocated. The default allocator uses on-hand stock everywhere before it backorders anything.
- **Promotion engine step that picks the best discount in each lane**: [`promotions/app/models/solidus_promotions/order_adjuster/discount_order.rb:5`](../../commerce/ecommerce/vendored/solidus/promotions/app/models/solidus_promotions/order_adjuster/discount_order.rb#L5) `DiscountOrder`. Works through promotion lanes in order, so later lanes see earlier discounts; handles line items, shipments and shipping rates, and marks discounts that no longer apply for removal.
- **Order lock that fails fast**: [`core/app/models/spree/order_mutex.rb:4`](../../commerce/ecommerce/vendored/solidus/core/app/models/spree/order_mutex.rb#L4) `OrderMutex`. Uses a database unique constraint rather than a waiting row lock: a second request gets LockFailed at once, and locks older than a set age are cleared so a crash cannot block an order for ever.
- **Order recalculation with a dry-run mode**: [`core/app/models/spree/in_memory_order_updater.rb:6`](../../commerce/ecommerce/vendored/solidus/core/app/models/spree/in_memory_order_updater.rb#L6) `InMemoryOrderUpdater`. Recomputes prices, shipments, promotions, tax, totals, payment state and shipment state in one order, and can do so without saving.
- Use it to: split an order into shipments across warehouses; apply stacked promotions with best discount per lane; stop two requests changing the same order; recalculate order totals and payment state; refund across several payments
- Needs: Rails / ActiveRecord; state_machines; money / monetize; activemerchant
- Change: Take one service at a time and replace Spree::Config lookups and Spree models with yours. SimpleCoordinator also needs the stock allocator, availability, package, estimator and splitter files. OrderMutex needs only a table with a unique order_id.
- Watch out: The local copy has only sample data, generators, storefront templates and admin assets. OrderMerger destroys the other order even when currencies differ and its items were not merged. Payment capture! writes the captured amount before it checks the gateway response. OrderAdjuster accepts a persist option and ignores it.

### spree/spree

**Adapt** · `BSD-3-Clause` · [local copy](../../commerce/ecommerce/vendored/spree/) · [upstream](https://github.com/spree/spree)

Rails headless commerce engine. Its newer service classes cover the parts that go wrong in checkout: timed stock holds, idempotent API calls, payment webhook settlement, signed webhook delivery and exact-cent splits.

- **Timed stock reservation at checkout**: [`spree/core/app/services/spree/stock_reservations/reserve.rb:3`](../../commerce/ecommerce/vendored/spree/spree/core/app/services/spree/stock_reservations/reserve.rb#L3) `Reserve`. Locks stock rows in id order to avoid deadlocks, re-reads availability minus other shoppers' holds, skips backorderable items, and releases old holds when an order moves to other stock.
- **Idempotency-Key handling for API controllers**: [`spree/api/app/controllers/concerns/spree/api/v3/idempotent.rb:4`](../../commerce/ecommerce/vendored/spree/spree/api/app/controllers/concerns/spree/api/v3/idempotent.rb#L4) `Idempotent`. Stores the reply for 24 hours per caller and store, answers 409 with Retry-After while the first call runs and 422 when the same key carries a different body, and never stores 5xx, 425 or 429 replies.
- **Payment webhook settlement**: [`spree/core/app/workflows/spree/payments/handle_webhook.rb:9`](../../commerce/ecommerce/vendored/spree/spree/core/app/workflows/spree/payments/handle_webhook.rb#L9) `HandleWebhook`. Talks to the provider before taking the order lock, settles once under the lock, completes the order after commit, and cancels or refuses payments that arrive too late.
- **Signed outgoing webhook delivery**: [`spree/api/app/services/spree/webhooks/deliver_webhook.rb:8`](../../commerce/ecommerce/vendored/spree/spree/api/app/services/spree/webhooks/deliver_webhook.rb#L8) `DeliverWebhook`. Signs timestamp plus body with HMAC-SHA256, blocks private addresses through ssrf_filter, uses 30-second timeouts and records each outcome.
- Use it to: hold stock during checkout; Idempotency-Key support for a REST API; settle orders from payment webhooks exactly once; send signed outgoing webhooks; split one payment across marketplace sellers
- Needs: Rails / ActiveRecord; ActiveJob; shared cache such as Redis; ssrf_filter
- Change: Replace Spree models, Spree::Workflow and the current store/user helpers. Reserve needs the StockReservation model, its migration and the expiry job. For cents-exact splitting alone, take spree/core/app/models/spree/adjusters/largest_remainder.rb, which stands almost alone.
- Watch out: The local copy has only package examples and template files, not the engine. Idempotent lets requests through when the cache cannot take locks, so it needs a shared cache in production. SSRF protection is off in development and for allow-listed hosts. largest_remainder needs weights that add up to more than zero.

### vercel/commerce

**Adapt** · `MIT` · [local copy](../../commerce/ecommerce/examples/nextjs-commerce/) · [upstream](https://github.com/vercel/commerce)

Next.js and React 19 storefront for Shopify. The cart updates on screen at once with useOptimistic while server actions talk to Shopify.

- **Optimistic cart**: [`components/cart/cart-context.tsx:207`](../../commerce/ecommerce/examples/nextjs-commerce/components/cart/cart-context.tsx#L207) `useCart`. Passes the cart as a promise from the server so the page is not blocked, then applies add, plus, minus and delete locally and recomputes quantity and totals until the server answers.
- **URL-driven variant picker**: [`components/product/variant-selector.tsx:13`](../../commerce/ecommerce/examples/nextjs-commerce/components/product/variant-selector.tsx#L13) `VariantSelector`. Keeps the choice in the URL so it can be shared, and disables combinations that do not exist or are sold out.
- **Shopify client and cached queries**: [`lib/shopify/index.ts:71`](../../commerce/ecommerce/examples/nextjs-commerce/lib/shopify/index.ts#L71) `shopifyFetch`. Typed GraphQL fetch with error wrapping, cached product and collection queries with tags, and a private cache for the cart.
- Use it to: instant cart updates in Next.js; variant picker driven by the URL; Shopify Storefront API client; refresh Next.js cache from Shopify webhooks
- Copy with it: `components/cart/actions.ts`; `lib/shopify`
- Needs: Next.js with cacheTag/updateTag APIs; React 19; clsx; Shopify Storefront API
- Change: Set httpOnly, secure and a lifetime on the cart cookie, check Shopify userErrors, and verify the webhook HMAC instead of a secret in the URL.
- Watch out: The cartId cookie is set without httpOnly, secure or an expiry. addToCart assumes the cookie exists. revalidate reads its secret from the query string and answers HTTP 200 even when it is wrong. Money uses floats, and tax shows as zero until the server replies.
- README says otherwise: README says the repository is archived and points to vercel/shop.

### drupalcommerce/commerce

**Reference only** · `No licence file` · link only · [upstream](https://github.com/drupalcommerce/commerce)

Drupal shop modules. A splitter divides an amount over order items with decimal maths, and draft orders are repriced through ordered processors when they go stale.

- **Split an amount over order items**: [`modules/order/src/PriceSplitter.php:43`](https://github.com/drupalcommerce/commerce/blob/643bb39620c083f6d52acd41c8170d7f34b40e1c/modules/order/src/PriceSplitter.php#L43) (upstream) `split`. Uses decimal strings, not floats, and hands out leftover smallest units so parts add up to the total.
- **Reprice draft orders**: [`modules/order/src/OrderRefresh.php:133`](https://github.com/drupalcommerce/commerce/blob/643bb39620c083f6d52acd41c8170d7f34b40e1c/modules/order/src/OrderRefresh.php#L133) (upstream) `refresh`. Refreshes on age or day change, clears old adjustments first, and respects prices an admin overrode.
- Use it to: split an order discount across items; refresh cart prices when stale; sequential order numbers per store
- Needs: Drupal; PHP bcmath
- Change: No licence file, and composer.json says GPL-2.0 or later: do not copy; install the module or write your own.
- Watch out: composer.json targets Drupal 8.8 and 9, so this mirror looks old.

### getdokan/dokan

**Reference only** · `No licence file` · link only · [upstream](https://github.com/getdokan/dokan)

WordPress plugin that turns WooCommerce into a multi-vendor marketplace. It splits orders per vendor, works out commissions and refunds, and checks withdrawal requests.

- **Share of a refund between vendor and marketplace**: [`includes/Commission/OrderRefundCommission.php:21`](https://github.com/getdokan/dokan/blob/ca0cb3fde0fcf3b9ceab2d663514ebeee1611411/includes/Commission/OrderRefundCommission.php#L21) (upstream) `OrderRefundCommission`. Splits product, tax, shipping and gateway-fee refunds by who received them, spreads refunds entered only as an amount, and rounds running totals so the credits still add up to the original earning.
- **One sub-order per vendor**: [`includes/Order/Manager.php:953`](https://github.com/getdokan/dokan/blob/ca0cb3fde0fcf3b9ceab2d663514ebeee1611411/includes/Order/Manager.php#L953) (upstream) `maybe_split_orders`. Copies items, shipping and the vendor's share of coupons to each sub-order, avoids counting coupon use twice, and skips orders already split or with only one vendor.
- Use it to: split a WooCommerce order by vendor; marketplace commission by category; work out who pays for a partial refund; vendor withdrawal request checks
- Needs: WordPress; WooCommerce
- Change: Learn the money rules and write your own; the repository shows no licence file.
- Watch out: Amounts are PHP floats with rounding at the edges. create_sub_order saves the order before adding items and returns an error without removing the half-built order. create_taxes puts the vendor's whole tax on every tax rate line until totals are recalculated. The withdrawal check and insert are separate calls with no lock seen in Withdraw/Manager.php.

### grandnode/grandnode2

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/grandnode/grandnode2)

ASP.NET Core shop on MongoDB. Stock changes take a database-backed lock on every product involved, reload the product, then check and reserve inside the lock.

- **All-or-nothing stock reservation**: [`src/Business/Grand.Business.Catalog/Services/Products/InventoryManageService.cs:228`](https://github.com/grandnode/grandnode2/blob/6a6dbe30aef1e4f85d59a02d8496318c464ad733/src/Business/Grand.Business.Catalog/Services/Products/InventoryManageService.cs#L228) (upstream) `TryReserve`. Locks the product, its bundle parts and associated products together, re-reads stock after locking, and covers warehouses and attribute combinations.
- **Multi-key lock with expiry**: [`src/Core/Grand.Data/ResourceLockBase.cs:19`](https://github.com/grandnode/grandnode2/blob/6a6dbe30aef1e4f85d59a02d8496318c464ad733/src/Core/Grand.Data/ResourceLockBase.cs#L19) (upstream) `Acquire`. Takes keys in sorted order to avoid deadlock, clears expired holders, gives up after a wait limit, and releases what it took if a later key fails. Release checks the owner.
- Use it to: reserve stock without overselling in MongoDB; distributed lock on MongoDB; stock for bundles and attribute combinations
- Needs: .NET; MongoDB
- Change: GPL-3.0: study the design and write your own; do not copy.
- Watch out: The lock lasts 30 seconds by default and is not renewed in the base class, so work that runs longer can lose it. Expiry compares clocks of different servers.

### magento/magento2

**Reference only** · `OSL-3.0` · link only · [upstream](https://github.com/magento/magento2)

Large PHP shop. The whole-cart discount rule spreads a fixed sum over items, addresses and shipping, tracking what is left and carrying rounding differences forward.

- **Fixed cart discount**: [`app/code/Magento/SalesRule/Model/Rule/Action/Discount/CartFixed.php:85`](https://github.com/magento/magento2/blob/8a698c4f04050078bc73ee03877dc550e8522191/app/code/Magento/SalesRule/Model/Rule/Action/Discount/CartFixed.php#L85) (upstream) `calculate`. Tracks the unused part of the discount per rule across items and addresses, and can include shipping.
- **Rounding carry-over**: [`app/code/Magento/SalesRule/Model/DeltaPriceRound.php:53`](https://github.com/magento/magento2/blob/8a698c4f04050078bc73ee03877dc550e8522191/app/code/Magento/SalesRule/Model/DeltaPriceRound.php#L53) (upstream) `round`. Keeps the rounding difference per type and adds it to the next line, so the lines stay close to the exact total.
- Use it to: fixed cart discount across items; carry rounding differences between lines; stop two requests processing one cart
- Needs: Magento framework; MySQL
- Change: OSL-3.0: read for the approach, do not copy.
- Watch out: Amounts are floats, and the rounding carry-over is kept in object state that must be reset between carts.

### medusajs/examples

**Reference only** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/medusajs/examples)

A folder of separate Medusa sample projects. The two read here add an Agentic Commerce Protocol checkout and product bundles, both as Medusa workflows.

- **Agent checkout completion as a workflow**: [`agentic-commerce/src/workflows/complete-checkout-session.ts:45`](https://github.com/medusajs/examples/blob/aae76657952903750dfcaaaf28b6746f20ab1af5/agentic-commerce/src/workflows/complete-checkout-session.ts#L45) (upstream) `completeCheckoutSessionWorkflow`. Takes a cart lock, passes the agent's shared payment token to a payment session, completes the cart, and returns a protocol-shaped error when the region does not offer that provider.
- **Bundle to cart lines**: [`bundled-products/src/workflows/steps/prepare-bundle-cart-data.ts:22`](https://github.com/medusajs/examples/blob/aae76657952903750dfcaaaf28b6746f20ab1af5/bundled-products/src/workflows/steps/prepare-bundle-cart-data.ts#L22) (upstream) `prepareBundleCartDataStep`. Checks that a valid variant was picked for every bundle item, multiplies quantities and tags each line with the bundle id.
- Use it to: let ChatGPT or another agent check out a cart; sell product bundles in Medusa; send agentic commerce order webhooks; lock a cart in a Medusa workflow
- Needs: Medusa v2; Stripe provider (agentic-commerce)
- Change: No licence was found at the repository root, so use it as a guide and write your own steps.
- Watch out: validateAgenticRequest is fully commented out, so agent routes are open until you write the check; the commented version would also skip signatures whenever a body is present. sendWebhookEvent and sendProductFeed only log. verifySignature signs re-serialised JSON instead of the raw body. Refund amounts are multiplied by 100 for every currency, wrong for yen.

### nopSolutions/nopCommerce

**Reference only** · `nopCommerce Public (GPL-3.0 based)` · link only · [upstream](https://github.com/nopSolutions/nopCommerce)

ASP.NET shop. The total service applies discounts, shipping, payment fee, tax, gift cards and reward points in a fixed order. A cache-based helper runs long tasks with a heartbeat.

- **Cart total pipeline**: [`src/Libraries/Nop.Services/Orders/OrderTotalCalculationService.cs:1326`](https://github.com/nopSolutions/nopCommerce/blob/306be34e51faad08213265394a6cb6c4ceb75158/src/Libraries/Nop.Services/Orders/OrderTotalCalculationService.cs#L1326) (upstream) `GetShoppingCartTotalAsync`. Shows the full order of steps, floors totals at zero, optionally rounds between steps, and returns no total when shipping is not known yet.
- **Long task with heartbeat and remote cancel**: [`src/Libraries/Nop.Core/Caching/DistributedCacheLocker.cs:67`](https://github.com/nopSolutions/nopCommerce/blob/306be34e51faad08213265394a6cb6c4ceb75158/src/Libraries/Nop.Core/Caching/DistributedCacheLocker.cs#L67) (upstream) `RunWithHeartbeatAsync`. Keeps the lock alive while work runs and lets another server ask it to stop.
- Use it to: order total calculation order; gift cards and reward points in totals; run one scheduled task across several servers
- Needs: .NET; a distributed cache
- Change: The licence is GPL-based: use it as a specification for your own totals code, do not copy.
- Watch out: The cache lock reads then writes, which is not atomic, so two servers can both enter. It is removed without an owner check. Order placement charges the payment before the order is saved.

### opencart/opencart

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/opencart/opencart)

PHP shop. Changing an order's status drives stock, coupons or credit, fraud checks and subscriptions, and undoes them when the order leaves the paid states. Tax rates are chosen by address, zone and customer group.

- **Order status change with side effects**: [`upload/catalog/model/checkout/order.php:769`](https://github.com/opencart/opencart/blob/edca0405343832a989cb67b7a52bd4d421a5feb0/upload/catalog/model/checkout/order.php#L769) (upstream) `addHistory`. Applies stock and total effects only on entering processing or complete, and reverses them on leaving, so moves between paid states do not count twice.
- **Tax rates by zone**: [`upload/system/library/cart/tax.php:205`](https://github.com/opencart/opencart/blob/edca0405343832a989cb67b7a52bd4d421a5feb0/upload/system/library/cart/tax.php#L205) (upstream) `getRates`. Combines fixed and percent rates per tax class, chosen by shipping, payment or store address.
- Use it to: stock changes on order status; reverse an order's effects on cancel; tax rates by zone and customer group
- Needs: PHP; MySQL
- Change: GPL-3.0: use the status rules as a checklist, do not copy.
- Watch out: No transaction or row lock was seen in addHistory, so two calls at once could subtract stock twice. Stock can go below zero. SQL is built from strings with casts and escaping. Tax uses floats.

### oroinc/orocommerce

**Reference only** · `OSL-3.0` · link only · [upstream](https://github.com/oroinc/orocommerce)

PHP B2B shop. Price rules written as expressions are compiled into one database insert-select, and price list schedules are merged into time windows with a prepared combined list for each.

- **Price rules compiled to SQL**: [`src/Oro/Bundle/PricingBundle/Compiler/PriceListRuleCompiler.php:104`](https://github.com/oroinc/orocommerce/blob/d2bd80628244d6f98592435b4f2eede1bd6024a6/src/Oro/Bundle/PricingBundle/Compiler/PriceListRuleCompiler.php#L104) (upstream) `compileQueryBuilder`. Prices are computed in the database, not product by product. Guards against division by zero, handles unit precision and currency, and leaves manual prices alone.
- **Price list activation windows**: [`src/Oro/Bundle/PricingBundle/Builder/CombinedPriceListActivationPlanBuilder.php:124`](https://github.com/oroinc/orocommerce/blob/d2bd80628244d6f98592435b4f2eede1bd6024a6/src/Oro/Bundle/PricingBundle/Builder/CombinedPriceListActivationPlanBuilder.php#L124) (upstream) `generateActivationRules`. Merges overlapping schedules into windows, each with its own combined list, and skips expired ones.
- Use it to: B2B price list rules; combine price lists per customer; scheduled price lists
- Needs: Symfony; Doctrine; Oro platform
- Change: OSL-3.0: borrow the design (compile rules, prepare combined lists), do not copy.
- Watch out: Tightly tied to Oro's expression language and price list entities.

### PrestaShop/PrestaShop

**Reference only** · `OSL-3.0` · link only · [upstream](https://github.com/PrestaShop/PrestaShop)

PHP shop. One calculator applies each cart rule: free shipping, gift, percent or fixed amount, on the order, one product, the cheapest or a selection.

- **Cart rule calculator**: [`src/Core/Cart/CartRuleCalculator.php:83`](https://github.com/PrestaShop/PrestaShop/blob/a5e366a075bb94fd0093e7ad83096867a71b5552/src/Core/Cart/CartRuleCalculator.php#L83) (upstream) `applyCartRule`. Covers most voucher types in one place, keeps tax-included and tax-excluded amounts side by side, converts currency and caps the discount at the total.
- Use it to: apply vouchers to a cart; percent discount on cheapest or chosen products; fixed discount with tax and currency
- Needs: PrestaShop core
- Change: OSL-3.0: use as a list of cases to support, do not copy.
- Watch out: The order-level percent branch passes tax-excluded first while the AmountImmutable constructor expects tax-included first, so the two look swapped (feature-flagged path). Amounts are floats, with no correction for leftover cents seen.

### saleor/saleor-storefront

**Reference only** · `BSD-3-Clause` · [local copy](../../commerce/ecommerce/vendored/saleor-storefront/) · [upstream](https://github.com/saleor/saleor-storefront)

Old Next.js storefront for Saleor with offline support and a separate sitemap builder. Based on Saleor SDK 0.3 and Apollo Client 2, so its ideas last longer than its code.

- **Checkout step guard**: [`src/@next/hooks/useCheckoutStepState.ts:16`](https://github.com/saleor/saleor-storefront/blob/52ea1dd236433466b7506c286c2f82488d35d883/src/@next/hooks/useCheckoutStepState.ts#L16) (upstream) `useCheckoutStepState`. Works out the furthest allowed step from saved data, skips shipping for digital goods, and sends the shopper back when the cart total no longer equals the created payment.
- **Offline pages for dynamic routes**: [`src/serviceWorker/router.ts:16`](../../commerce/ecommerce/vendored/saleor-storefront/src/serviceWorker/router.ts#L16) `Router`. Matches a requested URL to the precached page of a dynamic Next.js route, so product pages can open offline from one cached shell.
- **Page-by-page GraphQL fetch for the sitemap**: [`src/sitemap/fetchItems.ts:20`](../../commerce/ecommerce/vendored/saleor-storefront/src/sitemap/fetchItems.ts#L20) `fetchItems`. Follows cursors until the last page, so large catalogues are not cut off at the first page.
- Use it to: work out which checkout step a shopper may open; offline fallback for dynamic Next.js pages; build a sitemap from a GraphQL API
- Needs: Next.js (pages router); @saleor/sdk 0.3; Apollo Client 2
- Change: Rewrite the ideas on a current stack: the licence allows copying, but the dependencies are long out of date.
- Watch out: Deprecated. The runtime cache is never cleared on activation: deleteEntriesForCache returns a function that the service worker does not call. The local copy lacks most hooks, components and page logic, including the checkout step guard.
- README says otherwise: README lists offline mode as beta; the code has it, but the cache-clearing step above does nothing.

### scottyzen/woonuxt

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/scottyzen/woonuxt)

Nuxt storefront for WooCommerce over WPGraphQL. Its cart shows changes at once but sends them to the server one after another.

- **Queued optimistic cart**: [`woonuxt_base/app/composables/useCart.ts:185`](https://github.com/scottyzen/woonuxt/blob/141ae308cd5f89d1cba94bb3285be9d079b7dbb0/woonuxt_base/app/composables/useCart.ts#L185) (upstream) `enqueueCartMutation`. Runs cart calls in order, merges quick repeat clicks into one request, shows the server cart only when the queue is empty, and reloads the real cart if any call failed.
- **Login token refresh**: [`woonuxt_base/app/composables/useAuthTokens.ts:141`](https://github.com/scottyzen/woonuxt/blob/141ae308cd5f89d1cba94bb3285be9d079b7dbb0/woonuxt_base/app/composables/useAuthTokens.ts#L141) (upstream) `refreshAuthToken`. Shares one refresh between parallel requests, drops the result if the shopper logged in or out meanwhile, times out, and keeps the session on network errors but ends it when the token is rejected.
- Use it to: WooCommerce storefront in Nuxt; queue cart changes so they do not race; refresh a login token once for many requests
- Needs: Nuxt; WPGraphQL; WooGraphQL; JWT login plugin
- Change: GPL-3.0: copy the design, not the code. The same queue is a good fit for any cart API that keeps a server session.
- Watch out: The mutation queue is a module-level variable. Optimistic add changes quantities but not totals, so prices wait for the server. useFiltering finds filters by substring, so a filter name contained in another can clash.

### sharetribe/sharetribe

**Reference only** · `Sharetribe Community licence` · link only · [upstream](https://github.com/sharetribe/sharetribe)

Rails peer-to-peer marketplace. A transaction is preauthorised, accepted by the seller (capture), confirmed by the buyer, then paid out; gateways sit behind adapters and state changes go through one state machine.

- **Stripe Connect payment life cycle: hold, capture, cancel, pay out**: [`app/services/stripe_service/api/payments.rb:2`](https://github.com/sharetribe/sharetribe/blob/d4c8c3a0486f88cb56d9452dd8d1bd871a6da0bc/app/services/stripe_service/api/payments.rb#L2) (upstream) `Payments`. Covers two Connect money flows: separate charges, where the gateway fee is taken off the later transfer, and destination charges, where the payout uses the real transfer amount. Stores the requires_action client secret for 3-D Secure and records the real fee after capture.
- **Preauthorise-accept-confirm process that works with any gateway adapter**: [`app/services/transaction_service/process/preauthorize.rb:6`](https://github.com/sharetribe/sharetribe/blob/d4c8c3a0486f88cb56d9452dd8d1bd871a6da0bc/app/services/transaction_service/process/preauthorize.rb#L6) (upstream) `Preauthorize`. Only accepts allowed states before finalising, treats a second finalise as success, reports a double-booked date as its own error, and can run in the background behind a process token.
- Use it to: marketplace escrow with Stripe manual capture; delayed payout to a seller; authorise now, capture when the seller accepts; void payment on a double booking
- Needs: Rails; Stripe API; delayed_job; statesman
- Change: Rebuild the flow in your own code; the community licence is not a normal permissive one. Keep the split between process, gateway adapter and state machine.
- Watch out: Written against the old PaymentIntent shape (intent.charges.data), which newer Stripe API versions dropped. payout does not check for a missing payment row and I saw no idempotency key passed at this level (stripe_api_wrapper.rb was not read). The payment is saved after the Stripe call, so a crash in between leaves an unrecorded hold.

### vendure-ecommerce/vendure

**Reference only** · `GPL-3.0 / Commercial` · link only · [upstream](https://github.com/vendurehq/vendure)

NestJS and TypeScript commerce server. Orders, payments, fulfilments and refunds all move through one small typed state machine with replaceable processes.

- **Order rules on each state change**: [`packages/core/src/config/order/default-order-process.ts:164`](https://github.com/vendurehq/vendure/blob/64bb746d684fc1493ab3f315018e93e69086d8be/packages/core/src/config/order/default-order-process.ts#L164) (upstream) `configureDefaultOrderProcess`. Refuses to move on without enough stock, eligible shipping, payments that cover the total, or matching fulfilments; locks stock rows only when it is about to allocate; the checks can be switched off by option.
- **SSRF check for user-supplied URLs**: [`packages/core/src/config/asset-import-strategy/assert-public-url.ts:125`](https://github.com/vendurehq/vendure/blob/64bb746d684fc1493ab3f315018e93e69086d8be/packages/core/src/config/asset-import-strategy/assert-public-url.ts#L125) (upstream) `assertPublicUrl`. Checks every address the host resolves to, including IPv6 forms that hide an IPv4 address, and returns the checked address so the download connects to that same one, which defeats DNS rebinding.
- Use it to: order state machine with guards; block SSRF when fetching image URLs; lock stock before payment
- Needs: NestJS; TypeORM; Node.js net.BlockList
- Change: GPL-3.0 or commercial: learn the rules and write your own. The state machine underneath is about 100 lines and simple to rebuild.
- Watch out: jumpTo on the state machine skips every check. canTransitionTo throws if the current state is missing from the config. assertPublicUrl protects you only if the caller really connects to the pinned address, and it does not cover redirects itself.

### woocommerce/woocommerce

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/woocommerce/woocommerce)

WordPress shop plugin. Checkout holds stock with one insert that only succeeds when enough is free; the discount class splits coupons in integer cents.

- **Stock hold in one statement**: [`plugins/woocommerce/src/Checkout/Helpers/ReserveStock.php:294`](https://github.com/woocommerce/woocommerce/blob/016181a978c1baa7a678976dd9c7132d9d534d0a/plugins/woocommerce/src/Checkout/Helpers/ReserveStock.php#L294) (upstream) `reserve_stock_for_product`. Checks stock minus live holds and inserts the hold in the same query with a row lock. Holds expire, products are sorted to avoid deadlocks, and failed queries are retried up to 3 times.
- **Coupon split with leftover cents**: [`plugins/woocommerce/includes/class-wc-discounts.php:572`](https://github.com/woocommerce/woocommerce/blob/016181a978c1baa7a678976dd9c7132d9d534d0a/plugins/woocommerce/includes/class-wc-discounts.php#L572) (upstream) `apply_coupon_remainder`. Spreads leftover cents unit by unit, within what each item can still be discounted and its usage limit.
- Use it to: hold stock during checkout in one SQL statement; split a coupon across cart items; coupon usage limits per item
- Needs: WordPress; MySQL
- Change: GPL-2.0: rewrite the idea for your own tables, or use WooCommerce itself.
- Watch out: The query relies on MySQL row locking; other databases need a different form.

### jluterek/awesome-ecommerce

**Skip** · `CC0-1.0` · link only · [upstream](https://github.com/jluterek/awesome-ecommerce)

A README of links plus one CI job that lints the list. There is no program code.

- Use it to: find ecommerce tools and libraries; browse an ecommerce link list
- Watch out: Nothing to reuse: it is a link list only.

### nopCommerce/nopCommerce

**Skip** · `Unavailable (gh: Not Found (HTTP 404))` · link only · [upstream](https://github.com/nopCommerce/nopCommerce)

The repository address returns not found, so there is no code to read. The live project is nopSolutions/nopCommerce, listed separately.

- Use it to: ASP.NET shop; nopCommerce source
- Watch out: Gone (404). Use the nopSolutions/nopCommerce entry instead.

### vendurehq/storefront

**Skip** · `MIT` · [local copy](../../commerce/ecommerce/vendored/storefront/) · [upstream](https://github.com/vendurehq/storefront)

A Next.js monorepo scaffold. The home page renders a test button and a demo component; the only UI part is a stock shadcn button, and the sdk folder has only a package.json.

- Use it to: Vendure storefront starter; Next.js monorepo scaffold
- Watch out: No catalogue, cart or checkout code exists here or upstream. Our catalogue text calls it an Angular storefront with cart and checkout; the code is React/Next.js with neither. Its README says it is not meant to be used yet.

---
[← Headless Commerce & Storefronts](./README.md) · [All best parts](../../BEST-PARTS.md)
