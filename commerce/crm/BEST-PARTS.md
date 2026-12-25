# Best Parts: Customer Relationship Management (CRM)

What to reuse from each project, found by reading its code. 9 projects: 2 adapt, 7 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Let an AI agent read CRM data safely | **marmelab/atomic-crm** [`supabase/functions/mcp/validateSql.ts:148`](../../commerce/crm/examples/atomic-crm/supabase/functions/mcp/validateSql.ts#L148) | The only one read that parses the SQL and also runs it under the user's row security. | If you do not use Postgres, give the agent fixed API calls instead. |
| Merge duplicate contacts | **marmelab/atomic-crm** [`supabase/functions/merge_contacts/index.ts:80`](../../commerce/crm/examples/atomic-crm/supabase/functions/merge_contacts/index.ts#L80) | MIT, short, and runs in one transaction. | Study twentyhq/twenty for custom objects, previews and hidden fields. |
| Send webhooks to addresses users type in | **krayin/laravel-crm** [`packages/Webkul/Automation/src/Services/WebhookService.php:180`](../../commerce/crm/vendored/laravel-crm/packages/Webkul/Automation/src/Services/WebhookService.php#L180) | MIT and guards against internal addresses, redirects and DNS changes. | Study erxes/erxes for retries and idempotency, which this lacks. |
| Import contacts or leads from a file | **krayin/laravel-crm** [`packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php:23`](../../commerce/crm/vendored/laravel-crm/packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php#L23) | Validates first and runs in queued batches with errors per row. | For a few hundred rows a simple loop is enough. |
| Turn incoming email into tickets or notes | **freescout-help-desk/freescout** [`app/Console/Commands/FetchEmails.php:519`](https://github.com/freescout-help-desk/freescout/blob/30dddf7de90a037b56297c5190c243c8e58ef512/app/Console/Commands/FetchEmails.php#L519) (upstream) | Covers the most mail quirks of those read. Reference only. | For MIT code and forwarded mail only, use the postmark function in marmelab/atomic-crm. |
| Run multi-step automations | **erxes/erxes** [`apps/api/src/modules/automations/engine.ts:309`](https://github.com/erxes/erxes/blob/c1d29caeb0ad4bcb85089762d36ac96dcedb7716/apps/api/src/modules/automations/engine.ts#L309) (upstream) | Best crash and retry design of those read. Reference only. | Study salesagility/SuiteCRM for simple on-save rules. |

## Every project

### krayin/laravel-crm

**Adapt** · `MIT` · [local copy](../../commerce/crm/vendored/laravel-crm/) · [upstream](https://github.com/krayin/laravel-crm)

Laravel CRM with leads, email, workflows, imports and grids.

- **Webhook sender with SSRF guard**: [`packages/Webkul/Automation/src/Services/WebhookService.php:180`](../../commerce/crm/vendored/laravel-crm/packages/Webkul/Automation/src/Services/WebhookService.php#L180) `resolveSafeEndpoint`. Checks the resolved IP, including IPv4 hidden inside IPv6 forms, re-checks every redirect, and pins the checked address so DNS cannot change between check and call.
- **Batched importer**: [`packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php:23`](../../commerce/crm/vendored/laravel-crm/packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php#L23) `AbstractImporter`. Validates rows first, stores batches of 100, then runs import, link and index steps as chained queue batches, with errors kept per row.
- **Server-side data grid**: [`packages/Webkul/DataGrid/src/DataGrid.php:352`](../../commerce/crm/vendored/laravel-crm/packages/Webkul/DataGrid/src/DataGrid.php#L352) `processRequestedFilters`. One class handles filters, sorting, paging and export from column definitions.
- **Record scoping by user or group**: [`packages/Webkul/Admin/src/Bouncer.php:73`](../../commerce/crm/vendored/laravel-crm/packages/Webkul/Admin/src/Bouncer.php#L73) `scopeToAuthorizedUsers`. Applies global, group or own-records visibility to a query.
- Use it to: send user-defined webhooks safely; import CSV in batches with row errors; build server-side data grids; run if-this-then-that rules
- Needs: laravel/framework; guzzlehttp/guzzle
- Change: Pull the SSRF functions into your own HTTP client class; the constructor wants a person repository you will not need. Check grid sort columns against your column list.
- Watch out: The local copy lacks the lead, email, automation and import code. DNS pinning works only with curl. No retries or signing on webhooks. Validator.php can return an undefined result for some array comparisons. The grid passes the sort column on unchecked and fails on an unknown filter. Bouncer leaves models without user_id unscoped.

### marmelab/atomic-crm

**Adapt** · `MIT` · [local copy](../../commerce/crm/examples/atomic-crm/) · [upstream](https://github.com/marmelab/atomic-crm)

React and Supabase CRM. Its strongest reusable parts are the server functions: an SQL guard for AI access, row-level-security query runner, email intake and contact merge.

- **SQL guard for AI-written queries**: [`supabase/functions/mcp/validateSql.ts:148`](../../commerce/crm/examples/atomic-crm/supabase/functions/mcp/validateSql.ts#L148) `validateReadOnly`. Parses the SQL to a tree instead of using regex. One statement only, checks the type of each CTE, limits schemas, and blocks set_config and the *_to_xml functions that can run hidden SQL. It walks the raw tree because the library visitor skips DISTINCT ON and OVER.
- **Run a query as the signed-in user**: [`supabase/functions/mcp/rlsPostgres.ts:106`](../../commerce/crm/examples/atomic-crm/supabase/functions/mcp/rlsPostgres.ts#L106) `createRlsPostgres`. Each query gets its own transaction with JWT claims, the authenticated role, an 8 second timeout and an optional read-only mode. Connections that end in a bad state are dropped rather than returned to the pool.
- **Weighted search over several tables**: [`supabase/schemas/08_search.sql:4`](../../commerce/crm/examples/atomic-crm/supabase/schemas/08_search.sql#L4) `global_search`. Generated tsvector columns with GIN indexes, accent folding, prefix matching on every word, per-table caps, and it runs as the caller so row security still applies.
- **Contact merge**: [`supabase/functions/merge_contacts/index.ts:80`](../../commerce/crm/examples/atomic-crm/supabase/functions/merge_contacts/index.ts#L80) `mergeContacts`. Moves tasks, notes and the contact id arrays on deals to the winner, combines emails, phones and tags, then deletes the loser, all in one transaction under the caller's permissions.
- Use it to: let an AI agent query Postgres safely; turn forwarded emails into contact notes; merge duplicate contacts; search across CRM tables
- Copy with it: `supabase/functions/mcp/validateSql.test.ts`; `supabase/functions/mcp/rlsPostgres.test.ts`
- Needs: pgsql-ast-parser; postgres (via your own client); Supabase
- Change: The two mcp files stand mostly alone. For search and merge, swap in your own tables. Pass the user id as a parameter in the merge instead of building the SQL string.
- Watch out: The statement-type check looks only one CTE level deep, so keep the read-only transaction as the real barrier. The merge puts the user id into SQL text. The kanban reorder (DealListContent.tsx) updates rows one by one without a transaction. The Postmark webhook trusts x-forwarded-for, which may be spoofable behind some proxies.

### erxes/erxes

**Reference only** · `No licence file` · link only · [upstream](https://github.com/erxes/erxes)

Customer platform with a durable automation engine.

- **Durable workflow engine**: [`apps/api/src/modules/automations/engine.ts:309`](https://github.com/erxes/erxes/blob/c1d29caeb0ad4bcb85089762d36ac96dcedb7716/apps/api/src/modules/automations/engine.ts#L309) (upstream) `advanceJob`. Saves each step and queues the next in one transaction under a row lock, calls outside services outside that transaction with an idempotency key, retries 5 times with growing waits, and stops at 500 steps.
- **Run locking and acting identity**: [`apps/api/src/modules/automations/runs.ts:90`](https://github.com/erxes/erxes/blob/c1d29caeb0ad4bcb85089762d36ac96dcedb7716/apps/api/src/modules/automations/runs.ts#L90) (upstream) `lockLiveRun`. Locks only runs that are still live, and the same file resolves the activating member's current permissions instead of permissions saved earlier.
- Use it to: run multi-step automations that survive crashes; run automations under a user's permissions
- Change: Rebuild the step and job transaction pattern on your own queue.
- Watch out: No licence file was found, so do not copy the code.
- README says otherwise: The README calls 4.0 source available and its badge points to an AGPLv3 LICENSE.md, but no licence file was found. Treat the licence as unclear.

### espocrm/espocrm

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/espocrm/espocrm)

PHP CRM with a mass-email engine and its own formula language.

- **Mass email queue**: [`application/Espo/Modules/Crm/Tools/MassEmail/SendingProcessor.php:246`](https://github.com/espocrm/espocrm/blob/84e990ee063748cb3958a824dbce07f4bc7daba2/application/Espo/Modules/Crm/Tools/MassEmail/SendingProcessor.php#L246) (upstream) `sendQueueItem`. Handles hourly limits, invalid and opted-out addresses, a pause check before each item, per-message bounce addresses and a test mode.
- **Formula parser**: [`application/Espo/Core/Formula/Parser.php:45`](https://github.com/espocrm/espocrm/blob/84e990ee063748cb3958a824dbce07f4bc7daba2/application/Espo/Core/Formula/Parser.php#L45) (upstream) `Parser`. Turns admin formulas into a tree without eval, and masks strings and comments before splitting on operators.
- Use it to: send bulk email campaigns; let admins write formulas
- Change: Copy the queue states and the order of checks.
- Watch out: AGPL. The parser is one hand-written file of about 1,650 lines.

### frappe/crm

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/frappe/crm)

Sales CRM on the Frappe framework, with service-level timers and team-based access.

- **SLA deadlines in working hours**: [`crm/fcrm/doctype/crm_service_level_agreement/crm_service_level_agreement.py:269`](https://github.com/frappe/crm/blob/033a9e2fec183464ded75f2f28e14ac5aa95ed0c/crm/fcrm/doctype/crm_service_level_agreement/crm_service_level_agreement.py#L269) (upstream) `calc_time`. Moves a deadline across working hours, weekends and holidays, and supports a rolling response target after each customer reply.
- **Manager-subtree access rule**: [`crm/permissions/org_hierarchy.py:17`](https://github.com/frappe/crm/blob/033a9e2fec183464ded75f2f28e14ac5aa95ed0c/crm/permissions/org_hierarchy.py#L17) (upstream) `permission_query_conditions`. Uses nested-set bounds to find everyone below a manager, adds assigned records, and applies the same rule to lists and single records.
- Use it to: track first-response and resolution deadlines; show managers only their team's records
- Needs: frappe
- Change: Rebuild the ideas in your stack; the code relies on Frappe.
- Watch out: AGPL. calc_elapsed_time steps one second at a time, so long spans are slow, and calc_time appears to loop forever if no working day is set.

### freescout-help-desk/freescout

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/freescout-help-desk/freescout)

Laravel help desk with shared inboxes.

- **Email to conversation matching**: [`app/Console/Commands/FetchEmails.php:519`](https://github.com/freescout-help-desk/freescout/blob/30dddf7de90a037b56297c5190c243c8e58ef512/app/Console/Commands/FetchEmails.php#L519) (upstream) `processMessage`. Removes duplicates by Message-ID, copes with one mail landing in several mailboxes, matches replies through headers and a body marker, and detects bounces.
- **Reply separator**: [`app/Console/Commands/FetchEmails.php:2159`](https://github.com/freescout-help-desk/freescout/blob/30dddf7de90a037b56297c5190c243c8e58ef512/app/Console/Commands/FetchEmails.php#L2159) (upstream) `separateReply`. Tries several quote separators and keeps the shortest result, with special cases for Gmail, Proton and Outlook.
- Use it to: turn a mailbox into tickets; strip quoted text from replies
- Change: Use it as a checklist of real mail quirks for your own parser.
- Watch out: AGPL. Everything sits in one 2,600-line command, so parts are hard to lift.

### salesagility/SuiteCRM

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/SuiteCRM/SuiteCRM)

Large PHP CRM descended from SugarCRM.

- **Workflow runner**: [`modules/AOW_WorkFlow/AOW_WorkFlow.php:223`](https://github.com/SuiteCRM/SuiteCRM/blob/2da3c4684c4a7209522f4065b15296e84fb9f150/modules/AOW_WorkFlow/AOW_WorkFlow.php#L223) (upstream) `run_bean_flows`. The same conditions run in memory when a record is saved and as SQL when the job is scheduled, with a flag that stops a workflow save from starting itself again.
- **Group visibility filter**: [`modules/SecurityGroups/SecurityGroup.php:28`](https://github.com/SuiteCRM/SuiteCRM/blob/2da3c4684c4a7209522f4065b15296e84fb9f150/modules/SecurityGroups/SecurityGroup.php#L28) (upstream) `getGroupWhere`. Limits lists to records shared with the user's groups through an EXISTS subquery, which avoids duplicate rows.
- Use it to: share records by security group; run rules on save and on a schedule
- Change: Use the two-mode condition idea; write it with bound parameters.
- Watch out: AGPL. SQL is built by joining strings in both files. Old code style.

### sneg55/awesome-open-source-crm

**Reference only** · `CC0-1.0` · link only · [upstream](https://github.com/sneg55/awesome-open-source-crm)

A curated list of CRMs. The only code is one small script that checks the listed GitHub repos for being archived, gone or not pushed for a year.

- **Stale-repo checker for a README list**: [`scripts/check_stale.py:21`](https://github.com/sneg55/awesome-open-source-crm/blob/a8b9669aa5c068bd9911416f7d9ce5620705ee23/scripts/check_stale.py#L21) (upstream) `main`. Reads GitHub links out of the README, asks the API about each, and exits 1 when any is archived, erroring or has no push in 365 days, so it fits a scheduled CI job.
- Use it to: choose a CRM to look at; check a link list for dead repos
- Change: Add rate-limit handling and redirects for renamed repos.
- Watch out: No CRM code here. The script only catches HTTP errors, so a network failure stops it.
- README says otherwise: It is a list, not a CRM.

### twentyhq/twenty

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/twentyhq/twenty)

CRM with user-defined objects. The merge runner works from field metadata, so it covers custom objects too.

- **Metadata-driven record merge**: [`packages/twenty-server/src/engine/api/common/common-query-runners/common-merge-many-query-runner.service.ts:87`](https://github.com/twentyhq/twenty/blob/44f455a745055112900fcd0a98fc18265639a200/packages/twenty-server/src/engine/api/common/common-query-runners/common-merge-many-query-runner.service.ts#L87) (upstream) `performDeepMerge`. Merges field by field with a priority record, offers a dry run, and moves relations to the survivor in one transaction. It refuses the merge if values the user cannot read would be lost without notice.
- Use it to: merge duplicate records of any type; preview a merge before saving
- Needs: NestJS; TypeORM
- Change: Copy the design, not the code: dry run, priority record, refusal on unreadable fields.
- Watch out: AGPL. Tied closely to its own metadata and ORM layers.

---
[← Customer Relationship Management (CRM)](./README.md) · [All best parts](../../BEST-PARTS.md)
