# Best Parts: Marketing Automation, Newsletters & Social Scheduling

What to reuse from each project, found by reading its code. 10 projects: 2 reuse as is, 1 adapt, 7 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Publish scheduled posts without double posting | **gitroomhq/postiz-app** [`apps/orchestrator/src/workflows/post-workflows/post.workflow.v1.1.3.ts:121`](https://github.com/gitroomhq/postiz-app/blob/326cae9e8efc97794a8d75a42301b92425e0de50/apps/orchestrator/src/workflows/post-workflows/post.workflow.v1.1.3.ts#L121) (upstream) | It tells apart a publish that never started from one with an unknown result. Study it or run it as a service (AGPL). | inovector/mixpost on Laravel or without Temporal. |
| Post to or read from X (Twitter) in TypeScript | **xdevplatform/twitter-api-typescript-sdk** [`src/request.ts:152`](../../business-operations/marketing-and-social/vendored/twitter-api-typescript-sdk/src/request.ts#L152) | Small code you may copy: login, paging and streams. | postiz or mixpost when you need several networks. |
| Upload to YouTube, send Gmail or edit Sheets from Node | **googleapis/google-api-nodejs-client** [`samples/youtube/upload.js:29`](../../business-operations/marketing-and-social/vendored/google-api-nodejs-client/samples/youtube/upload.js#L29) | Official client with a short example per API. | postiz if you want YouTube posting with scheduling. |
| Manage Google Ads from code | **googleads/google-ads-python** [`examples/error_handling/handle_rate_exceeded_error.py:54`](../../business-operations/marketing-and-social/vendored/google-ads-python/examples/error_handling/handle_rate_exceeded_error.py#L54) | Official client; shows which quota errors to retry and hides private data in logs. | googleapis/google-api-nodejs-client for other Google services. |
| Send newsletters and handle bounces | **Notifuse/notifuse** [`internal/domain/bounce_classification.go:99`](https://github.com/Notifuse/notifuse/blob/136d056b7d26221b7a58c4db6b422f6d8893871d/internal/domain/bounce_classification.go#L99) (upstream) | Sorts bounces from seven sources with one function and has a safe multi-worker queue. Run it as a service. | aaPanel/BillionMail to run your own mail server with IP warm-up limits. |
| Run drip campaigns at each contact's local time | **mautic/mautic** [`app/bundles/CampaignBundle/Executioner/Scheduler/Mode/Interval.php:106`](https://github.com/mautic/mautic/blob/b2c72d0477aa8486931c786a0eca3ff04b2ecdbe/app/bundles/CampaignBundle/Executioner/Scheduler/Mode/Interval.php#L106) (upstream) | Covers timezone, hour window and weekdays per contact. | Notifuse for plain newsletters. |
| Call webhook URLs given by users | **postmill-ai/postmill-app** [`libraries/nestjs-libraries/src/dtos/webhooks/safe.fetch.ts:108`](https://github.com/postmill-ai/postmill-app/blob/00652c2b38404d7bbf201c2ac85c2fb65245335f/libraries/nestjs-libraries/src/dtos/webhooks/safe.fetch.ts#L108) (upstream) | Checks each redirect and connects only to the checked address. AGPL: rebuild the idea. | PostHog/posthog has a permissive Python version of the same guard; Unstructured safe_http.py is another. |
| Find duplicate contacts | **civicrm/civicrm-core** [`CRM/Dedupe/FinderQueryOptimizer.php:618`](https://github.com/civicrm/civicrm-core/blob/364ef2fe0a69904f4f89a9f38ab1f0dafd3e1bd9/CRM/Dedupe/FinderQueryOptimizer.php#L618) (upstream) | Scores matches by weighted rules in SQL and stops early. | easy-invoice-pdf for a simple merge of an imported contact file. |

## Every project

### googleads/google-ads-python

**Reuse as is** · `Apache-2.0` · [local copy](../../business-operations/marketing-and-social/vendored/google-ads-python/) · [upstream](https://github.com/googleads/google-ads-python)

Official Python client for the Google Ads API: login, services, errors, logging and examples.

- **Retry when Google Ads quota is hit**: [`examples/error_handling/handle_rate_exceeded_error.py:54`](../../business-operations/marketing-and-social/vendored/google-ads-python/examples/error_handling/handle_rate_exceeded_error.py#L54) `main`. Shows which quota errors are worth retrying and doubles the wait each time.
- **Hide private data in API logs**: [`google/ads/googleads/interceptors/helpers.py:181`](../../business-operations/marketing-and-social/vendored/google-ads-python/google/ads/googleads/interceptors/helpers.py#L181) `mask_message`. Copies a message and replaces chosen fields before it is logged.
- **Turn gRPC failures into clear errors**: [`google/ads/googleads/interceptors/exception_interceptor.py:259`](../../business-operations/marketing-and-social/vendored/google-ads-python/google/ads/googleads/interceptors/exception_interceptor.py#L259) `_AsyncExceptionInterceptor`. Wraps normal, streaming and async calls and attaches the request id and Google Ads error details.
- **Load client settings**: [`google/ads/googleads/config.py:356`](../../business-operations/marketing-and-social/vendored/google-ads-python/google/ads/googleads/config.py#L356) `load_from_env`. One set of checks for settings from a dict, a YAML file or environment variables.
- Use it to: Google Ads API Python; handle Google Ads rate limit; mask secrets in API logs; load API client config from env
- Copy with it: `google/ads/googleads/interceptors/interceptor.py`; `google/ads/googleads/errors.py`; `google/ads/googleads/util.py`
- Needs: Python; grpcio; google-auth; proto-plus
- Change: Install the google-ads package; copy only the retry and masking patterns. Change the API version in imports to one your account supports.
- Watch out: The local copy leaves out most generated service classes, so it cannot be imported as is. The retry example prints and re-raises; add a cap and random delay for real use.

### googleapis/google-api-nodejs-client

**Reuse as is** · `Apache-2.0` · [local copy](../../business-operations/marketing-and-social/vendored/google-api-nodejs-client/) · [upstream](https://github.com/googleapis/google-api-nodejs-client)

Official Node client for Google APIs. Most code is generated; the samples show how to call each API.

- **OAuth sign-in from a command line tool**: [`samples/oauth2.js:52`](../../business-operations/marketing-and-social/vendored/google-api-nodejs-client/samples/oauth2.js#L52) `authenticate`. Opens the browser, catches the redirect on a local server and stores the tokens on the client.
- **Upload a video to YouTube with progress**: [`samples/youtube/upload.js:29`](../../business-operations/marketing-and-social/vendored/google-api-nodejs-client/samples/youtube/upload.js#L29) `runSample`. Streams the file from disk and reports bytes sent, so the video is not held in memory.
- Use it to: send email with Gmail API; upload video to YouTube; append rows to Google Sheets; Google OAuth in Node
- Needs: Node.js; googleapis; google-auth-library
- Change: Install googleapis, or the smaller @googleapis package for one API. Ask for the narrowest scope: the samples request more than they need.
- Watch out: The local copy has only a few of the generated APIs. Samples use a key file on disk and have no retry. Samples do not check the OAuth state value.

### xdevplatform/twitter-api-typescript-sdk

**Adapt** · `Apache-2.0` · [local copy](../../business-operations/marketing-and-social/vendored/twitter-api-typescript-sdk/) · [upstream](https://github.com/xdevplatform/twitter-api-typescript-sdk)

Small TypeScript client for the X (Twitter) v2 API with typed endpoints, login, paging and streams.

- **Paging that also works with await**: [`src/request.ts:152`](../../business-operations/marketing-and-social/vendored/twitter-api-typescript-sdk/src/request.ts#L152) `paginate`. One return value gives the first page with await or every page with for await.
- **Sign-in, refresh and sign-out**: [`src/OAuth2User.ts:111`](../../business-operations/marketing-and-social/vendored/twitter-api-typescript-sdk/src/OAuth2User.ts#L111) `OAuth2User`. Complete OAuth 2 flow with a PKCE code challenge and refresh before each call.
- **Read a line-by-line stream**: [`src/request.ts:122`](../../business-operations/marketing-and-social/vendored/twitter-api-typescript-sdk/src/request.ts#L122) `stream`. Keeps half-received lines in a buffer and closes the connection when the caller stops.
- Use it to: X Twitter OAuth2 PKCE; Twitter API pagination; filtered stream client; post tweet from Node
- Copy with it: `src/utils.ts`; `src/types.ts`; `src/auth.ts`
- Needs: TypeScript; node-fetch
- Change: Keep request.ts and OAuth2User.ts. Refresh once at a time, save new tokens, and use the s256 challenge.
- Watch out: When rate-limit headers are missing, a 429 is retried at once. Two calls at once can both use the same refresh token. The default challenge is plain, not s256. A login URL state value is not checked for you. Multi-byte text can break at stream chunk edges.

### aaPanel/BillionMail

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/Billionmail/BillionMail)

Mail server and bulk campaign tool in Go built around Postfix, with a web panel.

- **Warm-up limits per sender IP and mailbox provider**: [`core/internal/service/warmup/rate_limiter.go:93`](https://github.com/Billionmail/BillionMail/blob/fc36c76c050c3775c5e899faf7403cf0262d2744/core/internal/service/warmup/rate_limiter.go#L93) (upstream) `Allow`. Combines a daily count with an hourly token bucket in Redis and returns how long to wait.
- **Campaign sender**: [`core/internal/service/batch_mail/task_executor.go:36`](https://github.com/Billionmail/BillionMail/blob/fc36c76c050c3775c5e899faf7403cf0262d2744/core/internal/service/batch_mail/task_executor.go#L36) (upstream) `TaskExecutor`. Marks recipients as claimed, sent or failed, and asks the warm-up limiter before each send.
- Use it to: email IP warmup limits; rate limit by mailbox provider; self hosted mail server and campaigns
- Needs: Go; Redis; PostgreSQL; Postfix
- Change: AGPL code cannot be pasted into a closed product. Run it as its own mail service.
- Watch out: The daily counter and its expiry are set in two steps, so a crash can leave a counter that never resets. The sender file was only partly read. Bulk mail needs consent and working unsubscribe.

### civicrm/civicrm-core

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/civicrm/civicrm-core)

CRM for nonprofits: contacts, donations, memberships, events and mass mail.

- **Weighted duplicate search**: [`CRM/Dedupe/FinderQueryOptimizer.php:618`](https://github.com/civicrm/civicrm-core/blob/364ef2fe0a69904f4f89a9f38ab1f0dafd3e1bd9/CRM/Dedupe/FinderQueryOptimizer.php#L618) (upstream) `runTablesQuery`. Adds up rule weights per contact pair in a temp table and stops early once the remaining rules cannot reach the limit.
- **Which rules together are enough**: [`CRM/Dedupe/FinderQueryOptimizer.php:573`](https://github.com/civicrm/civicrm-core/blob/364ef2fe0a69904f4f89a9f38ab1f0dafd3e1bd9/CRM/Dedupe/FinderQueryOptimizer.php#L573) (upstream) `getValidCombinations`. Lists the smallest sets of matching fields that pass the threshold, so useless queries can be skipped.
- Use it to: find duplicate contacts with weighted rules; contact deduplication SQL; nonprofit CRM donations; membership and donor management
- Needs: PHP; MySQL
- Change: AGPL code cannot be pasted into a closed product. Run CiviCRM as a separate service and use its API.
- Watch out: Matches only equal values or equal starts of text, not fuzzy spelling. Marked internal and still being refactored. Tries every combination of rules, so many rules get slow.

### gitroomhq/postiz-app

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/gitroomhq/postiz-app)

Self-hosted scheduler that publishes posts to many social networks, with teams and AI help.

- **Publish a post without posting it twice**: [`apps/orchestrator/src/workflows/post-workflows/post.workflow.v1.1.3.ts:121`](https://github.com/gitroomhq/postiz-app/blob/326cae9e8efc97794a8d75a42301b92425e0de50/apps/orchestrator/src/workflows/post-workflows/post.workflow.v1.1.3.ts#L121) (upstream) `postWorkflowV113`. Never blindly retries a publish call: it separates never started (safe to retry) from outcome unknown (warn the user), and polls status separately.
- Use it to: schedule social media posts; avoid double posting after timeout; social post workflow with Temporal; Buffer alternative self hosted
- Needs: TypeScript; NestJS; Temporal; PostgreSQL
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service and use its public API.
- Watch out: Several versions of this workflow are kept side by side; use the newest. Only part of the workflow file was read.

### inovector/mixpost

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/inovector/mixpost)

Laravel package to schedule and publish social posts from your own server.

- **Publish job for one account**: [`src/Jobs/AccountPublishPostJob.php:17`](https://github.com/inovector/mixpost/blob/41f3dcc4b7d6a2141db7b1112efde33d2d19df2f/src/Jobs/AccountPublishPostJob.php#L17) (upstream) `AccountPublishPostJob`. Skips accounts that already have the post, waits as long as a rate limit asks, and marks accounts that lost access.
- **Bluesky sign-in with key-bound tokens**: [`src/SocialProviders/Bluesky/Concerns/ManagesOAuth.php:217`](https://github.com/inovector/mixpost/blob/41f3dcc4b7d6a2141db7b1112efde33d2d19df2f/src/SocialProviders/Bluesky/Concerns/ManagesOAuth.php#L217) (upstream) `sendTokenRequest`. Never resends a one-time refresh token that may have arrived; retries only when the server asks for a new nonce.
- Use it to: social media scheduler Laravel; Bluesky OAuth DPoP; publish post rate limit retry; refresh token used once
- Needs: PHP; Laravel
- Change: Its licence (AGPL as listed) blocks copying into closed code. Run it as a separate Laravel service.
- Watch out: README names X and Facebook support; only the Bluesky provider and the publish job were read.

### mautic/mautic

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/mautic/mautic)

Marketing automation platform: contacts, segments, drip campaigns, emails, forms and landing pages.

- **Work out when each contact should get a message**: [`app/bundles/CampaignBundle/Executioner/Scheduler/Mode/Interval.php:106`](https://github.com/mautic/mautic/blob/b2c72d0477aa8486931c786a0eca3ff04b2ecdbe/app/bundles/CampaignBundle/Executioner/Scheduler/Mode/Interval.php#L106) (upstream) `groupContactsByDate`. Applies the contact's timezone, send hour, hour window and allowed weekdays, then groups contacts by date for batching.
- **Run due events in batches**: [`app/bundles/CampaignBundle/Executioner/ScheduledExecutioner.php:279`](https://github.com/mautic/mautic/blob/b2c72d0477aa8486931c786a0eca3ff04b2ecdbe/app/bundles/CampaignBundle/Executioner/ScheduledExecutioner.php#L279) (upstream) `validateSchedule`. Checks the schedule again just before sending and moves the event if the campaign changed.
- Use it to: marketing automation campaign delays; send at contact local time; schedule campaign events; email drip campaign
- Needs: PHP; Symfony; Doctrine; MySQL
- Change: GPL: run Mautic as a separate service and use its REST API; do not copy code into closed software.
- Watch out: A window that crosses midnight is swapped instead of treated as overnight. If today's hour has already passed, the message runs at once.

### Notifuse/notifuse

**Reference only** · `Multi-License (AGPL-3.0 / MIT SDK)` · link only · [upstream](https://github.com/Notifuse/notifuse)

Self-hosted newsletter and transactional email platform in Go with many email providers.

- **Sort bounces from many providers**: [`internal/domain/bounce_classification.go:99`](https://github.com/Notifuse/notifuse/blob/136d056b7d26221b7a58c4db6b422f6d8893871d/internal/domain/bounce_classification.go#L99) (upstream) `ClassifyBounce`. One pure function turns SES, Mailgun, Postmark, SendGrid, SparkPost, Mailjet and SMTP bounce data into hard, soft-counted or ignored.
- **Email queue on PostgreSQL**: [`internal/repository/email_queue_postgres.go:181`](https://github.com/Notifuse/notifuse/blob/136d056b7d26221b7a58c4db6b422f6d8893871d/internal/repository/email_queue_postgres.go#L181) (upstream) `dueRowsSQL`. Several workers can pull due rows without waiting on each other, and the claim repeats the due check so a row is not sent early.
- Use it to: classify email bounces; email send queue in Postgres; newsletter platform self hosted; hard bounce soft bounce
- Needs: Go; PostgreSQL
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service and call its API.
- Watch out: Unknown bounces are counted as soft. The row lock ends with the fetch, so the separate claim step is required. Some folders carry a different licence; check before reuse.

### postmill-ai/postmill-app

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/postmill-ai/postmill-app)

Social scheduling and AI media platform; its tree shares layout and names with Postiz.

- **Fetch a user-given URL safely**: [`libraries/nestjs-libraries/src/dtos/webhooks/safe.fetch.ts:108`](https://github.com/postmill-ai/postmill-app/blob/00652c2b38404d7bbf201c2ac85c2fb65245335f/libraries/nestjs-libraries/src/dtos/webhooks/safe.fetch.ts#L108) (upstream) `safeFetch`. Checks every redirect hop, sets a time limit and drops API keys when a redirect leaves the original site.
- **Block private addresses at connect time**: [`libraries/nestjs-libraries/src/dtos/webhooks/ssrf.safe.dispatcher.ts:15`](https://github.com/postmill-ai/postmill-app/blob/00652c2b38404d7bbf201c2ac85c2fb65245335f/libraries/nestjs-libraries/src/dtos/webhooks/ssrf.safe.dispatcher.ts#L15) (upstream) `createSsrfSafeLookup`. Checks the resolved IPs and connects to those same IPs, so a host cannot switch address after the check.
- Use it to: block SSRF in outgoing webhooks; safe fetch user supplied URL; signed webhooks; social media scheduler AI
- Needs: TypeScript; undici
- Change: AGPL code cannot be pasted into a closed product. Rebuild the idea with undici's custom lookup, or run the app as a service.
- Watch out: Webhook signing falls back to the login secret, or an empty key, when no signing secret is set. The dispatcher must come from the same undici version as fetch. A refresh failure of any kind disconnects the channel.

---
[← Marketing Automation, Newsletters & Social Scheduling](./README.md) · [All best parts](../../BEST-PARTS.md)
