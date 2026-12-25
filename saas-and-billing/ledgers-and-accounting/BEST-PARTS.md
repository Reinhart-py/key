# Best Parts: Ledgers & Accounting

What to reuse from each project, found by reading its code. 6 projects: 1 reuse as is, 2 adapt, 3 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Add wallets and balances to an app | **blnkfinance/blnk** [`transaction_idempotency.go:158`](../../saas-and-billing/ledgers-and-accounting/vendored/blnk/transaction_idempotency.go#L158) | Complete ledger server on Postgres and Redis with holds, safe retries and readable data. | Choose tigerbeetle for very high volume, or formancehq/ledger when finance staff want to describe flows as scripts. |
| Move money at very high volume with strict limits | **tigerbeetle/tigerbeetle** [`src/clients/python/samples/two-phase/main.py:76`](../../saas-and-billing/ledgers-and-accounting/vendored/tigerbeetle/src/clients/python/samples/two-phase/main.py#L76) | A database built only for transfers, with limits, holds and grouped transfers built in and clients for six languages. | Choose blnk if you want to query everything in Postgres and have modest volume. |
| Split marketplace payments with fees and payouts | **formancehq/ledger** [`pkg/scenario/marketplace.go:131`](../../saas-and-billing/ledgers-and-accounting/vendored/formancehq-ledger/pkg/scenario/marketplace.go#L131) | Fee and payout rules are short scripts, and the example covers deposit, purchase, reversal and payout. | For only the splitting maths in Go, take CalculateDistributionsPrecise from blnk. |
| Work out which purchase a sale came from (cost basis) | **beancount/beancount** [`beancount/parser/booking_method.py:203`](https://github.com/beancount/beancount/blob/fef7eae209b391fb7b9cb11650bae6abbf6c7aa6/beancount/parser/booking_method.py#L203) (upstream) | Shortest clear version of first-in, last-in and highest-cost matching. | GPL, so read and rewrite. The ledger servers here do not track lots. |
| Match imported bank lines and suggest a category | **Gnucash/gnucash** [`libgnucash/engine/Account.cpp:5506`](https://github.com/Gnucash/gnucash/blob/6301106e3ab787122df64b5b96a0207923d297b0/libgnucash/engine/Account.cpp#L5506) (upstream) | Learns from past choices with simple word counts and stays silent when unsure. | GPL, so rewrite it. For matching statement lines to ledger entries by rules in reusable code, see blnk's reconciliation.go. |

## Every project

### tigerbeetle/tigerbeetle

**Reuse as is** · `Apache-2.0` · [local copy](../../saas-and-billing/ledgers-and-accounting/vendored/tigerbeetle/) · [upstream](https://github.com/tigerbeetle/tigerbeetle)

Database made only for accounts and transfers. You run it as a server and call it from Go, Java, Node, Python, Rust or C; it checks limits, handles holds with timeouts and never edits a transfer.

- **Hold and capture example**: [`src/clients/python/samples/two-phase/main.py:76`](../../saas-and-billing/ledgers-and-accounting/vendored/tigerbeetle/src/clients/python/samples/two-phase/main.py#L76) `POST_PENDING_TRANSFER`. Smallest complete program: create two accounts, reserve an amount, capture part of it and check pending and posted totals after each step. The same sample exists for the other languages.
- **Transfer rules in one function**: [`src/state_machine.zig:3699`](../../saas-and-billing/ledgers-and-accounting/vendored/tigerbeetle/src/state_machine.zig#L3699) `create_transfer`. Every check a ledger needs in a sensible order: seen id first, then accounts, currency group, closed accounts, overflow and limits; nothing is written until all have passed. A good checklist for any ledger.
- **All-or-nothing groups**: [`src/state_machine.zig:2982`](../../saas-and-billing/ledgers-and-accounting/vendored/tigerbeetle/src/state_machine.zig#L2982) `execute_create`. Transfers marked as linked succeed or fail together inside a batch, with a clear status for each, which is how fees and multi-step payments stay whole.
- **Transfer record**: [`src/tigerbeetle.zig:85`](../../saas-and-billing/ledgers-and-accounting/vendored/tigerbeetle/src/tigerbeetle.zig#L85) `Transfer`. Documents each field, including the outside reference fields and the automatic timeout for holds; design your own table from it.
- Use it to: very high volume transfer ledger; reserve money then capture or cancel; all-or-nothing group of transfers; stop an account from going negative; database for payments
- Copy with it: `src/clients/python/samples/basic`; `src/clients/python/samples/walkthrough`; `src/clients/node/samples/two-phase`; `src/clients/go/samples/two-phase`
- Needs: tigerbeetle server; client library for your language
- Change: Start from the two-phase sample in your language. Keep names, users and descriptions in your normal database and store its ids in the user_data fields. Do not try to lift the Zig engine out.
- Watch out: A transfer that failed for a temporary reason, such as not enough funds, cannot be retried with the same id; use a new one. Amounts are whole numbers and both accounts must be in the same ledger, so currency exchange needs two linked transfers. It stores no text.

### blnkfinance/blnk

**Adapt** · `Apache-2.0` · [local copy](../../saas-and-billing/ledgers-and-accounting/vendored/blnk/) · [upstream](https://github.com/blnkfinance/blnk)

Double-entry ledger server in Go on Postgres and Redis. It moves money between balances under a two-key lock, supports holds that are later committed or released, retries by reference, and seals transactions in a hash chain.

- **Retry-safe transaction create**: [`transaction_idempotency.go:158`](../../saas-and-billing/ledgers-and-accounting/vendored/blnk/transaction_idempotency.go#L158) `QueueTransactionIdempotent`. A repeated reference with the same money movement returns the recorded transaction; a different one fails as a conflict naming the fields. Parallel duplicates wait for the winner, and stored values are only shown to a caller allowed to read them.
- **Exact split of an amount**: [`model/transaction.go:343`](../../saas-and-billing/ledgers-and-accounting/vendored/blnk/model/transaction.go#L343) `CalculateDistributionsPrecise`. Fixed, percentage and leftover shares in whole minor units with big integers; the odd units go to the largest fractions first, so the parts always add up to the total.
- **Lock over several balances**: [`internal/lock/lock.go:186`](../../saas-and-billing/ledgers-and-accounting/vendored/blnk/internal/lock/lock.go#L186) `NewMultiLocker`. Removes duplicate keys and sorts them so two opposite transfers cannot deadlock, takes all or none in one Redis script, releases only its own locks and falls back to one key at a time on Redis Cluster.
- **Hash chain over posted transactions**: [`database/chain.go:47`](../../saas-and-billing/ledgers-and-accounting/vendored/blnk/database/chain.go#L47) `ChainPendingTransactions`. Seals rows in the background from one locked head row, so posting stays fast, a crash loses nothing and a second worker simply waits. The hash itself is in model/chain.go.
- Use it to: wallet ledger service with balances; safe retry of a payment without double posting; split an amount into shares without losing a cent; hold money then commit or release; tamper-evident transaction log; match bank statement lines to ledger entries
- Copy with it: `transaction_execution.go`; `transaction_inflight.go`; `model/chain.go`; `model/model.go`; `sql`
- Needs: Go; PostgreSQL; Redis; github.com/redis/go-redis; github.com/shopspring/decimal
- Change: Run Blnk as its own service and call its HTTP API if you need a full ledger. To lift parts, take the lock package or the split function; both stand almost alone once tracing is removed.
- Watch out: Balance locks are Redis keys with a time limit, so read how your database write is guarded before relying on the lock alone. The hash chain joins fields with a plain | and does not escape them. The statement matcher cuts the amount to an integer when starting a search and gives the first rule match, not the best one.

### formancehq/ledger

**Adapt** · `MIT` · [local copy](../../saas-and-billing/ledgers-and-accounting/vendored/formancehq-ledger/) · [upstream](https://github.com/formancehq/ledger)

Ledger server in Go where money movements are postings or small Numscript programs. This version keeps its state in a replicated log with a keyed hash chain; the local copy has the client helpers and example scenarios, not the engine.

- **Marketplace money flow as scripts**: [`pkg/scenario/marketplace.go:131`](../../saas-and-billing/ledgers-and-accounting/vendored/formancehq-ledger/pkg/scenario/marketplace.go#L131) `MarketplaceSetupActions`. Ready account layout and versioned scripts for deposit, purchase with a 3 percent fee and merchant payout: the quickest way to see how a real product maps to a ledger.
- **Posting rule**: [`internal/domain/processing/processor_posting.go:86`](../../saas-and-billing/ledgers-and-accounting/vendored/formancehq-ledger/internal/domain/processing/processor_posting.go#L86) `applyPosting`. Short, complete statement of double entry: keep money in and money out as two growing totals, check funds, refuse overflow instead of wrapping, and write both sides together even when source and destination are the same account.
- **Reversal rule**: [`internal/domain/processing/processor_revert_transaction.go:14`](../../saas-and-billing/ledgers-and-accounting/vendored/formancehq-ledger/internal/domain/processing/processor_revert_transaction.go#L14) `processRevertTransaction`. Never edits the original: posts the opposite movements in reverse order, blocks a second reversal, checks that the money is still there unless forced, and links both transactions.
- **Request builders for the API**: [`pkg/actions/actions.go:495`](../../saas-and-billing/ledgers-and-accounting/vendored/formancehq-ledger/pkg/actions/actions.go#L495) `CreateScriptRefTransactionAction`. One function per ledger action, so Go code can post, revert or tag without building protobuf messages by hand.
- Use it to: programmable double-entry ledger; split a marketplace payment with a platform fee; reverse a transaction safely; chart of accounts for a marketplace; post money movements from a script
- Copy with it: `pkg/scenario/runner.go`; `pkg/scenario/block.go`; `pkg/actions`; `internal/domain/processing/processor_volumes.go`; `internal/domain/processing/processor_posting_test.go`
- Needs: Go; github.com/holiman/uint256; gRPC and protobuf; Numscript
- Change: Run the server and use its API. Copy the account names and scripts from the scenarios into your setup. If you only need the rules, rewrite applyPosting and the reversal on your own SQL tables inside one database transaction.
- Watch out: Go code here imports internal packages of the same module, so pkg/actions and pkg/scenario do not compile outside the repository as they are. The special world account may go negative without limit, so scripts must not let user input name the source account. The code is the v3 line; guides for older Postgres versions will not match.

### beancount/beancount

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/beancount/beancount)

Double-entry bookkeeping from text files, in Python. It matches each sale to earlier purchase lots, fills one missing number per currency and reports errors instead of guessing.

- **Lot matching methods**: [`beancount/parser/booking_method.py:203`](https://github.com/beancount/beancount/blob/fef7eae209b391fb7b9cb11650bae6abbf6c7aa6/beancount/parser/booking_method.py#L203) (upstream) `_booking_method_xifo`. One small loop serves first-in, last-in and highest-cost order by changing the sort; it can use several lots for one sale and reports when there are not enough units.
- **Full booking pass**: [`beancount/parser/booking_full.py:130`](https://github.com/beancount/beancount/blob/fef7eae209b391fb7b9cb11650bae6abbf6c7aa6/beancount/parser/booking_full.py#L130) (upstream) `_book`. Clear order of work: group by currency, match sales to lots, fill the missing number, then update running balances from the final result as a cross-check.
- Use it to: cost basis FIFO LIFO HIFO; match sold shares to purchase lots; fill in the missing amount of a transaction; plain-text accounting
- Needs: beancount; Python
- Change: GPL-2.0: use it as a separate program or library only where the licence fits, or write your own from the described method. Your app can write a Beancount text file and run its checker as a separate process.
- Watch out: Average cost is not supported: the method returns an error and its code is switched off. When one currency group fails to book, its postings are skipped but the entry is still kept, so always check the error list.

### firefly-iii/firefly-iii

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/firefly-iii/firefly-iii)

Self-hosted personal finance manager in PHP and Laravel with accounts, budgets, rules and repeating transactions, plus an API.

- **Recurring transaction job**: [`app/Jobs/CreateRecurringTransactions.php:51`](https://github.com/firefly-iii/firefly-iii/blob/0c0fd18ba9ebe6d32bff54971aa283d72324df7e/app/Jobs/CreateRecurringTransactions.php#L51) (upstream) `CreateRecurringTransactions`. Works out due dates over a range, acts only on today's, checks two ways that this date was not already posted, can be forced by hand, and stamps the last date and the count on each transaction.
- Use it to: create recurring transactions daily; personal finance manager; scheduled job that does not post twice
- Needs: PHP; Laravel
- Change: AGPL-3.0: do not copy the code into closed software. Run it as its own service and use its API, or rebuild the daily job from the description.
- Watch out: Only dates equal to the run date are created, so a day on which the job did not run is not caught up by this code. The already-posted check and the insert are separate steps with no lock seen here, so two runs at once could post twice.

### Gnucash/gnucash

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/Gnucash/gnucash)

Desktop double-entry accounting in C and C++. Its import code recognises lines already in the books and learns which account to suggest from earlier choices.

- **Duplicate check for imported lines**: [`gnucash/import-export/import-backend.cpp:579`](https://github.com/Gnucash/gnucash/blob/6301106e3ab787122df64b5b96a0207923d297b0/gnucash/import-export/import-backend.cpp#L579) (upstream) `split_find_match`. Simple points anyone can explain: amount and date count most, a cheque number adds, wrong amount or a far date subtracts heavily, and half-equal text gives a little.
- **Account suggestion from word counts**: [`libgnucash/engine/Account.cpp:5506`](https://github.com/Gnucash/gnucash/blob/6301106e3ab787122df64b5b96a0207923d297b0/libgnucash/engine/Account.cpp#L5506) (upstream) `gnc_account_imap_find_account_bayes`. Counts which account each word was filed under, combines the words and suggests only above 90 percent, so it stays silent when unsure and needs no model or outside service.
- Use it to: find duplicate bank import lines; suggest an account from past choices; categorise transactions by description words; desktop accounting
- Needs: C++ toolchain; GLib
- Change: GPL-2.0: do not copy into closed software. Both ideas are a page of code each; write your own from the description. Exchange data with GnuCash through its import files.
- Watch out: A word seen for only one account gives that account full certainty and rules out the others, because counts are not smoothed. Amounts are compared as floating-point numbers during matching.

---
[← Ledgers & Accounting](./README.md) · [All best parts](../../BEST-PARTS.md)
