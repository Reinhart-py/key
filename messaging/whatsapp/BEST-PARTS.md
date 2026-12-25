# Best Parts: WhatsApp Business & Cloud API

What to reuse from each project, found by reading its code. 12 projects: 5 reuse as is, 3 adapt, 2 reference only, 2 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Receive WhatsApp webhooks in JavaScript or TypeScript | **Secreto31126/whatsapp-api-js** [`src/index.ts:84`](../../messaging/whatsapp/vendored/whatsapp-api-js/src/index.ts#L84) | Signature checking is on by default and it runs on Node, Deno, Bun and edge servers. | It reads only the first item of a batch; take the loop from MarcosNicolau/whatsapp-business-sdk, which has no signature check. |
| Build a WhatsApp bot in Python | **david-lev/pywa** [`pywa/server.py:298`](../../messaging/whatsapp/vendored/pywa/pywa/server.py#L298) | Checks signatures, skips duplicate updates and routes to typed handlers. | Use Bindambc/whatsapp-business-java-api for Java and whatsapp-api-js for TypeScript. |
| Encrypt and decrypt WhatsApp Flows | **david-lev/pywa** [`pywa/utils.py:447`](../../messaging/whatsapp/vendored/pywa/pywa/utils.py#L447) | The only project read here with the full key exchange, reply encryption and media checks. | Use meta/openapi for the Flows management endpoints. |
| Generate types or test data for the Cloud API | **meta/openapi** [`business-messaging-api_v23.0.yaml`](../../messaging/whatsapp/examples/meta-openapi/business-messaging-api_v23.0.yaml) | Meta's own description with named examples for messages and webhooks. | Use MarcosNicolau/whatsapp-business-sdk for a ready Node client, after raising its Graph version. |
| Send limited-time offers and carousels | **fbsamples/whatsapp-business-jaspers-market** [`services/message-payloads.js:45`](../../messaging/whatsapp/examples/jaspers-market/services/message-payloads.js#L45) | Small builders with the exact template components. | Use meta/openapi for message types the sample does not cover. |
| Connect as WhatsApp Web without the Cloud API | **WhiskeySockets/Baileys** [`packages/baileys/src/Utils/use-sqlite-auth-state.ts:429`](../../messaging/whatsapp/vendored/Baileys/packages/baileys/src/Utils/use-sqlite-auth-state.ts#L429) | No browser needed, and session storage is transactional. | Use pedroslopez/whatsapp-web.js if you accept running Chromium. Prefer the official Cloud API for business use. |
| Keep a browser login alive across servers | **pedroslopez/whatsapp-web.js** [`src/authStrategies/RemoteAuth.js:27`](../../data-and-backend/integrations/vendored/whatsapp-web.js/src/authStrategies/RemoteAuth.js#L27) | Backs up only the needed profile folders to any store. | Use the Baileys SQLite store when no browser is involved. |

## Every project

### Bindambc/whatsapp-business-java-api

**Reuse as is** · `MIT` · [local copy](../../messaging/whatsapp/vendored/whatsapp-business-java-api/) · [upstream](https://github.com/Bindambc/whatsapp-business-java-api)

Java client built on Retrofit and OkHttp for WhatsApp messages, media, templates and phone settings, with a Jackson parser for webhook bodies.

- **Retrofit service factory and call wrapper**: [`src/main/java/com/whatsapp/api/WhatsappApiServiceGenerator.java:151`](../../messaging/whatsapp/vendored/whatsapp-business-java-api/src/main/java/com/whatsapp/api/WhatsappApiServiceGenerator.java#L151) `executeSync`. Turns API errors into one typed exception, ignores unknown JSON fields, sets a call timeout and supports an authenticated proxy.
- **Webhook body parser**: [`src/main/java/com/whatsapp/api/domain/webhook/WebHook.java:21`](../../messaging/whatsapp/vendored/whatsapp-business-java-api/src/main/java/com/whatsapp/api/domain/webhook/WebHook.java#L21) `constructEvent`. Maps the raw JSON to typed event objects.
- Use it to: whatsapp cloud api in java; send whatsapp from spring; parse whatsapp webhook in java
- Needs: Retrofit; OkHttp; Jackson
- Change: Use it as a dependency. Check X-Hub-Signature-256 on the raw body yourself before parsing, and add retries.
- Watch out: I found no webhook signature check. No retries. The HTTP client and proxy setting are static, so they are shared by the whole process.

### david-lev/pywa

**Reuse as is** · `MIT` · [local copy](../../messaging/whatsapp/examples/pywa-examples/) · [core code](../../messaging/whatsapp/vendored/pywa/) · [upstream](https://github.com/david-lev/pywa)

Python WhatsApp Cloud API framework. It validates and de-duplicates webhooks, routes them to filtered handlers, encrypts WhatsApp Flows traffic and can pause a handler until the user answers.

- **WhatsApp Flows encryption and media decryption**: [`pywa/utils.py:447`](../../messaging/whatsapp/vendored/pywa/pywa/utils.py#L447) `flow_request_media_decryptor`. Limits downloads to allowed hosts, checks both file hashes and the HMAC before AES-CBC decryption, and cleans the file name. default_flow_request_decryptor in the same file does the RSA-OAEP and AES-GCM exchange.
- **Webhook entry point with signature check and duplicate skip**: [`pywa/server.py:298`](../../messaging/whatsapp/vendored/pywa/pywa/server.py#L298) `webhook_update_handler`. Rejects bad signatures and malformed JSON, and skips repeated updates using a bounded, locked hash list.
- **Wait for the next reply inside a handler**: [`pywa/listeners.py:210`](../../messaging/whatsapp/vendored/pywa/pywa/listeners.py#L210) `listen`. Supports filters, cancel conditions and timeout, and replaces an older listener for the same user.
- **Typed data in button ids**: [`pywa/types/callback.py:49`](../../messaging/whatsapp/vendored/pywa/pywa/types/callback.py#L49) `CallbackData`. Turns a dataclass into a button id string and back, so handlers receive typed fields.
- Use it to: whatsapp bot in python; whatsapp flows encryption; decrypt whatsapp flow media; wait for the user's next whatsapp message; typed button callback data
- Copy with it: `pywa/client.py`; `pywa/handlers.py`; `pywa/filters.py`; `pywa/types`; `pywa/errors.py`
- Needs: httpx; cryptography (for Flows); starlette and uvicorn, FastAPI or Flask (for the webhook server)
- Change: Install it as a package for a whole bot. To lift only Flows encryption, copy the functions and their exceptions from pywa/utils.py. Move duplicate tracking to a shared store if you run several workers.
- Watch out: Duplicate tracking and listeners live in one process; listen refuses to run with several uvicorn workers. Handler exceptions are logged and the webhook still returns 200, so Meta will not resend. The local copy has only docs and two examples.

### meta/openapi

**Reuse as is** · `MIT` · [local copy](../../messaging/whatsapp/examples/meta-openapi/) · [upstream](https://github.com/meta/openapi)

One OpenAPI 3.1 file of about 30,000 lines describing the WhatsApp Business endpoints: messages, media, templates, flows, calls, groups, block list, phone registration and the webhook body, with many named examples.

- **Full WhatsApp Business API description with request, response and webhook examples**: [`business-messaging-api_v23.0.yaml`](../../messaging/whatsapp/examples/meta-openapi/business-messaging-api_v23.0.yaml). Gives exact field names for every message type plus realistic webhook payloads, including ad-referral fields, so types and test fixtures can be generated instead of guessed.
- Use it to: generate a whatsapp cloud api client; whatsapp webhook payload examples; mock whatsapp api for tests; whatsapp template and flows endpoints
- Change: Feed it to an OpenAPI generator, or copy only the schemas and examples you need. Check the Graph version you call.
- Watch out: Pinned to v23.0. It is only a description: no client code, retry or signature check. I did not see webhook signing described in the parts read.

### Secreto31126/whatsapp-api-js

**Reuse as is** · `MIT` · [local copy](../../messaging/whatsapp/examples/whatsapp-api-js/) · [core code](../../messaging/whatsapp/vendored/whatsapp-api-js/) · [upstream](https://github.com/Secreto31126/whatsapp-api-js)

TypeScript WhatsApp Cloud API client without runtime dependencies. It verifies the webhook signature with WebCrypto, turns the payload into message, status or call events with reply helpers, and has thin adapters per web framework.

- **Client class with signature check and webhook dispatch**: [`src/index.ts:84`](../../messaging/whatsapp/vendored/whatsapp-api-js/src/index.ts#L84) `WhatsAppAPI`. verifyRequestSignature uses WebCrypto HMAC with a cached key and is on by default; post supports phone, user-id and group senders and hands the handler ready reply and received functions.
- **Fetch-style webhook handler**: [`src/middleware/web-standard.ts:21`](../../messaging/whatsapp/vendored/whatsapp-api-js/src/middleware/web-standard.ts#L21) `handle_post`. Requires Content-Length and caps the body at 3 MB before reading it, then maps errors to status codes; fits any runtime with Request and Response.
- **Batched broadcast**: [`src/index.ts:343`](../../messaging/whatsapp/vendored/whatsapp-api-js/src/index.ts#L343) `broadcastMessage`. Sends in batches of 50 per second by default and returns one promise per recipient.
- Use it to: whatsapp webhook on edge or serverless; verify whatsapp webhook signature; whatsapp cloud api client typescript; broadcast whatsapp messages in batches
- Copy with it: `src/apis/webhook.ts`; `src/middleware/globals.ts`; `src/emitters.ts`; `src/types.ts`; `src/errors.ts`; `src/utils.ts`; `src/messages`
- Change: Loop over every entry, change and message before calling post. Add a reject path to broadcastMessage and a retry on 429/5xx.
- Watch out: post reads only entry[0].changes[0] and the first message or status, so batched webhooks lose items. A failed send in broadcastMessage never settles its promise. Verification uses the global crypto.subtle and Buffer rather than the injected crypto. No retry. The local copy holds only docs and examples.

### WhiskeySockets/Baileys

**Reuse as is** · `MIT` · [local copy](../../messaging/whatsapp/vendored/Baileys/) · [upstream](https://github.com/WhiskeySockets/Baileys)

Speaks the WhatsApp Web protocol over a WebSocket, with Signal encryption, pluggable session storage, event buffering and message retry. A Rust/WASM core and a voice-call package sit beside the TypeScript library.

- **SQLite session store**: [`packages/baileys/src/Utils/use-sqlite-auth-state.ts:429`](../../messaging/whatsapp/vendored/Baileys/packages/baileys/src/Utils/use-sqlite-auth-state.ts#L429) `useSqliteAuthState`. Works with better-sqlite3, node:sqlite or bun:sqlite, uses WAL, a busy timeout and nested savepoints with rollback, so a crash does not leave half-written keys.
- **Transactions and caching around a key store**: [`packages/baileys/src/Utils/auth-utils.ts:227`](../../messaging/whatsapp/vendored/Baileys/packages/baileys/src/Utils/auth-utils.ts#L227) `addTransactionCapability`. Groups key writes per async context with per-record locks and commit retry; makeCacheableSignalKeyStore writes to disk before the cache so they cannot disagree.
- **Reconnect decision**: [`packages/baileys/src/Utils/reconnect.ts:25`](../../messaging/whatsapp/vendored/Baileys/packages/baileys/src/Utils/reconnect.ts#L25) `defaultReconnectPolicy`. Separates fatal codes from restart-now and backs off to 30 seconds with jitter.
- **Resend support for failed decryption**: [`packages/baileys/src/Utils/message-retry-manager.ts:167`](../../messaging/whatsapp/vendored/Baileys/packages/baileys/src/Utils/message-retry-manager.ts#L167) `MessageRetryManager`. Keeps recent messages, counts retries with expiry and limits session rebuilds to once an hour except on MAC errors.
- Use it to: whatsapp web without a browser; store whatsapp session in sqlite; websocket reconnect policy; transactional key store; message retry cache
- Copy with it: `packages/baileys/src/Types`; `packages/baileys/src/Utils`
- Needs: ws; libsignal (workspace package); baileys-core (workspace package); protococktail (workspace package); lru-cache; async-mutex; pino; better-sqlite3 (optional)
- Change: Use the whole package for WhatsApp. reconnect.ts is easiest to lift alone; the key-store code needs the auth types and logger interface.
- Watch out: Unofficial protocol, so accounts can be blocked and changes can break it (general knowledge, not from the code). Session keys are stored as plain JSON in SQLite. The local copy lacks the main TypeScript source: packages/baileys/src and packages/libsignal/src are absent.

### fbsamples/whatsapp-business-jaspers-market

**Adapt** · `Apache-2.0` · [local copy](../../messaging/whatsapp/examples/jaspers-market/) · [upstream](https://github.com/fbsamples/whatsapp-business-jaspers-market)

Express webhook bot for a grocery demo. It answers button taps with approved templates (utility, limited-time offer, carousel) and sends a follow-up once the first message is reported delivered or read, tracked with a short-lived Redis flag.

- **Template payload builders for limited-time offers, card carousels and utility messages**: [`services/message-payloads.js:45`](../../messaging/whatsapp/examples/jaspers-market/services/message-payloads.js#L45) `buildLimitedTimeOfferTemplatePayload`. Shows the exact component JSON for an image header, expiration_time_ms and a copy_code coupon button; buildMediaCardCarouselPayload in the same file does indexed cards.
- **Send a follow-up only after the delivery receipt**: [`services/conversation.js:135`](../../messaging/whatsapp/examples/jaspers-market/services/conversation.js#L135) `handleStatus`. Reacts to delivered/read status rather than a timer, and deletes the Redis flag first so two status events do not send twice.
- **Typing indicator and read receipt before a reply**: [`services/graph-api.js:55`](../../messaging/whatsapp/examples/jaspers-market/services/graph-api.js#L55) `messageWithInteractiveReply`. Marks the incoming message read and shows typing in the same call before sending the interactive reply.
- Use it to: whatsapp limited time offer template; whatsapp media card carousel template; follow-up after message delivered or read; whatsapp demo bot in express
- Copy with it: `services/redis.js`; `services/message.js`; `services/config.js`
- Needs: express; body-parser; redis; facebook-nodejs-business-sdk; dotenv
- Change: Replace template names, media ids and demo copy with your own approved templates. Reject requests with no signature header, compare with crypto.timingSafeEqual, and await or queue the handlers.
- Watch out: verifyRequestSignature in app.js only warns when the signature header is missing, so unsigned requests are accepted. The hash is compared with !=. Handlers are not awaited, so failures become unhandled rejections. Redis set and expire are two separate calls. No dedupe of repeated inbound messages.

### MarcosNicolau/whatsapp-business-sdk

**Adapt** · `MIT` · [local copy](../../messaging/whatsapp/examples/whatsapp-business-sdk/) · [upstream](https://github.com/MarcosNicolau/whatsapp-business-sdk)

Node client over axios for messages, media, business profile and phone-number registration, plus an Express webhook that calls one callback per message, status or error.

- **Typed Cloud API client**: [`src/WABA_client.ts:40`](../../messaging/whatsapp/examples/whatsapp-business-sdk/src/WABA_client.ts#L40) `WABAClient`. Covers media upload and authenticated download, phone registration, verification codes and two-step PIN, not just sending.
- **Webhook payload walker**: [`src/webhooks/helpers.ts:4`](../../messaging/whatsapp/examples/whatsapp-business-sdk/src/webhooks/helpers.ts#L4) `webhookHandler`. Loops over every entry, change, message, status and error, which several larger libraries skip.
- **Named table of WhatsApp error codes**: [`src/types/error.ts:5`](../../messaging/whatsapp/examples/whatsapp-business-sdk/src/types/error.ts#L5) `ERROR_CODES`. Lets calling code branch on a known code instead of matching text; the error handler wraps axios failures into one class.
- Use it to: typed whatsapp send client in node; whatsapp error codes; register whatsapp phone number by api; whatsapp media upload and download
- Copy with it: `src/utils/restClient.ts`; `src/utils/errorHandler.ts`; `src/webhooks/client.ts`; `src/types`
- Needs: axios; express; form-data
- Change: Raise the hard-coded Graph version, add raw-body signature checking to the webhook, and wait for the file stream to finish in downloadMedia.
- Watch out: Graph v19.0 is hard-coded. The webhook never checks the signature. getHealthStatus ignores its nodeId argument. contacts[0] is read without checking contacts exists. downloadMedia returns before the file is written. No retry.

### pedroslopez/whatsapp-web.js

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/integrations/vendored/whatsapp-web.js/) · [core code](../../messaging/whatsapp/vendored/whatsapp-web.js/) · [upstream](https://github.com/wwebjs/whatsapp-web.js)

Drives WhatsApp Web in Chromium through Puppeteer. It injects scripts into the page and exposes chats, messages and groups as objects, with local or remote session storage.

- **Remote backup of a browser login profile**: [`src/authStrategies/RemoteAuth.js:27`](../../data-and-backend/integrations/vendored/whatsapp-web.js/src/authStrategies/RemoteAuth.js#L27) `RemoteAuth`. Zips only IndexedDB and Local Storage, waits 60 seconds for the profile to settle, backs up on an interval and works with any store offering sessionExists, save, extract and delete.
- **Sticker conversion**: [`src/util/Util.js:152`](../../data-and-backend/integrations/vendored/whatsapp-web.js/src/util/Util.js#L152) `formatToWebpSticker`. Converts image or video to WebP with ffmpeg and writes the pack name and author into EXIF.
- **Page injection and login flow**: [`src/Client.js:114`](../../messaging/whatsapp/vendored/whatsapp-web.js/src/Client.js#L114) `inject`. Can be aborted on navigation, waits for the socket state, limits QR refreshes and also supports pairing codes.
- Use it to: whatsapp automation through chromium; back up browser login session to cloud storage; make whatsapp stickers; qr or pairing code login
- Copy with it: `src/authStrategies/BaseAuthStrategy.js`; `src/util/Puppeteer.js`; `src/util/Injected`
- Needs: puppeteer; fluent-ffmpeg; node-webpmux; mime; node-fetch; archiver, fs-extra and unzipper (optional, for RemoteAuth)
- Change: For another site, keep RemoteAuth and change the profile folders it zips. Catch errors from the interval backup and always pass a clientId.
- Watch out: src/Client.js is missing from the local copy although index.js needs it. Interval backup errors are not caught. The local profile is deleted before the remote one is extracted. It depends on WhatsApp's internal module names, so site updates can break it. The auth timeout throws a plain string.

### evolution-foundation/evolution-api

**Reference only** · `Apache-2.0 + extra conditions` · link only · [upstream](https://github.com/evolution-foundation/evolution-api)

TypeScript WhatsApp gateway that runs many instances and forwards their events to webhooks and other channels, with a reconnect guard around Baileys.

- **Outgoing webhook retry policy**: [`src/api/integrations/event/webhook/webhook.controller.ts:146`](https://github.com/evolution-foundation/evolution-api/blob/43079e426c8e2627d1d0317f07d40e0ca2d1894d/src/api/integrations/event/webhook/webhook.controller.ts#L146) (upstream) `retryWebhookRequest`. Backs off with a cap and jitter, and stops at once on statuses that will never succeed, such as 401, 404 and 422.
- **Reconnect circuit breaker**: [`src/api/integrations/channel/whatsapp/baileys-reconnect.ts:58`](https://github.com/evolution-foundation/evolution-api/blob/43079e426c8e2627d1d0317f07d40e0ca2d1894d/src/api/integrations/channel/whatsapp/baileys-reconnect.ts#L58) (upstream) `ReconnectCircuit`. Counts drops inside a time window, stops trying when there are too many and resets only after a stable period.
- Use it to: whatsapp gateway with many instances; outgoing webhook retry; reconnect circuit breaker
- Needs: Baileys; axios; rxjs
- Change: Learn the policies and write your own version. The licence adds logo and usage-notice conditions.
- Watch out: Webhook retries are held in memory and lost on restart. The message processor completes instead of failing after three attempts, so a failing batch is dropped silently. The webhook payload includes the API key.

### wppconnect-team/wppconnect

**Reference only** · `LGPL-3.0` · link only · [upstream](https://github.com/wppconnect-team/wppconnect)

Automates WhatsApp Web in Chromium. It can pin a WhatsApp Web version by intercepting the page request, and decrypts downloaded media in Node.

- **Version pinning and ready wait**: [`src/controllers/browser.ts:70`](https://github.com/wppconnect-team/wppconnect/blob/8e41b5ff6b4d22fd5c35bf6d3ebf0630da69fd21/src/controllers/browser.ts#L70) (upstream) `setWhatsappVersion`. Serves a chosen page version and blocks the update check, so a site release does not break the bot; waitForWppReady keeps one deadline across page reloads.
- **Media decryption**: [`src/api/helpers/decrypt.ts:57`](https://github.com/wppconnect-team/wppconnect/blob/8e41b5ff6b4d22fd5c35bf6d3ebf0630da69fd21/src/api/helpers/decrypt.ts#L57) (upstream) `magix`. Derives the AES key and IV from the media key with HKDF and can decrypt as a stream.
- Use it to: pin whatsapp web version; decrypt whatsapp media file; whatsapp browser automation
- Needs: puppeteer
- Change: LGPL: use it as a separate dependency rather than copying source.
- Watch out: Media decryption never checks the MAC, so damaged or altered files are not detected. Download progress is stored in a module variable shared by all sessions. Browser code uses fixed XPaths and an old user agent.

### awelist/awesome-whatsapp

**Skip** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/awelist/awesome-whatsapp)

A README of links to WhatsApp tools. It has no code.

- Use it to: list of whatsapp tools
- Watch out: Nothing to copy. No licence was found.

### check-ai/receevi

**Skip** · `Unavailable (gh: Not Found (HTTP 404))` · link only · [upstream](https://github.com/check-ai/receevi)

Could not be read: the upstream repository returns 404 and there is no local copy.

- Use it to: whatsapp shared inbox
- Watch out: Gone or private upstream, so nothing was verified.

---
[← WhatsApp Business & Cloud API](./README.md) · [All best parts](../../BEST-PARTS.md)
