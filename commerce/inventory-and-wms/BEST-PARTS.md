# Best Parts: Inventory Control & Warehouse Management (WMS)

What to reuse from each project, found by reading its code. 9 projects: 3 adapt, 6 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Change and split stock safely | **inventree/InvenTree** [`src/backend/InvenTree/stock/models.py:3012`](../../commerce/inventory-and-wms/vendored/InvenTree/src/backend/InvenTree/stock/models.py#L3012) | MIT, with row locks and a history entry for each change. | Study odoo/odoo when many workers update the same item. |
| Hold stock during checkout | **Inventoros/Inventoros** [`app/Domains/Stock/Services/StockReservationService.php:46`](https://github.com/Inventoros/Inventoros/blob/9559ed25874e8bdece55f6ac4abc99a913318c66/app/Domains/Stock/Services/StockReservationService.php#L46) (upstream) | Has expiry, repeat-safe holds and a fixed lock order. Reference only. | For code you may copy, adapt MoveReserver in aureuserp/aureuserp and add locks. |
| Suggest where to pick an order | **fjykTec/ModernWMS** [`backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs:573`](../../commerce/inventory-and-wms/vendored/ModernWMS/backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs#L573) | Apache-2.0 and subtracts every kind of committed stock. | Study openboxes/openboxes for recalled lots and held bins. |
| Plan production and supply | **frePPLe/frepple** [`src/solver/solverdemand.cpp:15`](../../commerce/inventory-and-wms/vendored/frepple/src/solver/solverdemand.cpp#L15) | MIT and a real solver with limits and rollback. | Study axelor/axelor-open-suite for simple planning by level. |
| Score product data completeness | **akeneo/pim-community-dev** [`src/Akeneo/Pim/Enrichment/Component/Product/Completeness/Model/CompletenessProductMask.php:42`](https://github.com/akeneo/pim-community-dev/blob/755f959efaf4844cf00c4b22b68b32e9f3238a61/src/Akeneo/Pim/Enrichment/Component/Product/Completeness/Model/CompletenessProductMask.php#L42) (upstream) | Simple idea that handles channels and languages. Reference only. | Study atrocore/atrocore if the problem is duplicates rather than gaps. |

## Every project

### fjykTec/ModernWMS

**Adapt** · `Apache-2.0` · [local copy](../../commerce/inventory-and-wms/vendored/ModernWMS/) · [upstream](https://github.com/fjykTec/ModernWMS)

Warehouse system in .NET and Vue, from receiving to dispatch.

- **Availability and pick suggestion**: [`backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs:573`](../../commerce/inventory-and-wms/vendored/ModernWMS/backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs#L573) `ConfirmOrderCheck`. Available stock is on-hand less frozen, less stock tied to open dispatches, unfinished processing and pending moves, matched by location, owner, serial, expiry and price. It then fills the order from the largest locations first.
- **Order confirmation with remainder split**: [`backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs:766`](../../commerce/inventory-and-wms/vendored/ModernWMS/backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs#L766) `ConfirmOrder`. Saves the pick lines and turns any quantity that could not be picked into a new open line.
- Use it to: suggest pick locations for an order; split a partly available order
- Needs: EF Core
- Change: Move the availability query into one shared function; the same joins are repeated in both methods. Add expiry-first ordering if you need it.
- Watch out: ConfirmOrderCheck filters stock with tenant_id == user_id, which looks like a bug. Picking ignores expiry order. Two lines for the same item each see the full stock. No row lock was seen in the lines read.

### frePPLe/frepple

**Adapt** · `MIT` · [local copy](../../commerce/inventory-and-wms/vendored/frepple/) · [upstream](https://github.com/frePPLe/frepple)

Production planning and scheduling with a C++ solver and a Django front end.

- **Demand planning loop**: [`src/solver/solverdemand.cpp:15`](../../commerce/inventory-and-wms/vendored/frepple/src/solver/solverdemand.cpp#L15) `SolverCreate`. Tries a quantity, rolls back if it fails, searches for the largest workable amount, respects minimum shipments and retries at the next possible date.
- **Inventory shortage solver**: [`src/solver/solverbuffer.cpp:17`](../../commerce/inventory-and-wms/vendored/frepple/src/solver/solverbuffer.cpp#L17) `SolverCreate`. Walks the stock timeline and tries moving existing supply earlier, waiting for confirmed supply, then creating new supply.
- **Per-database task scheduler**: [`freppledb/scheduler.py:72`](../../commerce/inventory-and-wms/vendored/frepple/freppledb/scheduler.py#L72) `TaskScheduler`. Keeps a timer per database and claims due jobs with skip-locked row locks, so several workers do not run the same job.
- Use it to: plan production against limits; run timed jobs per database; solve shortages in an inventory timeline
- Needs: C++ toolchain; django
- Change: Use the solver as a whole project or study it; it will not compile from the local copy. The scheduler needs its module-level start-up and Linux signals removed.
- Watch out: The local copy lacks the model, utils and header folders. scheduler.py runs code on import and uses libc.so.6 and SIGUSR1, so Linux only. A task already past its time seems to get no timer.

### inventree/InvenTree

**Adapt** · `MIT` · [local copy](../../commerce/inventory-and-wms/vendored/InvenTree/) · [upstream](https://github.com/inventree/InvenTree)

Django inventory system for parts, stock, builds and orders.

- **Stock split, count and serial locking**: [`src/backend/InvenTree/stock/models.py:3012`](../../commerce/inventory-and-wms/vendored/InvenTree/src/backend/InvenTree/stock/models.py#L3012) `splitStock`. Locks and refreshes the row before changing quantity, writes tracking entries on both sides, and copies test results. Serial numbers are checked again after taking a lock on the part tree, so two users cannot create the same one.
- **Automatic build allocation**: [`src/backend/InvenTree/build/models.py:1999`](https://github.com/inventree/InvenTree/blob/264b2fb725f94f2f1db74d7bd02e286d8f8561e6/src/backend/InvenTree/build/models.py#L1999) (upstream) `auto_allocate_untracked_stock`. Tries the exact part, then variants, then substitutes, with location and expiry filters, and allocates only what is still needed.
- **Supplier import plugin sample**: [`src/backend/InvenTree/plugin/samples/supplier/supplier_sample.py:11`](../../commerce/inventory-and-wms/vendored/InvenTree/src/backend/InvenTree/plugin/samples/supplier/supplier_sample.py#L11) `SampleSupplierPlugin`. Shows the shape of a supplier plugin: settings, supplier list and search. It is the only domain sample in the local copy.
- Use it to: track stock with serial numbers; split and count stock safely; allocate parts to a build
- Needs: django; django-mptt
- Change: Take the lock, refresh and re-check pattern into your own models; the methods depend on many InvenTree models.
- Watch out: The local copy has only packaging, task scripts and plugin samples, not the models. In auto allocation, the available amount does not seem to drop inside the loop, so two lines sharing one stock item may be over-allocated; test this first.

### akeneo/pim-community-dev

**Reference only** · `OSL-3.0` · link only · [upstream](https://github.com/akeneo/pim-community-dev)

Product information system for catalogues with many channels and languages.

- **Completeness by mask**: [`src/Akeneo/Pim/Enrichment/Component/Product/Completeness/Model/CompletenessProductMask.php:42`](https://github.com/akeneo/pim-community-dev/blob/755f959efaf4844cf00c4b22b68b32e9f3238a61/src/Akeneo/Pim/Enrichment/Component/Product/Completeness/Model/CompletenessProductMask.php#L42) (upstream) `completenessCollectionForProduct`. Filled values and required fields both become short attribute-channel-language keys, so completeness is a simple list difference that also names what is missing.
- **Batch calculator**: [`src/Akeneo/Pim/Enrichment/Component/Product/Completeness/CompletenessCalculator.php:26`](https://github.com/akeneo/pim-community-dev/blob/755f959efaf4844cf00c4b22b68b32e9f3238a61/src/Akeneo/Pim/Enrichment/Component/Product/Completeness/CompletenessCalculator.php#L26) (upstream) `fromProductUuids`. Loads product masks and family rules in two batch reads, so large catalogues are not computed one product at a time.
- Use it to: score how complete a product is per channel and language; list missing product fields
- Change: Rebuild the mask idea; it is small in any language.
- Watch out: OSL-3.0. Asking for a mask on a product without a family raises an error by design.

### atrocore/atrocore

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/atrocore/atrocore)

PHP platform for master data and product data.

- **Rule-based record matching**: [`app/Atro/Core/MatchingManager.php:147`](https://github.com/atrocore/atrocore/blob/186f701679b957b57bd51f63d324e45cb92d0843/app/Atro/Core/MatchingManager.php#L147) (upstream) `findMatches`. First narrows to possible matches, then scores them with weighted rules against a minimum. Duplicate checks score both directions, and a matching that returns too many hits turns itself off.
- **Similarity score across fields**: [`app/Atro/Core/MatchingRuleType/FieldsSimilar.php:54`](https://github.com/atrocore/atrocore/blob/186f701679b957b57bd51f63d324e45cb92d0843/app/Atro/Core/MatchingRuleType/FieldsSimilar.php#L54) (upstream) `match`. Compares text by three-letter groups, lists by overlap and other values by equality, and skips fields empty on both sides.
- Use it to: find duplicate or matching records; build a golden record from several sources
- Change: Rebuild the narrow, score, threshold steps.
- Watch out: GPL-3.0. Saving a master record clears all earlier match results for that rule, which may be costly on large data.

### GreaterWMS/GreaterWMS

**Reference only** · `Apache-2.0` · link only · [upstream](https://github.com/GreaterWMS/GreaterWMS)

Django warehouse system covering receiving, picking and dispatch.

- **Order release with back orders**: [`dn/views.py:596`](https://github.com/GreaterWMS/GreaterWMS/blob/8344f3872155d75acce5c5d5d7d95b5b8e18dfc1/dn/views.py#L596) (upstream) `DnOrderReleaseViewSet`. Works out pickable stock from on-hand less inspection, hold, damage and already-picked stock, reserves bin by bin, and moves the shortfall with its weight, volume and cost to a new order.
- Use it to: release orders to picking; create back orders
- Needs: django-rest-framework
- Change: Use it as a map of stock states and rewrite as a service with a transaction and row locks.
- Watch out: The logic lives in a very long view with nested loops and a save per bin. No transaction or lock was seen in the part read. Back order numbers come from the last code plus one, so two users can clash.

### Inventoros/Inventoros

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/Inventoros/Inventoros)

Laravel inventory app with a clear reservation service.

- **Stock reservation service**: [`app/Domains/Stock/Services/StockReservationService.php:46`](https://github.com/Inventoros/Inventoros/blob/9559ed25874e8bdece55f6ac4abc99a913318c66/app/Domains/Stock/Services/StockReservationService.php#L46) (upstream) `StockReservationService`. Repeat requests with the same owner and reference do not double-hold. Rows are locked in a fixed order to avoid deadlocks. Kits, serials, batches, expiry and shortages are all handled.
- Use it to: hold stock during checkout; release expired holds
- Needs: laravel/framework
- Change: Copy the lock order and the owner plus reference key.
- Watch out: AGPL.

### openboxes/openboxes

**Reference only** · `EPL-1.0` · link only · [upstream](https://github.com/openboxes/openboxes)

Supply chain system for health facilities, built on Grails.

- **Allocated quantity query**: [`grails-app/services/org/pih/warehouse/inventory/ProductAvailabilityService.groovy:239`](https://github.com/openboxes/openboxes/blob/dcec6a798b754bd73d0311040bb408cc74aa2e08/grails-app/services/org/pih/warehouse/inventory/ProductAvailabilityService.groovy#L239) (upstream) `getQuantityPickedByProductAndLocation`. Adds open picks from requisitions and returns, and treats recalled lots and held bins differently for each.
- **Availability snapshot**: [`grails-app/services/org/pih/warehouse/inventory/ProductAvailabilityService.groovy:189`](https://github.com/openboxes/openboxes/blob/dcec6a798b754bd73d0311040bb408cc74aa2e08/grails-app/services/org/pih/warehouse/inventory/ProductAvailabilityService.groovy#L189) (upstream) `saveProductAvailability`. Stores on-hand, allocated, on-hold and promisable quantities per bin and lot with batched upserts, sorted first to reduce deadlocks.
- Use it to: show available-to-promise stock by bin and lot; keep a fast availability table
- Needs: Grails
- Change: Copy the four-quantity table and the rule that recalled or held stock is on hold.
- Watch out: EPL-1.0, listed here as not for copying. The insert SQL is built from strings, and the code notes deadlocks are not recovered. The two parts are joined with UNION, so equal rows from both could be dropped.

### pimcore/pimcore

**Reference only** · `Pimcore Open Core licence` · link only · [upstream](https://github.com/pimcore/pimcore)

Data, asset and content platform on Symfony.

- **Ordered file move and delete queue**: [`lib/Asset/StorageQueue/StorageOperationQueueProcessor.php:69`](https://github.com/pimcore/pimcore/blob/3f34a68da42b9312900976ee23e4978106f00970/lib/Asset/StorageQueue/StorageOperationQueueProcessor.php#L69) (upstream) `process`. Runs the newest move to a target first, and if it fails holds back older ones so stale files do not win. A failed delete also blocks later overlapping moves. Has a time limit and heartbeat.
- **Language fallback views**: [`models/DataObject/Localizedfield/Dao.php:766`](https://github.com/pimcore/pimcore/blob/3f34a68da42b9312900976ee23e4978106f00970/models/DataObject/Localizedfield/Dao.php#L766) (upstream) `createLocalizedViews`. Builds one SQL view per language that falls through a language chain, with a special case for date columns that cannot hold empty text.
- Use it to: fall back between languages in SQL; move or delete many stored files in the background
- Change: Learn the ordering rules and the fallback view; write your own.
- Watch out: Pimcore Open Core licence, not open for free copying. View creation errors are only logged.

---
[← Inventory Control & Warehouse Management (WMS)](./README.md) · [All best parts](../../BEST-PARTS.md)
