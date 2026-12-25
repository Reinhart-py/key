# Best Parts: Transactional Email, Templates & Local Testing

What to reuse from each project, found by reading its code. 17 projects: 3 reuse as is, 6 adapt, 8 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Send transactional email through an API | **resend/resend-node** [`src/resend.ts:204`](../../data-and-backend/integrations/vendored/resend-node/src/resend.ts#L204) | Complete local client that returns errors as values and supports idempotency keys | resend-python for Python, mailgun-go for Go, nodemailer when you have your own SMTP server |
| Verify email provider webhooks | **resend/resend-python** [`resend/webhooks/_webhooks.py:27`](../../messaging/email/vendored/resend-python/resend/webhooks/_webhooks.py#L27) | Standard library only, and it checks timestamp age and key rotation, which the Mailgun and SendGrid checks do not | For Amazon SES through SNS study useplunk/plunk (AGPL, do not copy) |
| Build HTML emails that survive Gmail and Outlook | **resend/react-email** [`packages/react-email/src/components/tailwind/tailwind.tsx:115`](../../messaging/email/vendored/react-email/packages/react-email/src/components/tailwind/tailwind.tsx#L115) | Handles CSS inlining and Gmail limits, and has ready templates locally | mjml when you do not use React or need {{variables}} for another template engine |
| Send over SMTP with pooling and rate limits | **nodemailer/nodemailer** [`src/smtp-pool/index.ts:98`](../../messaging/email/vendored/nodemailer/src/smtp-pool/index.ts#L98) | Pooling, requeue with backoff and cancel in one transport | postal when you must deliver straight to recipient mail servers |
| Deliver mail yourself, with tracking | **postalserver/postal** [`app/senders/smtp_sender.rb:3`](../../messaging/email/vendored/postal/app/senders/smtp_sender.rb#L3) | Only permissive project here with direct MX delivery, soft and hard failure rules and tracking | wildduck or mailcow as references for mailboxes and IMAP |
| Design a bulk campaign sender that can resume | **knadh/listmonk** [`internal/manager/pipe.go:95`](https://github.com/knadh/listmonk/blob/41ada938d582373bf9234847a8d04cfea19bfb36/internal/manager/pipe.go#L95) (upstream) | Safe checkpoint, error pause and send window in one short file; AGPL, so reference only | keila for per-sender limits across servers, mailtrain for sharing workers |
| Test email in development | **axllent/mailpit** [`internal/smtpd/chaos/chaos.go:33`](https://github.com/axllent/mailpit/blob/1f1ccd007e399c83911634a56ba42edf9ae2bbf5/internal/smtpd/chaos/chaos.go#L33) (upstream) | Catches mail and can fake SMTP failures so you can test retries | None of the others here is a test tool |

## Every project

### mailgun/mailgun-go

**Reuse as is** · `BSD-3-Clause` · [local copy](../../messaging/email/vendored/mailgun-go/) · [upstream](https://github.com/mailgun/mailgun-go)

Official Go client for Mailgun with message building, webhook checks and an event poller.

- **Webhook check**: [`webhooks.go:92`](../../messaging/email/vendored/mailgun-go/webhooks.go#L92) `VerifyWebhookSignature`. HMAC-SHA256 over timestamp and token with constant-time compare
- **Event poller**: [`events.go:200`](../../messaging/email/vendored/mailgun-go/events.go#L200) `PollEvents`. Blocks until new events arrive, re-reads the same page for late ones and stops on context cancel
- Use it to: send email with Mailgun in Go; verify Mailgun webhook; poll email delivery events
- Copy with it: `mtypes`; `events`
- Needs: Go
- Change: Import the module. Add a timestamp and token replay check, and remove duplicate events by ID.
- Watch out: The webhook check ignores timestamp age and token reuse. In the poller the 'after' filter never takes effect when PollEvents sets the start time, so repeats are possible.

### resend/resend-node

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/resend-node/) · [upstream](https://github.com/resend/resend-node)

Small typed fetch client for the Resend API. Every call returns {data, error, headers} instead of throwing, and React templates are rendered to HTML before sending.

- **API client core**: [`src/resend.ts:204`](../../data-and-backend/integrations/vendored/resend-node/src/resend.ts#L204) `fetchRequest`. Returns errors as values, copes with non-JSON error bodies, blocks '.' and '..' path segments in IDs, accepts an async function for the API key and sets the Idempotency-Key header
- **Batch sending**: [`src/batch/batch.ts:12`](../../data-and-backend/integrations/vendored/resend-node/src/batch/batch.ts#L12) `Batch`. Renders the React template of each item and sends the strict or permissive validation header
- **Attachment encoding**: [`src/common/utils/encode-base64.ts:1`](../../data-and-backend/integrations/vendored/resend-node/src/common/utils/encode-base64.ts#L1) `encodeBase64`. Uses Buffer when present and chunked btoa on edge runtimes, so large files do not overflow the call stack
- **Webhook check**: [`src/webhooks/webhooks.ts:48`](../../data-and-backend/integrations/vendored/resend-node/src/webhooks/webhooks.ts#L48) `Webhooks`. Verifies the webhook-id, timestamp and signature headers through the standardwebhooks package
- Use it to: send transactional email from Node; batch send emails; typed API client that never throws; verify Resend webhook
- Copy with it: `src/common`; `src/render.ts`
- Needs: standardwebhooks; @react-email/render (optional, only for React templates)
- Change: To reuse the client pattern for another API, change the base URL, user agent and resource classes. Otherwise install the package.
- Watch out: No retries and no timeout. Network failures and aborts both become a generic 'unable to fetch data' error, so the real cause is lost.

### resend/resend-python

**Reuse as is** · `MIT` · [local copy](../../messaging/email/vendored/resend-python/) · [upstream](https://github.com/resend/resend-python)

Python SDK for Resend with sync and async clients. Its webhook check needs only the standard library.

- **Webhook signature check**: [`resend/webhooks/_webhooks.py:27`](../../messaging/email/vendored/resend-python/resend/webhooks/_webhooks.py#L27) `Webhooks`. Its verify method checks an HMAC-SHA256 signature in Svix format, rejects old timestamps, accepts several signatures for key rotation and compares in constant time
- **Sync request layer**: [`resend/request.py:20`](../../messaging/email/vendored/resend-python/resend/request.py#L20) `Request`. Keeps the HTTP status when a proxy returns HTML instead of JSON, and sends idempotency keys
- **Async request layer**: [`resend/async_request.py:21`](../../messaging/email/vendored/resend-python/resend/async_request.py#L21) `AsyncRequest`. Same behaviour for async apps
- Use it to: verify webhook signature in Python; send transactional email from Python; verify Svix webhook without a library
- Needs: requests; typing_extensions; httpx (async only)
- Change: For other Svix senders, lift only the verify method and its tolerance constant. Pass the raw request body.
- Watch out: The API key is a module global, which is awkward for several accounts. No retries.

### mettle/sendportal

**Adapt** · `MIT` · [local copy](../../messaging/email/vendored/sendportal/) · [upstream](https://github.com/mettle/sendportal)

A Laravel shell around the separate mettle/sendportal-core package. This repo holds only login, workspaces and invitations; campaigns, lists and tracking are not in it.

- **Workspace membership trait**: [`app/Traits/HasWorkspaces.php:13`](../../messaging/email/vendored/sendportal/app/Traits/HasWorkspaces.php#L13) `HasWorkspaces`. Checks membership before switching workspace and falls back to another one when none is set
- **Send invitation**: [`app/Services/Workspaces/SendInvitation.php:16`](../../messaging/email/vendored/sendportal/app/Services/Workspaces/SendInvitation.php#L16) `SendInvitation`. Creates a token invite for new people and handles existing users separately
- **Accept invitation**: [`app/Services/Workspaces/AcceptInvitation.php:13`](../../messaging/email/vendored/sendportal/app/Services/Workspaces/AcceptInvitation.php#L13) `AcceptInvitation`. Adds the member and removes the invite
- Use it to: team workspaces in Laravel; invite users to a workspace by email
- Copy with it: `app/Models/Workspace.php`; `app/Models/Invitation.php`; `app/Services/Workspaces/AddWorkspaceMember.php`; `app/Traits/ChecksInvitations.php`; `app/Rules/ValidInvitation.php`
- Needs: Laravel; mettle/sendportal-core (for any email feature)
- Change: Rename namespaces, honour the role stored on the invite and ask existing users before adding them.
- Watch out: Do not pick this for email campaigns: that code is in another repo, which was not read. Existing users are added without consent, the stored invite role is ignored, and a deleted current workspace can cause a type error.

### mjmlio/mjml

**Adapt** · `MIT` · [local copy](../../messaging/email/vendored/mjml/) · [upstream](https://github.com/mjmlio/mjml)

Compiler from MJML markup to responsive HTML. The local copy has only part of the core: helpers, parser, validator and the section, column and button components are missing.

- **Compile function**: [`packages/mjml-core/src/index.js:466`](../../messaging/email/vendored/mjml/packages/mjml-core/src/index.js#L466) `mjml2html`. Parses, validates (skip, soft or strict), renders and optionally minifies; includes are ignored by default
- **Template variable protection**: [`packages/mjml-core/src/index.js:381`](../../messaging/email/vendored/mjml/packages/mjml-core/src/index.js#L381) `sanitizeTemplateVariablesInHtml`. Swaps {{var}} style tokens for safe placeholders before CSS minifying and restores them; detects unbalanced delimiters
- **Section component**: [`packages/mjml-section/src/index.js:6`](../../messaging/email/vendored/mjml/packages/mjml-section/src/index.js#L6) `MjSection`. Produces VML backgrounds for Outlook, including the position maths
- Use it to: compile responsive email markup to HTML; email templates outside React; Outlook background images
- Needs: mjml npm package
- Change: Install the mjml package; the local files do not compile alone. Import mjml2html and await it, as it is async here.
- Watch out: Template protection relies on regular expressions, and one restore pattern reads a single digit, so more than ten delimiter types would break.

### nodemailer/nodemailer

**Adapt** · `MIT-0` · [local copy](../../messaging/email/examples/nodemailer-examples/) · [core code](../../messaging/email/vendored/nodemailer/) · [upstream](https://github.com/nodemailer/nodemailer)

SMTP library, now written in TypeScript under src/. The local copy holds only the example scripts, so the pool, OAuth2 and DKIM code must be read upstream or installed.

- **Pooled SMTP transport**: [`src/smtp-pool/index.ts:98`](../../messaging/email/vendored/nodemailer/src/smtp-pool/index.ts#L98) `SMTPPool`. Limits connections (5) and messages per connection (100), rate limits, requeues with backoff when a connection drops (5 tries) and supports AbortSignal
- **SMTP OAuth2 tokens**: [`src/xoauth2/index.ts:124`](../../messaging/email/vendored/nodemailer/src/xoauth2/index.ts#L124) `XOAuth2`. Runs one renewal while concurrent callers wait, supports refresh tokens and service-account JWT, and redacts secrets in logs
- **Streaming DKIM signer**: [`src/dkim/index.ts:58`](../../messaging/email/vendored/nodemailer/src/dkim/index.ts#L58) `DKIMSigner`. Signs without holding the whole message in memory, spills to a private disk cache and supports several keys
- **Custom SMTP auth example**: [`examples/custom-auth-async.js:9`](../../messaging/email/examples/nodemailer-examples/examples/custom-auth-async.js#L9) `main`. Local example of a hand-written AUTH LOGIN handler
- Use it to: send email over SMTP from Node; SMTP connection pool; OAuth2 login for Gmail SMTP; DKIM signing
- Needs: Node 20 or later
- Change: Install the package rather than lifting single modules, since they share src/shared and the connection code. Adapt the example configs.
- Watch out: Local examples turn on debug logging of SMTP traffic; remove that in production. examples/pool-mx.js is an empty file. Pool queue lives in memory, so a restart loses queued mail.

### postalserver/postal

**Adapt** · `MIT` · [local copy](../../messaging/email/vendored/postal/) · [upstream](https://github.com/postalserver/postal)

Rails mail server. The sender, DKIM, tracking and webhook code is local; the SMTP server, SMTP client, queue worker and row locking are missing.

- **Outbound SMTP sender**: [`app/senders/smtp_sender.rb:3`](../../messaging/email/vendored/postal/app/senders/smtp_sender.rb#L3) `SMTPSender`. Tries every MX and address, skips IPv6 when the source has none, separates soft and hard failures and reads the greylisting delay from the reply
- **DKIM header**: [`app/lib/dkim_header.rb:3`](../../messaging/email/vendored/postal/app/lib/dkim_header.rb#L3) `DKIMHeader`. Relaxed canonicalisation and signing in one small class
- **Open and click tracking**: [`lib/tracking_middleware.rb:3`](../../messaging/email/vendored/postal/lib/tracking_middleware.rb#L3) `TrackingMiddleware`. Serves the pixel even when logging fails and redirects tracked links
- **Webhook delivery**: [`app/services/webhook_delivery_service.rb:3`](../../messaging/email/vendored/postal/app/services/webhook_delivery_service.rb#L3) `WebhookDeliveryService`. Signs requests, records every attempt and retries after 2, 3, 6, 10 and 15 minutes
- Use it to: deliver email directly to MX servers; DKIM signing in Ruby; track opens and clicks; deliver webhooks with retries
- Needs: Rails; MySQL
- Change: Detach the classes from Postal models. For the sender, bring the SMTP client from upstream.
- Watch out: On an SSL error in Auto mode the sender retries without TLS. DKIM loads the whole message into memory.

### resend/react-email

**Adapt** · `MIT` · [local copy](../../messaging/email/examples/react-email-templates/) · [core code](../../messaging/email/vendored/react-email/) · [upstream](https://github.com/resend/react-email)

Component library and renderer that turn React into email-safe HTML. The local copy holds only demo templates; the components and renderer are upstream.

- **Tailwind for email**: [`packages/react-email/src/components/tailwind/tailwind.tsx:115`](../../messaging/email/vendored/react-email/packages/react-email/src/components/tailwind/tailwind.tsx#L115) `Tailwind`. Inlines utilities on each element and moves rules that cannot be inlined, such as media queries, into a style tag in the head
- **CSS downleveling**: [`packages/react-email/src/components/tailwind/utils/css/downlevel-for-email-clients.ts:100`](../../messaging/email/vendored/react-email/packages/react-email/src/components/tailwind/utils/css/downlevel-for-email-clients.ts#L100) `downlevelForEmailClients`. Flattens nested CSS and rewrites range media queries to min/max-width, because Gmail drops a whole style block it cannot parse
- **React to HTML renderer**: [`packages/render/src/node/render.tsx:10`](../../messaging/email/vendored/react-email/packages/render/src/node/render.tsx#L10) `render`. Waits for Suspense, rejects on render errors, strips null characters, adds the XHTML doctype and can output plain text
- **Ready template**: [`apps/demo/emails/01-Barebone/password-reset.tsx:32`](../../messaging/email/examples/react-email-templates/apps/demo/emails/01-Barebone/password-reset.tsx#L32) `PasswordResetEmail`. Local complete example; five styled themes exist beside it
- Use it to: build HTML emails with React; Tailwind CSS in email; email button that works in Outlook; password reset email template
- Copy with it: `apps/demo/emails/01-Barebone/theme.ts`; `apps/demo/emails/01-Barebone/theme-fonts.tsx`
- Needs: react; react-email; tailwindcss; css-tree
- Change: Install react-email and copy only the templates. Replace the logo, copy and image base URL.
- Watch out: Templates build image URLs from VERCEL_URL and fall back to an empty string, so images break elsewhere. Community templates imitate real brands and must be rebranded.

### sendgrid/sendgrid-nodejs

**Adapt** · `MIT` · [local copy](../../messaging/email/vendored/sendgrid-nodejs/) · [upstream](https://github.com/sendgrid/sendgrid-nodejs)

SendGrid's Node packages. The local copy lacks the real classes: the client imports a file that is not there. The working code is upstream.

- **Event webhook check**: [`packages/eventwebhook/src/eventwebhook.js:32`](../../messaging/email/vendored/sendgrid-nodejs/packages/eventwebhook/src/eventwebhook.js#L32) `verifySignature`. Checks the ECDSA signature over timestamp plus raw payload
- **HTTP client**: [`packages/client/src/classes/client.js:23`](../../messaging/email/vendored/sendgrid-nodejs/packages/client/src/classes/client.js#L23) `Client`. Handles EU data residency and sending on behalf of a subuser
- Use it to: verify SendGrid event webhook; send email with SendGrid
- Needs: starkbank-ecdsa; axios
- Change: Install the @sendgrid packages. Give the check the raw body, and add your own timestamp freshness test.
- Watch out: The webhook check does not reject old timestamps, so replays pass. The client has no retries.

### axllent/mailpit

**Reference only** · `MIT` · link only · [upstream](https://github.com/axllent/mailpit)

Go SMTP catcher for development with checks on the captured mail. Two parts stand out: an HTML compatibility checker and a fault injector.

- **HTML email compatibility check**: [`internal/htmlcheck/css.go:28`](https://github.com/axllent/mailpit/blob/1f1ccd007e399c83911634a56ba42edf9ae2bbf5/internal/htmlcheck/css.go#L28) (upstream) `runCSSTests`. Merges inline and linked CSS into the elements, tests it against caniemail data and caps the merged size so hostile mail cannot burn CPU
- **SMTP fault injection**: [`internal/smtpd/chaos/chaos.go:33`](https://github.com/axllent/mailpit/blob/1f1ccd007e399c83911634a56ba42edf9ae2bbf5/internal/smtpd/chaos/chaos.go#L33) (upstream) `Triggers`. Returns chosen SMTP error codes with a set probability at the sender, recipient or auth step, which lets you test retry code
- Use it to: test emails locally; check HTML email client support; simulate SMTP failures
- Needs: Go
- Change: Run it as a separate dev service and point your SMTP settings at it. MIT allows lifting the checks, but they are tied to its own packages.
- Watch out: Link only here; nothing is stored locally. The SMTP server and search code were not read.

### knadh/listmonk

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/knadh/listmonk)

Go newsletter manager on Postgres. It fetches subscribers in batches by last ID and stores a checkpoint that is safe to resume from.

- **Campaign pipe with checkpoints**: [`internal/manager/pipe.go:95`](https://github.com/knadh/listmonk/blob/41ada938d582373bf9234847a8d04cfea19bfb36/internal/manager/pipe.go#L95) (upstream) `NextSubscribers`. Batching, sliding-window send limit, pause after an error threshold, and a checkpoint just below the lowest unfinished subscriber so none is skipped
- **SES bounce webhook**: [`internal/bounce/webhooks/ses.go:120`](https://github.com/knadh/listmonk/blob/41ada938d582373bf9234847a8d04cfea19bfb36/internal/bounce/webhooks/ses.go#L120) (upstream) `ProcessBounce`. Checks the SNS certificate host and signature and separates hard, soft and complaint events
- **Next-campaign query**: [`queries/campaigns.sql`](https://github.com/knadh/listmonk/blob/41ada938d582373bf9234847a8d04cfea19bfb36/queries/campaigns.sql) (upstream). One statement picks due campaigns, counts recipients and applies the opt-in rules
- Use it to: newsletter campaign queue; resume a bulk send after a crash; process SES bounces
- Needs: PostgreSQL
- Change: AGPL: learn the design and write your own.
- Watch out: SES check supports only SNS signature version 1 and fetches the certificate without a timeout. Resuming can resend a few messages, as the checkpoint is conservative.

### mailcow/mailcow-dockerized

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/mailcow/mailcow-dockerized)

Docker setup that joins existing mail software. The most reusable idea in its own code is the login ban manager.

- **Login ban manager**: [`data/Dockerfiles/netfilter/modules/BanManager.py:5`](https://github.com/mailcow/mailcow-dockerized/blob/2dbcac6c142f57ee4f2e1ebb7f8fade0b1900be4/data/Dockerfiles/netfilter/modules/BanManager.py#L5) (upstream) `BanManager`. Counts failures per network, honours allow and deny lists, writes the ban to Redis before the firewall and restores bans after a restart
- Use it to: ban IPs after failed logins; run a full mail server in Docker
- Needs: Redis; iptables or nftables
- Change: GPL: run it as a product, or write your own ban manager from the idea.
- Watch out: The log patterns that trigger a ban were not read.

### Mailtrain-org/mailtrain

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/Mailtrain-org/mailtrain)

Node newsletter manager. A master process hands message batches to workers and a small SMTP server receives bounces.

- **Fair sender scheduler**: [`server/services/sender-master.js:186`](https://github.com/Mailtrain-org/mailtrain/blob/89b189d0f5fcb3bb069dde7c2da72d5acd071dd5/server/services/sender-master.js#L186) (upstream) `selectNextTask`. Gives the next worker to the task with the fewest workers and backs off per SMTP configuration, from 10 up to 300 seconds
- **VERP bounce server**: [`server/services/verp-server.js:15`](https://github.com/Mailtrain-org/mailtrain/blob/89b189d0f5fcb3bb069dde7c2da72d5acd071dd5/server/services/verp-server.js#L15) (upstream) `onRcptTo`. Rejects bounce addresses that match no sent message before accepting the mail body
- Use it to: share send workers between campaigns; VERP bounce handling
- Needs: MySQL
- Change: GPL: use as a design reference only.
- Watch out: Scheduler state is held in memory in one master process, so there is no failover.

### pentacent/keila

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/pentacent/keila)

Elixir newsletter app. A single elected node schedules mail, and token buckets hold each sender under its limits.

- **Multi-window rate limiter**: [`lib/keila/mailings/rate_limiter.ex:61`](https://github.com/pentacent/keila/blob/ceedf2a629fd0fdef1ba67b65e80ac06125403c0/lib/keila/mailings/rate_limiter.ex#L61) (upstream) `consume_tokens`. Takes tokens from the second, minute and hour buckets together or not at all, and saves state so limits survive a restart
- **Single-leader scheduler**: [`lib/keila/mailings/scheduler.ex:108`](https://github.com/pentacent/keila/blob/ceedf2a629fd0fdef1ba67b65e80ac06125403c0/lib/keila/mailings/scheduler.ex#L108) (upstream) `leading?`. Uses a Postgres advisory lock on its own connection to elect one scheduler, then shares slots round robin
- Use it to: rate limit email sending per sender; schedule mail across servers; segment contacts with JSON filters
- Needs: PostgreSQL
- Change: AGPL: copy the idea, not the code.
- Watch out: Buckets refill in whole ticks, so sends come in bursts. Restored state does not credit the time the app was down.

### phpList/phplist3

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/phpList/phplist3)

Long-lived PHP mailing list app. Its bounce script reads a mailbox, finds the member and message, then applies rules.

- **Bounce mailbox processing**: [`public_html/lists/admin/processbounces.php:220`](https://github.com/phpList/phplist3/blob/7fd49802fbe98bcada6846c5dafee22408af65d2/public_html/lists/admin/processbounces.php#L220) (upstream) `processBounceData`. Matches the message and member headers, avoids counting a bounce twice, and falls back to searching the body for an address
- Use it to: process bounce mailbox; unsubscribe after repeated bounces
- Needs: PHP; MySQL; IMAP extension
- Change: AGPL and built on global variables: take the rules, not the code.
- Watch out: Numeric member IDs are matched with a one-digit pattern, so longer IDs are not recognised as IDs. SQL is built from strings.

### useplunk/plunk

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/useplunk/plunk)

TypeScript email platform on SES. The SNS check and the queued send job are careful and easy to learn from.

- **SNS signature check**: [`apps/api/src/services/SnsService.ts:70`](https://github.com/useplunk/plunk/blob/c528ec0c91e2362ea27326d58819df4fa89dec09/apps/api/src/services/SnsService.ts#L70) (upstream) `verifySignature`. Handles signature versions 1 and 2, allows only real SNS hosts, checks the topic belongs to your AWS account and guards the subscription confirm URL
- **Email send job**: [`apps/api/src/jobs/email-processor.ts:122`](https://github.com/useplunk/plunk/blob/c528ec0c91e2362ea27326d58819df4fa89dec09/apps/api/src/jobs/email-processor.ts#L122) (upstream) `processEmailJob`. Claims the row atomically, rechecks unsubscribe and cancelled campaigns at send time, and never resends because of an error after delivery
- Use it to: verify Amazon SNS webhook; send queued email without duplicates; SES bounce webhook
- Needs: AWS SES and SNS; Redis queue; PostgreSQL
- Change: AGPL: reimplement the checks yourself.
- Watch out: SNS fetches have no timeout and the certificate cache has no size limit.

### zone-eu/wildduck

**Reference only** · `EUPL-1.2` · link only · [upstream](https://github.com/zone-eu/wildduck)

Node IMAP and mail server on MongoDB and Redis.

- **Mailbox change journal**: [`lib/imap-notifier.js:30`](https://github.com/zone-eu/wildduck/blob/1602e63306ec9310961fe18be2a4ae2a1c4eba97/lib/imap-notifier.js#L30) (upstream) `ImapNotifier`. Writes changes with an increasing sequence number, then notifies workers through Redis, grouping bursts for up to one second
- **Windowed Redis counters**: [`lib/counters.js:43`](https://github.com/zone-eu/wildduck/blob/1602e63306ec9310961fe18be2a4ae2a1c4eba97/lib/counters.js#L43) (upstream) `asyncTTLCounter`. Counts and expires in one atomic Lua script, so parallel workers cannot pass the limit
- Use it to: IMAP change notifications; atomic rate counters in Redis
- Needs: MongoDB; Redis
- Change: EUPL is copyleft: use for design only.
- Watch out: The IMAP protocol parser in imap-core was not read.

---
[← Transactional Email, Templates & Local Testing](./README.md) · [All best parts](../../BEST-PARTS.md)
