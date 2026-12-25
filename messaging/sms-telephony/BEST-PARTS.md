# Best Parts: SMS & Voice Telephony

What to reuse from each project, found by reading its code. 11 projects: 1 reuse as is, 6 adapt, 2 reference only, 2 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Verify Twilio webhooks | **twilio/twilio-python** [`twilio/request_validator.py:92`](../../messaging/sms-telephony/vendored/twilio-python/twilio/request_validator.py#L92) | The code is local and covers ports, form data and JSON bodies | twilio-node for Node, where the validator is upstream only |
| Send push to many mobile devices | **firebase/firebase-admin-node** [`src/messaging/messaging.ts:162`](../../messaging/sms-telephony/vendored/firebase-admin-node/src/messaging/messaging.ts#L162) | 500 messages per call with a result for each, and clear codes for dead tokens | OneSignal if you already pay for it |
| Send browser push notifications | **web-push-libs/web-push** [`src/web-push-lib.js:16`](https://github.com/web-push-libs/web-push/blob/5cecd530ab2a0fc1ac45210232392c8c6877b01f/src/web-push-lib.js#L16) (upstream) | Does encryption and VAPID; install it as a package | Add ntfy's subscription clean-up ideas, since web-push does not remove dead subscriptions |
| Digest and throttle notifications | **novuhq/novu** [`libs/application-generic/src/services/throttle/redis-throttle.service.ts:7`](../../messaging/sms-telephony/vendored/novu/libs/application-generic/src/services/throttle/redis-throttle.service.ts#L7) | Atomic per-user throttle that is safe for retried jobs, next to a digest design | Use ntfy's BatchingQueue for simple in-process batching in Go |
| Run your own SMS gateway to carriers | **jookies/jasmin** [`jasmin/managers/listeners.py:29`](../../messaging/sms-telephony/vendored/jasmin/jasmin/managers/listeners.py#L29) | Only SMPP gateway here, with carrier throttling, retries and receipts | Use a Twilio or Vonage SDK unless you have direct carrier contracts |

## Every project

### twilio/twilio-python

**Reuse as is** · `MIT` · [local copy](../../messaging/sms-telephony/vendored/twilio-python/) · [upstream](https://github.com/twilio/twilio-python)

Twilio's Python SDK. The validator, HTTP client and paging code are local.

- **Webhook validator**: [`twilio/request_validator.py:92`](../../messaging/sms-telephony/vendored/twilio-python/twilio/request_validator.py#L92) `RequestValidator`. Tries the URL with and without the port, reads Flask and Django form objects, checks JSON body hashes and supports SHA1 and SHA256
- **HTTP client**: [`twilio/http/http_client.py:15`](../../messaging/sms-telephony/vendored/twilio-python/twilio/http/http_client.py#L15) `TwilioHttpClient`. Pooled session with optional retries and proxy
- Use it to: verify Twilio webhook in Python; send SMS or WhatsApp from Python; validate webhook in Flask or Django
- Needs: requests; PyJWT; aiohttp
- Change: Install the package, or lift the validator file alone. Swap its compare function for hmac.compare_digest.
- Watch out: The compare function is a hand-written loop. Port removal breaks URLs with user info or IPv6 hosts. Some generated REST modules and the jwt client and validation modules are missing locally.

### binwiederhier/ntfy

**Adapt** · `Apache-2.0` · [local copy](../../messaging/sms-telephony/vendored/ntfy/) · [upstream](https://github.com/binwiederhier/ntfy)

Go notification server with publish and subscribe over HTTP. Only the client and tools are local; the server is upstream.

- **Web push delivery and clean-up**: [`server/server_webpush.go:238`](../../messaging/sms-telephony/vendored/ntfy/server/server_webpush.go#L238) `sendWebPushNotification`. Allows only known push hosts, rechecks read access at send time and removes dead subscriptions
- **Batching queue**: [`util/batching_queue.go:26`](../../messaging/sms-telephony/vendored/ntfy/util/batching_queue.go#L26) `BatchingQueue`. Generic queue that flushes on size or timeout
- **Go client**: [`client/client.go:34`](../../messaging/sms-telephony/vendored/ntfy/client/client.go#L34) `Client`. Local publish, poll and streaming subscribe client that reconnects
- Use it to: self-hosted push notifications; manage web push subscriptions; batch database writes in Go
- Needs: Go
- Change: The batching queue lifts out most easily. Run the server as a service for the rest.
- Watch out: Subscriptions are also removed on push service 5xx errors, so an outage can delete good ones. The client waits a fixed 10 seconds to reconnect and its own TODO says messages may be lost. It imports util and log packages that are missing locally.

### firebase/firebase-admin-node

**Adapt** · `Apache-2.0` · [local copy](../../messaging/sms-telephony/vendored/firebase-admin-node/) · [upstream](https://github.com/firebase/firebase-admin-node)

Google's server SDK. The messaging code and shared HTTP utilities are local.

- **Bulk push**: [`src/messaging/messaging.ts:162`](../../messaging/sms-telephony/vendored/firebase-admin-node/src/messaging/messaging.ts#L162) `sendEach`. Up to 500 messages over one HTTP/2 session, with an ordered result per message so one failure does not hide the rest
- **HTTP client with retry**: [`src/utils/api-request.ts:298`](../../messaging/sms-telephony/vendored/firebase-admin-node/src/utils/api-request.ts#L298) `RequestClient`. Retries 503 up to 4 times by default, reads Retry-After as seconds or a date, and caps the wait
- **FCM error mapping**: [`src/messaging/messaging-errors-internal.ts:29`](../../messaging/sms-telephony/vendored/firebase-admin-node/src/messaging/messaging-errors-internal.ts#L29) `createFirebaseError`. Turns server errors into stable codes, including the one for unregistered tokens
- Use it to: send push to many devices with FCM; remove dead FCM tokens; HTTP client with retry and Retry-After
- Copy with it: `src/utils`; `src/app`
- Needs: firebase-admin; Google service account
- Change: Install firebase-admin. Split lists into groups of 500 and delete tokens reported as not registered.
- Watch out: The first retry has no delay and there is no jitter. By default only 503 is retried among HTTP statuses, not 429.

### jookies/jasmin

**Adapt** · `Apache-2.0` · [local copy](../../messaging/sms-telephony/vendored/jasmin/) · [upstream](https://github.com/jookies/jasmin)

Twisted SMS gateway using RabbitMQ and Redis. Queue consumers, routing and receipts are local; the SMPP protocol and HTTP endpoints are missing.

- **Outbound SMS consumer**: [`jasmin/managers/listeners.py:29`](../../messaging/sms-telephony/vendored/jasmin/jasmin/managers/listeners.py#L29) `SMPPClientSMListener`. Throttles to the carrier rate, drops expired messages, requeues with a delay when the link is down and retries per carrier error code
- **Routing table**: [`jasmin/routing/RoutingTables.py:15`](../../messaging/sms-telephony/vendored/jasmin/jasmin/routing/RoutingTables.py#L15) `RoutingTable`. Ordered routes, first match wins, with a required type for the default route
- **Delivery receipt lookup**: [`jasmin/managers/dlr.py:31`](../../messaging/sms-telephony/vendored/jasmin/jasmin/managers/dlr.py#L31) `DLRLookup`. Matches carrier receipts to sent messages through Redis and retries when the receipt comes first
- Use it to: SMS gateway over SMPP; route SMS between carriers; delivery receipts for SMS
- Copy with it: `jasmin/routing/Routes.py`
- Needs: Twisted; RabbitMQ; Redis
- Change: Run it as a service. The routing table is the easiest part to lift; the consumers are tied to Twisted and the SMPP factory.
- Watch out: Queue messages are unpickled, so anyone who can write to RabbitMQ can run code. Retry counts live in memory and reset on restart. The SMPP server writes failed login passwords to the debug log.

### novuhq/novu

**Adapt** · `MIT` · [local copy](../../messaging/sms-telephony/vendored/novu/) · [upstream](https://github.com/novuhq/novu)

NestJS notification platform. The local copy is docs, playground and config; the workers and shared services are upstream.

- **Digest merge**: [`apps/worker/src/app/workflow/usecases/add-job/merge-or-create-digest.usecase.ts:28`](../../messaging/sms-telephony/vendored/novu/apps/worker/src/app/workflow/usecases/add-job/merge-or-create-digest.usecase.ts#L28) `MergeOrCreateDigest`. The first event becomes the digest and later ones merge into it with their child steps; backoff mode sends the first alone and digests only what follows
- **Atomic throttle**: [`libs/application-generic/src/services/throttle/redis-throttle.service.ts:7`](../../messaging/sms-telephony/vendored/novu/libs/application-generic/src/services/throttle/redis-throttle.service.ts#L7) `RedisThrottleService`. A Lua script reserves a slot per user and step, and a retried job does not use a second slot
- Use it to: digest notifications into one message; throttle notifications per user; multi-channel notification workflows
- Needs: NestJS; MongoDB; Redis
- Change: Lift the Lua throttle with ioredis; remove the provider services. Treat the digest as a design, since its queries live in the job repository.
- Watch out: Whether two simultaneous first events can both start a digest depends on repository code that was not read. The local copy cannot run any of this.

### twilio/twilio-node

**Adapt** · `MIT` · [local copy](../../messaging/sms-telephony/examples/twilio-examples/) · [core code](../../messaging/sms-telephony/vendored/twilio-node/) · [upstream](https://github.com/twilio/twilio-node)

Twilio's Node SDK. The local copy has only ten example files; webhook validation and the client are upstream.

- **Webhook validation**: [`src/webhooks/webhooks.ts:288`](../../messaging/sms-telephony/vendored/twilio-node/src/webhooks/webhooks.ts#L288) `validateRequest`. Tries the URL with and without the port and with legacy query encoding, supports SHA1 and SHA256, compares in constant time
- **JSON body validation**: [`src/webhooks/webhooks.ts:394`](../../messaging/sms-telephony/vendored/twilio-node/src/webhooks/webhooks.ts#L394) `validateRequestWithBody`. Also checks the bodySHA256 value for JSON webhooks
- **SMS reply example**: [`examples/express.js:3`](../../messaging/sms-telephony/examples/twilio-examples/examples/express.js#L3) `MessagingResponse`. Local example of a TwiML reply; needs a fix, see risks
- Use it to: verify Twilio webhook in Node; reply to an SMS; Twilio API client
- Needs: twilio
- Change: Install twilio and use its validators. Behind a proxy, rebuild the public URL before validating.
- Watch out: examples/express.js parses only JSON although Twilio posts SMS webhooks as form data, so the message body would be empty. Examples import ../lib, which is not here.

### Vonage/vonage-node-sdk

**Adapt** · `Apache-2.0` · [local copy](../../messaging/sms-telephony/vendored/vonage-node-sdk/) · [upstream](https://github.com/Vonage/vonage-node-sdk)

Vonage's Node SDK, split into packages. The auth package builds every login style the APIs need.

- **Request signing**: [`packages/auth/lib/auth.ts:238`](../../messaging/sms-telephony/vendored/vonage-node-sdk/packages/auth/lib/auth.ts#L238) `createSignatureHash`. Sorts parameters, adds a timestamp and supports the md5, sha1, sha256 and sha512 variants
- **JWT check**: [`packages/jwt/lib/verifySignature.ts:6`](../../messaging/sms-telephony/vendored/vonage-node-sdk/packages/jwt/lib/verifySignature.ts#L6) `verifySignature`. Small check of a webhook token against your signature secret
- Use it to: sign Vonage SMS requests; verify Vonage webhook JWT
- Needs: jsonwebtoken
- Change: Install the @vonage packages rather than copying.
- Watch out: The JWT check allows HS256 and RS256 together, so never give it a public key. It returns only true or false and does not compare the payload hash with the body.

### OneSignal/onesignal-node-api

**Reference only** · `Modified MIT (OneSignal use only)` · link only · [upstream](https://github.com/OneSignal/onesignal-node-api)

Mostly generated OneSignal client, plus a hand-written helper file for safe sending.

- **Retry with one idempotency key**: [`helpers.ts:42`](https://github.com/OneSignal/onesignal-node-api/blob/4f5e4cd23498ddb94d8933df83155e7ca071cf76/helpers.ts#L42) (upstream) `createNotificationWithRetry`. Keeps the same key across retries of 429, 503 and network errors, honours Retry-After and detects a replayed answer
- **Real send check**: [`helpers.ts:150`](https://github.com/OneSignal/onesignal-node-api/blob/4f5e4cd23498ddb94d8933df83155e7ca071cf76/helpers.ts#L150) (upstream) `isMessageSent`. Treats a 200 answer with an empty ID as not sent
- Use it to: retry notifications without duplicates; send push with OneSignal
- Needs: OneSignal account
- Change: The licence allows use only with OneSignal services, so do not copy the code elsewhere.
- Watch out: Retry-After is read only as seconds, not as a date.

### web-push-libs/web-push

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/web-push-libs/web-push)

Node library that encrypts a payload for a browser subscription and signs the request with VAPID.

- **Request builder and sender**: [`src/web-push-lib.js:16`](https://github.com/web-push-libs/web-push/blob/5cecd530ab2a0fc1ac45210232392c8c6877b01f/src/web-push-lib.js#L16) (upstream) `WebPushLib`. Builds headers for both encodings, checks TTL, urgency and topic, and can return the request without sending it
- **Payload encryption**: [`src/encryption-helper.js:4`](https://github.com/web-push-libs/web-push/blob/5cecd530ab2a0fc1ac45210232392c8c6877b01f/src/encryption-helper.js#L4) (upstream) `encrypt`. Checks the browser key and secret lengths before encrypting
- Use it to: send browser push notifications; encrypt web push payload; VAPID headers
- Needs: web-push; http_ece
- Change: Install the package. MPL applies to its files, so do not paste them into your code.
- Watch out: No retry, and it does not remove dead subscriptions: delete them yourself when the push service answers 404 or 410.

### gupshup/gupshup-node

**Skip** · `Unavailable (gh: Not Found (HTTP 404))` · link only · [upstream](https://github.com/gupshup/gupshup-node)

Nothing to describe: no code was available to read.

- Use it to: send SMS with Gupshup; Gupshup API client
- Watch out: The recorded lookup returned HTTP 404 and the file lookup finds nothing. Use the provider's own HTTP API documentation.

### Wireload/smsg91-php

**Skip** · `Unavailable (gh: Not Found (HTTP 404))` · link only · [upstream](https://github.com/Wireload/smsg91-php)

Nothing to describe: no code was available to read.

- Use it to: send SMS with MSG91; MSG91 API client
- Watch out: The recorded lookup returned HTTP 404 and the file lookup finds nothing. Use the provider's own HTTP API documentation.

---
[← SMS & Voice Telephony](./README.md) · [All best parts](../../BEST-PARTS.md)
