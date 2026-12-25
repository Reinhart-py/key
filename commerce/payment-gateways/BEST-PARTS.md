# Best Parts: Payment Gateways & Webhook Verification

What to reuse from each project, found by reading its code. 31 projects: 9 reuse as is, 15 adapt, 5 reference only, 2 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Verify Stripe webhooks | **stripe/stripe-python** [`stripe/_webhook.py:122`](../../data-and-backend/integrations/vendored/stripe-python/stripe/_webhook.py#L122) | The real verifier: secret rotation, age limit, constant-time comparison and a clear reason on failure. The sample servers only call it. | On Cloudflare Workers start from stripe-samples/stripe-node-cloudflare-worker-template. In Go, read paymux connectors/stripe/webhook.go, which also rejects test events on live accounts. Avoid the Next.js webhook routes in accept-a-payment and both checkout samples: they accept requests with no signature header. |
| Verify Razorpay webhooks and checkout callbacks | **razorpay/razorpay-node** [`lib/utils/razorpay-utils.js:71`](../../commerce/payment-gateways/vendored/razorpay-node/lib/utils/razorpay-utils.js#L71) | Handles order, subscription and payment-link signatures plus webhooks in one dependency-free file, and refuses empty secrets. | Use razorpay/razorpay-python in Python, decoding the body to text first. Use velixio/paymux in Go; its Razorpay connector also refuses stale subscription events. |
| Process payment events once and in a safe order | **velixio/paymux** [`internal/core/state/state.go:101`](../../commerce/payment-gateways/vendored/paymux/internal/core/state/state.go#L101) | The only project here with real payment state logic: late success, duplicates, mismatched amounts and success after cancel. Pair it with internal/inbound/inbound.go. | If you only fulfil orders from Stripe Checkout, start with stripe-samples/checkout-one-time-payments and add an event-id table. |
| Take a one-time card payment on a hosted page | **stripe-samples/checkout-one-time-payments** [`server/node/server.js:100`](../../commerce/payment-gateways/examples/stripe-samples/checkout-one-time-payments/server/node/server.js#L100) | Smallest full flow, in eight server stacks, with raw-body capture done right. | For a form inside your own page choose stripe-samples/accept-a-payment. For Braintree or PayPal accounts choose braintree/braintree-web. |
| Embed a payment form in a React or Next.js page | **stripe-samples/accept-a-payment** [`payment-element/server/nextjs/components/CheckoutForm.tsx:10`](../../commerce/payment-gateways/examples/stripe-samples/accept-a-payment/payment-element/server/nextjs/components/CheckoutForm.tsx#L10) | Ready component with loading and error states around Stripe's Payment Element. | braintree/braintree-web when you use Braintree or need separate styled card fields. |
| Sell subscriptions with plan changes in your own UI | **stripe-samples/subscription-use-cases** [`fixed-price-subscriptions/server/nextjs/app/api/create-subscription/route.ts:5`](../../commerce/payment-gateways/examples/stripe-samples/subscription-use-cases/fixed-price-subscriptions/server/nextjs/app/api/create-subscription/route.ts#L5) | Covers create, preview, change and cancel with current API fields, and also has metered billing. | stripe-samples/checkout-single-subscription is far less code when Stripe's hosted signup and customer portal are acceptable. |
| Support several payment gateways behind one API | **velixio/paymux** [`pkg/connector/httpclient.go:72`](../../commerce/payment-gateways/vendored/paymux/pkg/connector/httpclient.go#L72) | Has a common connector interface, a safe provider HTTP client and rule-based routing (internal/routing, upstream) already separated from the engine. | With a single gateway, use that gateway's own SDK: stripe/stripe-python, razorpay/razorpay-node or razorpay/razorpay-python. |
| Issue cards and show their details safely | **stripe-samples/issuing** [`issuing-elements/client/html/index.js:19`](../../commerce/payment-gateways/vendored/issuing/issuing-elements/client/html/index.js#L19) | Shows the nonce and ephemeral-key exchange needed to display a card number without handling it. | stripe-samples/push-provisioning-samples to add the issued card to Apple Wallet or Google Pay. |
| Receive and verify Stripe webhooks in Next.js | **stripe/stripe-node** [`examples/webhook-signing/nextjs/app/api/webhooks/route.ts:7`](../../commerce/payment-gateways/examples/stripe-node-samples/examples/webhook-signing/nextjs/app/api/webhooks/route.ts#L7) | Always verifies the raw body and fails if the secret is not set. The Next.js webhooks in stripe-samples/link and stripe-samples/identity accept unsigned events. | Use Adyen/adyen-node-api-library for Adyen events. |
| Verify an HMAC-signed payment webhook outside Stripe | **Adyen/adyen-node-api-library** [`src/utils/hmacValidator.ts:26`](../../commerce/payment-gateways/vendored/adyen-node-api-library/src/utils/hmacValidator.ts#L26) | Constant-time comparison and strict key checks; Square's helper compares with ===. | Use square/square-nodejs-sdk for Square's URL-plus-body format, but swap in a constant-time comparison. |
| Retry payment API calls without charging twice | **stripe/stripe-node** [`src/RequestSender.ts:63`](../../commerce/payment-gateways/vendored/stripe-node/src/RequestSender.ts#L63) | Covers connection errors as well as server errors and adds idempotency keys to v1 POSTs. | mollie/mollie-api-node is far smaller to copy but skips network errors and 429; square/square-nodejs-sdk reads rate-limit headers best but ignores idempotency. |
| Fail over to another processor after a decline | **juspay/hyperswitch** [`crates/router/src/core/payments/retry.rs:44`](../../commerce/payment-gateways/vendored/hyperswitch/crates/router/src/core/payments/retry.rs#L44) | The only project here that decides per decline reason whether another processor is worth trying. | With a single processor, use the retry code in stripe/stripe-node instead. |
| Build a card payment form in React | **stripe/react-stripe-js** [`src/components/Elements.tsx:77`](../../commerce/payment-gateways/vendored/react-stripe-js/src/components/Elements.tsx#L77) | Maintained package that handles StrictMode, server rendering and cleanup. | Copy the form layout from stripe-samples/link; use paypal/paypal-js for PayPal buttons. |
| Load a payment provider's script in the browser | **paypal/paypal-js** [`packages/paypal-js/src/v6/load-script-with-retry.ts:103`](../../commerce/payment-gateways/vendored/paypal-js/packages/paypal-js/src/v6/load-script-with-retry.ts#L103) | Has delayed retries, a timeout and recovery of slow scripts, which the Stripe loader lacks. | Use stripe/stripe-js for Stripe itself or when a shorter loader is enough. |
| Let an AI agent pay bills without paying twice | **stripe-samples/agents** [`invoice-payer/src/agent.ts:19`](../../commerce/payment-gateways/examples/stripe-samples/agents/invoice-payer/src/agent.ts#L19) | Saves its state before acting and sends failures to a person instead of retrying. | Use stripe-samples/machine-payments to charge agents for your API, or stripe-samples/webmcp to see an agent pay on a checkout page. |

## Every project

### Adyen/adyen-node-api-library

**Reuse as is** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/adyen-node-api-library/) · [upstream](https://github.com/Adyen/adyen-node-api-library)

Adyen's Node client. The hand-written parts verify webhook signatures, encrypt messages to card terminals on the local network, and send HTTPS requests; the API services are generated.

- **Webhook signature check**: [`src/utils/hmacValidator.ts:26`](../../commerce/payment-gateways/vendored/adyen-node-api-library/src/utils/hmacValidator.ts#L26) `HmacValidator`. Covers both schemes: eight joined fields for payment webhooks, raw body for banking and management. Rejects malformed hex keys instead of silently truncating them, and compares in constant time.
- **Terminal message encryption**: [`src/security/nexoCrypto.ts:38`](../../commerce/payment-gateways/vendored/adyen-node-api-library/src/security/nexoCrypto.ts#L38) `NexoCrypto`. AES-256-CBC plus HMAC-SHA256, with one identical error for nonce, padding and HMAC failures so an attacker learns nothing from the message.
- **Local terminal request flow**: [`src/services/terminalLocalAPI.ts:35`](../../commerce/payment-gateways/vendored/adyen-node-api-library/src/services/terminalLocalAPI.ts#L35) `TerminalLocalAPI`. Encrypts, sends and decrypts in one call, and accepts the empty reply an abort request gives.
- **HTTPS client**: [`src/httpClient/httpURLConnectionClient.ts:37`](../../commerce/payment-gateways/vendored/adyen-node-api-library/src/httpClient/httpURLConnectionClient.ts#L37) `HttpURLConnectionClient`. Sends idempotency keys, checks terminal certificates, and follows a single 308 redirect only to Adyen hosts over https.
- Use it to: verify Adyen webhook HMAC; encrypt payment terminal messages; Adyen terminal local API; Adyen API client
- Copy with it: `src/security/nexoDerivedKeyGenerator.ts`; `src/constants/nexoConstants.ts`; `src/helpers/checkServerIdentity.ts`
- Needs: form-data; https-proxy-agent; Node crypto
- Change: Install the npm package for API calls. To lift only the HMAC or terminal crypto, replace the notification and terminal model imports with your own types.
- Watch out: Deprecated validateBankingHMAC has misleading parameter names (the one called hmacKey is really the signature). certificatePath set to 'unencrypted' turns TLS checks off. No retry on 5xx or timeout. Banking webhook handler does not verify signatures itself. Key derivation is synchronous.

### paypal/paypal-js

**Reuse as is** · `Apache-2.0` · [local copy](../../commerce/payment-gateways/vendored/paypal-js/) · [upstream](https://github.com/paypal/paypal-js)

Loads PayPal's browser SDK and wraps it for React. The v6 loader retries and reuses scripts already on the page; the React parts manage buttons and payment sessions.

- **Script loader with retry and timeout**: [`packages/paypal-js/src/v6/load-script-with-retry.ts:103`](../../commerce/payment-gateways/vendored/paypal-js/packages/paypal-js/src/v6/load-script-with-retry.ts#L103) `loadScriptWithRetry`. Reuses a matching script already loading, retries twice with random short delays and a cache-busting parameter, times out at 60 s, and lets a later call pick up a slow script that still finishes.
- **One-time payment session hook (v6)**: [`packages/react-paypal-js/src/v6/hooks/usePayPalOneTimePaymentSession.ts:54`](../../commerce/payment-gateways/vendored/paypal-js/packages/react-paypal-js/src/v6/hooks/usePayPalOneTimePaymentSession.ts#L54) `usePayPalOneTimePaymentSession`. Creates and destroys the session with the component, resumes when the buyer returns from a redirect or app switch, and does not keep retrying a failed SDK.
- **PayPal buttons component (v5)**: [`packages/react-paypal-js/src/components/PayPalButtons.tsx:175`](../../commerce/payment-gateways/vendored/paypal-js/packages/react-paypal-js/src/components/PayPalButtons.tsx#L175) `PayPalButtons`. Shows fallback children when a method is not eligible, handles disabled state, and ignores render errors after unmount.
- **Stable callbacks for an iframe SDK**: [`packages/react-paypal-js/src/hooks/useProxyProps.ts:9`](../../commerce/payment-gateways/vendored/paypal-js/packages/react-paypal-js/src/hooks/useProxyProps.ts#L9) `useProxyProps`. SDK always calls the latest callback without re-rendering its iframe; useful for any similar widget.
- Use it to: load payment SDK script with retry; PayPal buttons in React; PayPal v6 checkout session hook; resume payment after app switch
- Copy with it: `packages/paypal-js/src/v6/dom.ts`; `packages/paypal-js/src/v6/constants.ts`; `packages/paypal-js/src/v6/index.ts`
- Needs: react (React package only); PayPal hosted script
- Change: Install from npm for PayPal. To load another vendor's script, change the URL, matching rule and window-global check.
- Watch out: v6 loads sandbox unless environment is exactly production, while v5 defaults to production. v5 loader has no retry. useProxyProps does not drop removed props. Local copy lacks the v6 React code and the v5 context the components import.

### razorpay/razorpay-node

**Reuse as is** · `MIT` · [local copy](../../commerce/payment-gateways/examples/razorpay-node/) · [core code](../../commerce/payment-gateways/vendored/razorpay-node/) · [upstream](https://github.com/razorpay/razorpay-node)

Official Node client: an axios instance with key or bearer auth, thin methods per Razorpay resource, and HMAC-SHA256 helpers for webhooks and checkout callbacks.

- **Webhook signature check**: [`lib/utils/razorpay-utils.js:71`](../../commerce/payment-gateways/vendored/razorpay-node/lib/utils/razorpay-utils.js#L71) `validateWebhookSignature`. Refuses an empty secret, including empty buffers, because an empty HMAC key is forgeable; checks lengths first, then compares in constant time.
- **Checkout, subscription and payment-link callback check**: [`lib/utils/razorpay-utils.js:131`](../../commerce/payment-gateways/vendored/razorpay-node/lib/utils/razorpay-utils.js#L131) `validatePaymentVerification`. Builds the signed text in the right order for each case: order then payment, but payment then subscription, and four fields for payment links. Easy to get wrong by hand.
- **Partner OAuth token client**: [`lib/oAuthTokenClient.js:5`](../../commerce/payment-gateways/vendored/razorpay-node/lib/oAuthTokenClient.js#L5) `OAuthTokenClient`. Validates parameters, then builds the authorize URL and exchanges, refreshes and revokes tokens on Razorpay's auth host.
- Use it to: verify Razorpay webhook signature in Node; verify Razorpay checkout payment signature; create Razorpay orders and subscriptions; Razorpay partner OAuth
- Copy with it: `lib/utils/razorpay-utils.js`
- Needs: axios; Node crypto
- Change: Install the razorpay package for the API. The two verify functions need only Node's crypto and can be copied alone. Pass the raw request body, not re-serialised JSON.
- Watch out: No timeout and no retries are set on requests. normalizeError reads err.response.status, so a network failure with no response throws a TypeError that hides the real error. Webhook checking has no age or replay check, so store event ids yourself. generateAuthUrl returns an errors object instead of throwing, and leaves redirect_uri unencoded.

### razorpay/razorpay-python

**Reuse as is** · `MIT` · [local copy](../../commerce/payment-gateways/examples/razorpay-python/) · [core code](../../commerce/payment-gateways/vendored/razorpay-python/) · [upstream](https://github.com/razorpay/razorpay-python)

Official Python client over a requests session, with one class per Razorpay resource, typed errors, optional retries and HMAC-SHA256 signature helpers.

- **Signature helpers**: [`razorpay/utility/utility.py:79`](../../commerce/payment-gateways/vendored/razorpay-python/razorpay/utility/utility.py#L79) `verify_signature`. Rejects a missing or empty secret before turning it into text, so None can never become the forgeable key 'None', then compares in constant time and raises on mismatch.
- **Payment-link callback check**: [`razorpay/utility/utility.py:24`](../../commerce/payment-gateways/vendored/razorpay-python/razorpay/utility/utility.py#L24) `verify_payment_link_signature`. Requires all five fields and raises when one is absent, and always takes the key from the client rather than from the callback data an attacker controls.
- **Client with optional backoff**: [`razorpay/client.py:35`](../../commerce/payment-gateways/vendored/razorpay-python/razorpay/client.py#L35) `Client`. Maps Razorpay error codes to exceptions and, once enable_retry is called, backs off exponentially with jitter up to a cap on connection errors and timeouts.
- Use it to: verify Razorpay webhook signature in Python; verify Razorpay payment signature; call Razorpay API from Python
- Copy with it: `razorpay/errors.py`
- Needs: requests
- Change: Install the razorpay package. Decode the webhook body to text before calling verify_webhook_signature.
- Watch out: verify_webhook_signature calls bytes(body, 'utf-8'), so passing raw bytes, as Flask's request.data or Django's request.body give you, raises TypeError. No default request timeout is set. Turning on retries also repeats POSTs after a timeout, with no idempotency key added, so a create call may run twice; 429 and 5xx answers are not retried. Retry messages are printed to stdout. A non-JSON error page fails in response.json(). A 204 returns the string '{}'.
- README says otherwise: The README says enable_retry covers failed API calls; the code retries only connection errors and timeouts, not error responses.

### stripe-samples/stripe-node-cloudflare-worker-template

**Reuse as is** · `MIT` · [local copy](../../commerce/payment-gateways/examples/stripe-samples/cloudflare-worker-template/) · [upstream](https://github.com/stripe-samples/stripe-node-cloudflare-worker-template)

A one-file Hono worker that builds a Stripe client per request from environment bindings, redirects to Checkout and verifies webhooks asynchronously.

- **Edge webhook handler**: [`src/index.js:82`](../../commerce/payment-gateways/examples/stripe-samples/cloudflare-worker-template/src/index.js#L82) `constructEventAsync`. Uses the async verifier, which suits runtimes with only Web Crypto, on the unparsed body, and rejects a request with no signature header before doing any work.
- Use it to: Stripe webhook in Cloudflare Worker; verify Stripe signature in edge runtime; Stripe with Hono
- Copy with it: `package.json`; `wrangler.toml`
- Needs: hono; stripe; wrangler
- Change: Delete the demo GET / route, set STRIPE_API_KEY and STRIPE_WEBHOOK_SECRET as Wrangler secrets, and handle your own event types.
- Watch out: Handler errors are caught by the same block as signature errors, so a failure in your code would be reported to Stripe as a bad signature with 400. GET / creates a real Checkout Session on every visit. Only payment_intent.created is handled, by logging. package.json still has template placeholders and a main path that does not match the source.

### stripe/react-stripe-js

**Reuse as is** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/react-stripe-js/) · [upstream](https://github.com/stripe/react-stripe-js)

Official React wrapper for Stripe Elements. One factory turns each Stripe widget into a component that mounts, updates and cleans up with React.

- **Factory that wraps a widget as a component**: [`src/components/createElementComponent.tsx:45`](../../commerce/payment-gateways/vendored/react-stripe-js/src/components/createElementComponent.tsx#L45) `createElementComponent`. Handles StrictMode double mounting, sends only changed options, swaps event handlers without remounting, renders a placeholder on the server and destroys on unmount.
- **Elements provider**: [`src/components/Elements.tsx:77`](../../commerce/payment-gateways/vendored/react-stripe-js/src/components/Elements.tsx#L77) `Elements`. Accepts Stripe as null, a promise or an instance, creates one elements object under StrictMode, and warns when a fixed prop is changed.
- **Embedded checkout provider**: [`src/components/EmbeddedCheckoutProvider.tsx:73`](../../commerce/payment-gateways/vendored/react-stripe-js/src/components/EmbeddedCheckoutProvider.tsx#L73) `EmbeddedCheckoutProvider`. Loads Stripe's embedded checkout and shares it with the component that mounts it.
- **Event listener hook**: [`src/utils/useAttachEvent.ts:4`](../../commerce/payment-gateways/vendored/react-stripe-js/src/utils/useAttachEvent.ts#L4) `useAttachEvent`. Keeps the latest callback in a ref, so inline handlers do not add and remove listeners on every render.
- Use it to: Stripe card form in React; Payment Element React component; embedded Stripe checkout in React; wrap a third-party widget in React
- Copy with it: `src/utils/extractAllowedOptionsUpdates.ts`; `src/utils/usePrevious.ts`; `src/utils/isEqual.ts`; `src/utils/guards.ts`
- Needs: prop-types; react 16.8 to 19; @stripe/stripe-js 10
- Change: Install from npm for Stripe. Copy the factory pattern only when wrapping another vendor's widget.
- Watch out: EmbeddedCheckoutProvider: unmounting while it is still loading appears to leave the instance undestroyed, and a failed init is not handled. The checkout elements provider and pricing code were not read.

### stripe/stripe-js

**Reuse as is** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/stripe-js/) · [upstream](https://github.com/stripe/stripe-js)

Small loader that adds Stripe's hosted script to the page once and returns a promise for the Stripe object. Also ships the TypeScript types.

- **Load the script once**: [`src/shared.ts:98`](../../commerce/payment-gateways/vendored/stripe-js/src/shared.ts#L98) `loadScript`. Shares one promise between callers, reuses an existing script tag, retries once with a fresh tag, clears the cache on final failure so a later call can try again, and returns null on the server.
- **Loader with no effect on import**: [`src/pure.ts:14`](../../commerce/payment-gateways/vendored/stripe-js/src/pure.ts#L14) `loadStripe`. Nothing loads until you call it, and fraud-signal collection can be switched off before that.
- Use it to: load Stripe.js in browser; load external script once; lazy load Stripe without side effects
- Needs: Stripe hosted script
- Change: Install from npm; import from @stripe/stripe-js/pure if the script should not load on every page.
- Watch out: The default entry adds the script as soon as it is imported. No load timeout, and the retry is immediate. Release name is hard-coded and the version is filled in at build time, so do not copy src as is.

### stripe/stripe-node

**Reuse as is** · `MIT` · [local copy](../../commerce/payment-gateways/examples/stripe-node-samples/) · [core code](../../commerce/payment-gateways/vendored/stripe-node/) · [upstream](https://github.com/stripe/stripe-node)

Official Stripe server library. Beyond the API methods it verifies webhooks, retries requests with automatic idempotency keys, and dispatches v2 event notifications to handlers.

- **Webhook signature check**: [`src/Webhooks.ts:74`](../../commerce/payment-gateways/vendored/stripe-node/src/Webhooks.ts#L74) `verifyHeaderAsync`. Accepts several signatures for secret rotation, compares in constant time, rejects events older than 5 minutes, and explains common mistakes such as an already parsed body. Async version works with Web Crypto.
- **Request sender with safe retries**: [`src/RequestSender.ts:63`](../../commerce/payment-gateways/vendored/stripe-node/src/RequestSender.ts#L63) `RequestSender`. Follows Stripe's should-retry header, retries 409, 5xx and connection errors with jitter, and adds an idempotency key to v1 POSTs.
- **Next.js webhook route**: [`examples/webhook-signing/nextjs/app/api/webhooks/route.ts:7`](../../commerce/payment-gateways/examples/stripe-node-samples/examples/webhook-signing/nextjs/app/api/webhooks/route.ts#L7) `POST`. Reads the raw text body, fails if the secret is not set, and returns 400 for a bad signature but 500 when the handler fails.
- **Event dispatcher**: [`src/StripeEventNotificationHandler.ts:616`](../../commerce/payment-gateways/vendored/stripe-node/src/StripeEventNotificationHandler.ts#L616) `StripeEventNotificationHandler`. Verifies then routes v2 events by type, needs a fallback for unknown types, blocks late registration, and has a hook for skipping duplicates.
- Use it to: verify Stripe webhook signature; Stripe webhook in Next.js; retry payment API safely; route webhook events to handlers
- Copy with it: `src/crypto/CryptoProvider.ts`; `src/crypto/NodeCryptoProvider.ts`; `src/crypto/SubtleCryptoProvider.ts`
- Needs: Node or a runtime with Web Crypto
- Change: Install from npm and copy the webhook route. Store handled event ids in a database.
- Watch out: 429 is not retried unless Stripe's header says so. Signature check does not reject timestamps in the future. The dedupe example keeps ids in memory and marks them before processing, so a failed event is lost, and its Express routes never send a response. Local copy holds only examples.

### stripe/stripe-python

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/stripe-python/) · [upstream](https://github.com/stripe/stripe-python)

Official Stripe SDK for Python: mostly generated resource classes over a shared request layer that adds idempotency keys and retries, plus webhook verification for normal and thin events.

- **Webhook signature verification**: [`stripe/_webhook.py:122`](../../data-and-backend/integrations/vendored/stripe-python/stripe/_webhook.py#L122) `WebhookSignature`. Accepts bytes or text, tries every v1 signature so secret rotation works, compares in constant time and rejects old timestamps. On failure it can tell you whether the secret is wrong or the body was altered. generate_signature_header makes signed test payloads.
- **Retry policy**: [`stripe/_http_client.py:128`](../../data-and-backend/integrations/vendored/stripe-python/stripe/_http_client.py#L128) `_should_retry`. Obeys Stripe-Should-Retry first, then retries 409, 5xx and connection errors with capped, jittered backoff, in both sync and async paths.
- **Automatic idempotency keys**: [`stripe/_api_requestor.py:706`](../../data-and-backend/integrations/vendored/stripe-python/stripe/_api_requestor.py#L706) `request_headers`. Adds an Idempotency-Key to every POST, and v2 DELETE, that lacks one, before the retry loop starts, so retries cannot double-charge.
- Use it to: verify Stripe webhook signature in Python; Stripe API client with retries; handle Stripe thin events; unwrap Stripe events from EventBridge
- Copy with it: `stripe/_error.py`; `stripe/_util.py`
- Needs: requests (httpx or aiohttp for async)
- Change: Install the stripe package; do not vendor it. To reuse the ideas elsewhere, port _should_retry and the backoff function, which are short.
- Watch out: The local copy has examples and a few generated folders but not the core modules, so it cannot be imported. The timestamp check only rejects old events, not ones dated in the future. construct_event_without_verification trusts its input; use it only after your own check or for a cloud event bus.

### braintree/braintree-web

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/braintree-web/) · [upstream](https://github.com/braintree/braintree-web)

Braintree's browser SDK. Each card field is its own iframe talking over a message bus; the frames share one form model, tokenize through Braintree's GraphQL API and return only a nonce to the merchant page.

- **Card form model shared by the iframes**: [`src/hosted-fields/internal/models/credit-card-form.js:25`](../../commerce/payment-gateways/vendored/braintree-web/src/hosted-fields/internal/models/credit-card-form.js#L25) `CreditCardForm`. Separates valid from potentially valid while typing, narrows CVV length by possible card brand, rejects unsupported brands, re-checks month and year together, and emits the BIN only when it first becomes long enough or changes.
- **Autofill across separate iframes**: [`src/hosted-fields/internal/index.js:152`](../../commerce/payment-gateways/vendored/braintree-web/src/hosted-fields/internal/index.js#L152) `createInputsForAutofill`. Adds hidden inputs to each frame so the browser fills all card fields at once, polls and forwards the values, pads month and expands two-digit years, and works round iOS Chrome and 1Password behaviour.
- **Mobile keyboard focus between iframes**: [`src/hosted-fields/shared/focus-intercept.js:6`](../../commerce/payment-gateways/vendored/braintree-web/src/hosted-fields/shared/focus-intercept.js#L6) `focusIntercept`. Places invisible inputs around each frame so Next/Previous on soft keyboards and Tab in Firefox move between iframes.
- **3D Secure verification flow**: [`src/three-d-secure/external/frameworks/base.js:86`](https://github.com/braintree/braintree-web/blob/9672fcf9dcd6100b74ca863e8691bb7bfc019dc6/src/three-d-secure/external/frameworks/base.js#L86) (upstream) `initializeChallengeWithLookupResponse`. Blocks a second verification while one is running, presents a challenge only when the lookup returns an ACS URL, maps 404 and 422 to distinct errors, and supports lookups done on the server.
- Use it to: card fields in iframes; validate card number and expiry as user types; handle browser autofill in split card fields; 3D Secure challenge flow; Braintree checkout in the browser
- Copy with it: `src/hosted-fields`; `src/lib`; `src/client`
- Needs: @braintree/* helper packages; framebus; credit-card-type; card-validator (the validator used by the form model); a Braintree account
- Change: To take Braintree payments, install the braintree-web package rather than copying source: the iframes must be served from Braintree's asset host. Copy the form model or autofill code only for your own hosted-field product, replacing window.bus and the analytics calls.
- Watch out: Version is 4.0.0-alpha.0, not a stable release. The local copy lacks the hosted-fields parent-page code, the form model and all 3D Secure logic, so it does not build. Several files are marked ts-nocheck. The request layer retries once on any network error, including POST.

### juspay/hyperswitch

**Adapt** · `Apache-2.0` · [local copy](../../commerce/payment-gateways/vendored/hyperswitch/) · [upstream](https://github.com/juspay/hyperswitch)

Rust payment orchestrator. After a decline it looks up what the error means and decides whether to retry on another processor; background workflows poll pending payments and resend merchant webhooks.

- **Failover to another processor after a decline**: [`crates/router/src/core/payments/retry.rs:44`](../../commerce/payment-gateways/vendored/hyperswitch/crates/router/src/core/payments/retry.rs#L44) `do_gsm_actions`. Looks up the decline by connector, flow, error code, issuer code and card network; can step up to 3DS on the same connector first; stops when retries or connectors run out; no retry is the default for unknown errors.
- **Merchant webhook retry workflow**: [`crates/router/src/workflows/outgoing_webhook_retry.rs:40`](../../commerce/payment-gateways/vendored/hyperswitch/crates/router/src/workflows/outgoing_webhook_retry.rs#L40) `OutgoingWebhookRetryWorkflow`. Records each retry as a new event linked to the first attempt, and has a status for payloads that went stale because the payment changed. Default schedule is 60 s, then 5 tries 300 s apart, configurable.
- **Pending payment polling**: [`crates/router/src/workflows/payment_sync.rs:32`](../../commerce/payment-gateways/vendored/hyperswitch/crates/router/src/workflows/payment_sync.rs#L32) `PaymentsSyncWorkflow`. Polls until a final state. After the last try, a payment that never got a connector transaction id is marked failed and the merchant is notified.
- **Routing rule interpreter**: [`crates/euclid/src/backend/interpreter.rs:10`](../../commerce/payment-gateways/vendored/hyperswitch/crates/euclid/src/backend/interpreter.rs#L10) `InterpreterBackend`. Small and nearly standalone: ordered rules with AND/OR, nested conditions, number and enum comparisons, a default fallback, and an error on type mismatch.
- Use it to: retry declined payment on another gateway; smart payment routing rules; outgoing merchant webhook retries; poll pending payment status
- Copy with it: `crates/euclid/src/frontend/ast/parser.rs`; `crates/scheduler/src/utils.rs`
- Needs: Rust; Postgres (diesel); Redis; error_stack; nom (rule parser)
- Change: Port the decision logic instead of copying: replace SessionState, storage and domain types with your own, and fill your own table mapping gateway errors to retry decisions.
- Watch out: Payment code is tightly bound to shared state and domain types. The webhook workflow has a TODO about missing request state. Local copy has only the workflows, not connectors, routing or payment core.
- README says otherwise: README says each module is independent; the retry and webhook code read depends on shared session, storage and domain types. The euclid rule interpreter is the exception.

### mollie/mollie-api-node

**Adapt** · `BSD-3-Clause` · [local copy](../../commerce/payment-gateways/vendored/mollie-api-node/) · [upstream](https://github.com/mollie/mollie-api-node)

Mollie's Node client. Requests go through a small retry wrapper that adds an idempotency key, and lists are read as lazy iterators that guess how many items the caller needs.

- **Retry wrapper around fetch**: [`src/communication/makeRetrying.ts:69`](../../commerce/payment-gateways/vendored/mollie-api-node/src/communication/makeRetrying.ts#L69) `retryingFetch`. Tiny and easy to lift. Gives POST and DELETE one random idempotency key and reuses it on every try, so a repeat cannot create a second payment. Honours Retry-After in seconds.
- **Client with lazy pagination**: [`src/communication/NetworkClient.ts:118`](../../commerce/payment-gateways/vendored/mollie-api-node/src/communication/NetworkClient.ts#L118) `NetworkClient`. Picks page size from expected demand (up to 250) and slows down long listings to 5,000 values a minute.
- **Iterator that estimates demand**: [`src/plumbing/iteration/DemandingIterator.ts:33`](../../commerce/payment-gateways/vendored/mollie-api-node/src/plumbing/iteration/DemandingIterator.ts#L33) `DemandingIterator`. Works out from take, drop and filter calls how many values are needed, so take(5) does not fetch a full page.
- Use it to: retry API calls with idempotency key; lazy cursor pagination; throttle paginated API reads; Mollie payments in Node
- Copy with it: `src/plumbing/Throttler.ts`; `src/plumbing/iteration/HelpfulIterator.ts`; `src/plumbing/iteration/LazyIterator.ts`
- Needs: node-fetch 2; ruply
- Change: Add retries for network errors and 429, jitter, and a request timeout before using the retry wrapper elsewhere.
- Watch out: Only 5xx is retried, 3 tries in total: rejected fetches (network errors) and 429 are not. PATCH is retried without a key. No request timeout set. Iterator guesses wrong if consumed twice. No webhook signature helper found; the example re-fetches the payment by id.

### square/square-nodejs-sdk

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/square-nodejs-sdk/) · [upstream](https://github.com/square/square-nodejs-sdk)

Square's Node SDK. Most is generated; the useful hand-readable parts are a webhook check, a polling helper for slow reports, and a shared fetch layer with retries and log redaction.

- **Fetch retry loop**: [`src/core/fetcher/requestWithRetries.ts:51`](../../commerce/payment-gateways/vendored/square-nodejs-sdk/src/core/fetcher/requestWithRetries.ts#L51) `requestWithRetries`. Reads Retry-After as seconds or a date, then X-RateLimit-Reset, else backs off; adds jitter and caps waits at 60 s.
- **Polling for slow reports**: [`src/wrapper/ReportingHelper.ts:36`](../../commerce/payment-gateways/vendored/square-nodejs-sdk/src/wrapper/ReportingHelper.ts#L36) `ReportingHelper`. Handles an API that answers 200 with a 'Continue wait' error: up to 20 tries growing from 2 s to 20 s, and the wait can be aborted.
- **Webhook signature check**: [`src/wrapper/WebhooksHelper.ts:7`](../../commerce/payment-gateways/vendored/square-nodejs-sdk/src/wrapper/WebhooksHelper.ts#L7) `WebhooksHelper`. Shows the exact input Square signs: notification URL followed by the raw body.
- **JSON parsing that keeps big integers**: [`src/core/json.ts:74`](../../commerce/payment-gateways/vendored/square-nodejs-sdk/src/core/json.ts#L74) `fromJson`. Integers beyond the safe range become BigInt, so large money values are not rounded.
- Use it to: verify Square webhook signature; retry fetch with rate limit headers; poll slow reporting API; parse JSON with big integers
- Copy with it: `src/core/crypto/createHmacOverride.ts`; `src/errors`
- Needs: form-data; formdata-node; node-fetch; readable-stream
- Change: Swap the webhook string comparison for a constant-time one. Give the retry loop a method or idempotency check before using it for payments.
- Watch out: Webhook comparison is a plain ===. Retry loop ignores whether a request is safe to repeat and does not retry thrown network errors. Report abort signal does not cancel the request in flight. Crypto uses require or window, so ESM or worker builds may find none (not run).

### stripe-samples/accept-a-payment

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/examples/stripe-samples/accept-a-payment/) · [core code](../../commerce/payment-gateways/vendored/accept-a-payment/) · [upstream](https://github.com/stripe-samples/accept-a-payment)

Four ways to take a Stripe payment. Locally you get the Payment Element version in many stacks plus the Node and Python servers of the custom flow; the servers use fixed demo amounts.

- **Payment form component**: [`payment-element/server/nextjs/components/CheckoutForm.tsx:10`](../../commerce/payment-gateways/examples/stripe-samples/accept-a-payment/payment-element/server/nextjs/components/CheckoutForm.tsx#L10) `CheckoutForm`. Blocks submit until Stripe.js has loaded, disables the button while confirming, and shows card and validation messages while hiding internal error text.
- **Elements provider that loads Stripe.js once**: [`payment-element/server/nextjs/components/StripeProvider.tsx:22`](../../commerce/payment-gateways/examples/stripe-samples/accept-a-payment/payment-element/server/nextjs/components/StripeProvider.tsx#L22) `StripeProvider`. Keeps a single loadStripe promise at module level and does not render the form until the client secret arrives.
- **Checkout Session rendered in your own page**: [`elements-with-checkout-sessions/server/node/server.js:74`](../../commerce/payment-gateways/vendored/accept-a-payment/elements-with-checkout-sessions/server/node/server.js#L74) `session-status`. Uses ui_mode elements, the route the README recommends for new work, and has a status endpoint that returns only session and payment status.
- **PaymentIntent options per payment method**: [`custom-payment-flow/server/node/server.js:79`](../../commerce/payment-gateways/examples/stripe-samples/accept-a-payment/custom-payment-flow/server/node/server.js#L79) `create-payment-intent`. Shows the extra parameters needed for Canadian ACSS mandates, Konbini expiry and bank-transfer customers, and how to total an amount with Stripe Tax.
- Use it to: embed Stripe Payment Element in Next.js; create a PaymentIntent on the server; accept local payment methods with Stripe; Apple Pay button with Stripe
- Copy with it: `payment-element/server/nextjs/lib/stripe.ts`; `payment-element/server/nextjs/app/api/create-payment-intent/route.ts`
- Needs: stripe; @stripe/stripe-js; @stripe/react-stripe-js; next or express
- Change: Compute the amount from the order on the server, reuse one PaymentIntent per order, check paymentIntent.status before showing success, and make webhook verification mandatory.
- Watch out: The Next.js success page prints Payment Successful whatever the PaymentIntent status is. The Next.js webhook skips verification when the signature header is missing, even with a secret set. StripeProvider creates a new PaymentIntent on every mount through a GET route and spins for ever if that call fails. The custom-flow server takes currency and payment_method_options straight from the client, and its tax address is hard-coded. The custom-flow browser code uses the old Payment Request button with API version 2020-08-27.
- README says otherwise: The README offers four integrations, but the local copy has only READMEs for the prebuilt page and Elements with Checkout Sessions, the two it recommends.

### stripe-samples/agents

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/examples/stripe-samples/agents/) · [upstream](https://github.com/stripe-samples/agents)

Several Stripe agent demos. The strongest reads invoices from Gmail and pays them through Stripe's MCP server, with one durable agent per email thread so a repeat never pays again.

- **Invoice agent that never replays a payment**: [`invoice-payer/src/agent.ts:19`](../../commerce/payment-gateways/examples/stripe-samples/agents/invoice-payer/src/agent.ts#L19) `InvoicePayer`. Saves 'processing' before any async work, so a restart or duplicate message returns the stored state. Errors go to manual review and are never retried automatically.
- **Durable inbox between Gmail and a queue**: [`invoice-payer/src/inbox.ts:9`](../../commerce/payment-gateways/examples/stripe-samples/agents/invoice-payer/src/inbox.ts#L9) `Inbox`. Stores threads and the poll cursor in SQLite, ignores duplicates, and a late status cannot overwrite a finished result.
- **Safe Gmail reader for agents**: [`invoice-payer/src/gmail.ts:59`](../../commerce/payment-gateways/examples/stripe-samples/agents/invoice-payer/src/gmail.ts#L59) `GmailClient`. Gives attachments local ids so the model never supplies Gmail ids, checks that PDFs are PDFs, and caps file size, text and message count.
- **Transaction totals in code, not by the model**: [`personal-cfo/agent/lib/txn-summary.ts:91`](../../commerce/payment-gateways/examples/stripe-samples/agents/personal-cfo/agent/lib/txn-summary.ts#L91) `summarizeTransactions`. Adds up by currency, period and group, compares periods, and reports data coverage so the model does no arithmetic.
- Use it to: AI agent that pays invoices from email; stop an agent paying twice; durable inbox to queue; summarise transactions for an LLM
- Copy with it: `invoice-payer/src/index.ts`
- Needs: Cloudflare Workers, Durable Objects and Queues; agents; ai; @openrouter/ai-sdk-provider; @modelcontextprotocol packages; zod
- Change: Add an amount limit and an allowed-recipient check in code. Replace Cloudflare storage and queues if you host elsewhere.
- Watch out: Payment rules such as existing recipients only live in the prompt, not in code, and there is no amount cap. A run that crashes stays 'processing' until someone looks. HTML-only emails give an empty body. In refund-specialist the model supplies the purchase time used for the 30-day rule.

### stripe-samples/checkout-one-time-payments

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/examples/stripe-samples/checkout-one-time-payments/) · [upstream](https://github.com/stripe-samples/checkout-one-time-payments)

Creates a payment-mode Checkout Session for one configured Price and a client-sent quantity, redirects with a 303, and reads back the session on the success page. The same routes exist in .NET, Go, Java, Next.js, Node, PHP, Python and Ruby; the Stripe SDK does the hard work.

- **Express server with Checkout Session route and webhook**: [`server/node/server.js:100`](../../commerce/payment-gateways/examples/stripe-samples/checkout-one-time-payments/server/node/server.js#L100) `constructEvent`. Captures the raw body only on /webhook through the express.json verify hook, so signature checking works while other routes still get parsed JSON; passes the {CHECKOUT_SESSION_ID} placeholder in success_url.
- **Next.js route that starts Checkout**: [`server/nextjs/app/api/create-checkout-session/route.ts:4`](../../commerce/payment-gateways/examples/stripe-samples/checkout-one-time-payments/server/nextjs/app/api/create-checkout-session/route.ts#L4) `POST`. Takes a plain HTML form post, defaults a bad quantity to 1, redirects with 303 so the browser follows with GET, and returns 500 on a Stripe error.
- Use it to: one-time payment with Stripe Checkout; redirect to Stripe hosted payment page; keep raw body for Stripe webhook in Express
- Copy with it: `server/nextjs/lib/stripe.ts`
- Needs: stripe; express or next; dotenv
- Change: Replace the console.log in the checkout.session.completed branch with idempotent order fulfilment, take price and quantity limits from your server, and make the webhook secret mandatory.
- Watch out: Webhooks are accepted unverified when STRIPE_WEBHOOK_SECRET is unset. The Next.js webhook is worse: it also skips verification whenever the stripe-signature header is missing, even with a secret set, so forged events pass. The 1-10 quantity limit is only in the browser. The Node create route has no error handling, and /checkout-session returns the whole session to anyone who has the id. Only checkout.session.completed is handled, not the asynchronous success or failure events.

### stripe-samples/checkout-single-subscription

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/examples/stripe-samples/checkout-single-subscription/) · [upstream](https://github.com/stripe-samples/checkout-single-subscription)

Creates a subscription-mode Checkout Session for a chosen Price, then opens the Stripe customer portal by looking the customer up from that session. Implemented in eight server stacks.

- **Customer portal route**: [`server/nextjs/app/api/customer-portal/route.ts:4`](../../commerce/payment-gateways/examples/stripe-samples/checkout-single-subscription/server/nextjs/app/api/customer-portal/route.ts#L4) `POST`. Checks that the session id is present and that the session really has a customer before creating the portal session, then redirects with 303.
- **Express server: subscribe, portal and webhook in one file**: [`server/node/server.js:108`](../../commerce/payment-gateways/examples/stripe-samples/checkout-single-subscription/server/node/server.js#L108) `billingPortal`. Shows the whole hosted flow, with raw-body capture limited to the webhook path and Stripe errors on session creation returned as 400.
- **Terraform for products, prices and webhook endpoint**: [`main.tf`](../../commerce/payment-gateways/examples/stripe-samples/checkout-single-subscription/main.tf). Creates two products, monthly prices with lookup keys and an optional webhook endpoint, so the Stripe account setup is repeatable.
- Use it to: subscription signup with Stripe Checkout; open Stripe customer billing portal; pricing page with two plans
- Copy with it: `server/nextjs/lib/stripe.ts`; `client/index.html`
- Needs: stripe; express or next; dotenv
- Change: Read the customer id from your signed-in user's record instead of from a posted session id, check priceId against an allow-list, and write subscription state from webhooks.
- Watch out: The portal route trusts a posted session id, so anyone holding one can open that customer's billing portal (the Node comment admits this is for demonstration). The Next.js webhook skips verification when the signature header is missing, even with a secret set; the Node and Python servers skip it when no secret is configured. The Python webhook does `return e` on a bad signature, which is not a valid Flask response. No renewal, failure or cancellation events are handled, although main.tf subscribes to those and not to checkout.session.completed, the one event the Node, Next.js and Python servers handle. Terraform prices Basic and Premium the same (1800 cents).

### stripe-samples/crypto-embedded-components-onramp

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/crypto-embedded-components-onramp/) · [upstream](https://github.com/stripe-samples/crypto-embedded-components-onramp)

Express backend plus web and mobile clients for buying crypto through Stripe's headless onramp. The backend creates, quotes and checks out sessions and confirms each one belongs to the caller.

- **Onramp session routes**: [`crypto-onramp/backend/src/routes/onramp.ts:181`](../../commerce/payment-gateways/vendored/crypto-embedded-components-onramp/crypto-onramp/backend/src/routes/onramp.ts#L181) `createOnrampRouter`. Checks owner and live/test mode on every session, refreshes an expired quote and retries checkout once, and tells the client when Link sign-in must be renewed.
- **Separate flow and session tokens**: [`crypto-onramp/backend/src/jwt.ts:80`](../../commerce/payment-gateways/vendored/crypto-embedded-components-onramp/crypto-onramp/backend/src/jwt.ts#L80) `createJwtService`. Checks issuer, audience, token type, version and id format, so a sign-in flow token cannot be used as a session.
- Use it to: buy crypto with card using Stripe onramp; headless onramp backend; short-lived session tokens; refresh expired payment quote
- Copy with it: `crypto-onramp/backend/src/session-auth.ts`; `crypto-onramp/backend/src/errors.ts`; `crypto-onramp/backend/src/routes/link.ts`
- Needs: express; stripe; jose; Stripe onramp access and OAuth client from Stripe
- Change: Remove the test network-token route, its fixed cryptogram and the test header that forces re-authorization. Set trusted proxies so the customer IP is right.
- Watch out: Uses a beta Stripe API version. Session creation and checkout send no idempotency key in the code read. Frontends and the remittance-privy-onramp example were not read.

### stripe-samples/issuing

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/issuing/) · [upstream](https://github.com/stripe-samples/issuing)

Three small Stripe Issuing demos: a webhook that approves every authorization request, routes that create cardholders and virtual cards, and a page that shows card details in Stripe-hosted elements using a nonce and an ephemeral key.

- **Showing card number, CVC and expiry in the browser**: [`issuing-elements/client/html/index.js:19`](../../commerce/payment-gateways/vendored/issuing/issuing-elements/client/html/index.js#L19) `createEphemeralKeyNonce`. Runs the full exchange: browser makes a nonce, server turns it into an ephemeral key, Stripe elements display the details, so the full number never passes through your server or page code.
- **Real-time authorization webhook with mandatory verification**: [`approve-authorization/server/python/server.py:39`](../../commerce/payment-gateways/vendored/issuing/approve-authorization/server/python/server.py#L39) `webhook_received`. Always verifies the signature and separates a bad payload from a bad signature before approving. Safer starting point than the Node version.
- Use it to: approve card authorizations in real time; create cardholders and virtual cards; show card number securely with Issuing Elements
- Copy with it: `issuing-elements/server/node/server.js`
- Needs: stripe; @stripe/stripe-js or the Stripe.js script; express or flask
- Change: Put your own spend rules in place of the unconditional approve, and check that the signed-in user owns cardId before creating an ephemeral key.
- Watch out: Every authorization is approved with no check. /create-card-key has no login or ownership check. In the Node approve server, `event` is never set when no webhook secret is configured, so an authorization request then throws; `data` and `eventType` are assigned without being declared. The elements page still passes the issuing_elements_2 beta flag.

### stripe-samples/link

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/examples/stripe-samples/link/) · [upstream](https://github.com/stripe-samples/link)

Small demo of a checkout form with Stripe Link: email, address and payment fields in React, with a server that creates the payment and receives webhooks.

- **Complete checkout form**: [`server/nextjs/components/PaymentForm.tsx:12`](../../commerce/payment-gateways/examples/stripe-samples/link/server/nextjs/components/PaymentForm.tsx#L12) `PaymentForm`. Combines the Link email, address and payment elements, builds the return URL from the current site, and disables the button while paying.
- **Stripe context setup**: [`server/nextjs/components/StripeProvider.tsx:12`](../../commerce/payment-gateways/examples/stripe-samples/link/server/nextjs/components/StripeProvider.tsx#L12) `StripeProvider`. Short wrapper the form needs for its client secret and theme.
- **Webhook with raw body in Express**: [`server/node/server.js:100`](../../commerce/payment-gateways/examples/stripe-samples/link/server/node/server.js#L100) `constructEvent`. Keeps the raw body only for the webhook path, so normal JSON parsing still works elsewhere.
- Use it to: Stripe Payment Element form in React; one-click checkout with Link; collect email and shipping address in checkout
- Needs: @stripe/react-stripe-js 7; @stripe/stripe-js 10; stripe 23; next 16 or express 5
- Change: Compute the amount from your cart on the server, change the shipping countries, add an idempotency key, and always verify webhooks.
- Watch out: Next.js webhook accepts unsigned events if the secret or signature header is missing; the Node one does if the secret is missing. Amount is fixed at 1999 usd, shipping is US only, some clients use localhost URLs, and the success page says Success whatever the status.

### stripe-samples/machine-payments

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/machine-payments/) · [upstream](https://github.com/stripe-samples/machine-payments)

Servers that make a caller pay before answering, using HTTP 402. One accepts USDC on Base through x402 and records it in Stripe; another sells an order through an MCP tool and a payment link.

- **Record a settled x402 payment in Stripe**: [`x402/server/node-typescript/main.ts:61`](../../commerce/payment-gateways/vendored/machine-payments/x402/server/node-typescript/main.ts#L61) `onAfterSettle`. Uses the transaction hash as idempotency key, so one on-chain payment is recorded once, and converts token units to cents.
- **402 checkout endpoint**: [`mcp/server/node-typescript/server.ts:52`](../../commerce/payment-gateways/vendored/machine-payments/mcp/server/node-typescript/server.ts#L52) `handler`. Works out the price on the server, answers with a payment challenge, and returns a receipt only after payment.
- Use it to: charge AI agents per API call; HTTP 402 payment required API; x402 USDC payments; MCP tool that sells something
- Copy with it: `mcp/server/node-typescript/mcp.ts`
- Needs: hono; stripe; mppx; @x402 packages; @coinbase/x402
- Change: Store orders and replay protection in a database, set your network and address, and queue the Stripe record so it can be retried.
- Watch out: If Stripe fails after the on-chain payment settles, nothing retries the record. Amounts under 1 cent are skipped. Base mainnet and a preview API version are hard-coded. mcp.ts reads STRIPE_NETWORK_ID while the server requires STRIPE_PROFILE_ID, and puts customer name and email in the URL. Replay store in the mpp sample is in memory.

### stripe-samples/push-provisioning-samples

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/vendored/push-provisioning-samples/) · [upstream](https://github.com/stripe-samples/push-provisioning-samples)

Native Android and iOS apps plus a small Ruby server that list a cardholder's cards, work out which are already in the phone's wallet, and add the rest through Stripe's push provisioning SDKs.

- **Android wallet status per card**: [`client/android/app/src/main/java/com/stripe/android/pushprovisioning/MainViewModel.kt:45`](../../commerce/payment-gateways/vendored/push-provisioning-samples/client/android/app/src/main/java/com/stripe/android/pushprovisioning/MainViewModel.kt#L45) `getTokenizationStatus`. Matches cards against listTokens and separates not added, added, and added by hand but still needing identity verification, which takes a different path. Also triggers a check for a wrong signing certificate when no token matches.
- **iOS add-to-wallet delegate**: [`client/ios/Code/ViewController+PKAddPaymentPassViewControllerDelegate.swift:17`](../../commerce/payment-gateways/vendored/push-provisioning-samples/client/ios/Code/ViewController+PKAddPaymentPassViewControllerDelegate.swift#L17) `addPaymentPassViewController`. Hands Apple's certificates and nonce to Stripe, then updates the locally cached account identifier after the first add, so the button does not wrongly stay visible.
- Use it to: add issued card to Google Pay from app; add issued card to Apple Wallet from app; push provisioning with Stripe Issuing
- Copy with it: `server/ruby/server.rb`; `client/android/app/src/main/java/com/stripe/android/pushprovisioning/core/config_checks.kt`
- Needs: Stripe Android and iOS push provisioning SDKs; Google TapAndPay SDK; Apple PassKit entitlement; Stripe Issuing
- Change: Put your own login and cardholder lookup in the server and check card ownership before issuing an ephemeral key.
- Watch out: The Ruby /ephemeral_keys route checks login but not that card_id belongs to the user. Login is a single username and password from the environment. The session secret is random per start. Android matches tokens on the last four digits only and takes the first match, which the code itself notes can collide. iOS calls fatalError if neither pass nor error is given.

### stripe-samples/subscription-use-cases

**Adapt** · `MIT` · [local copy](../../commerce/payment-gateways/examples/stripe-samples/subscription-use-cases/) · [upstream](https://github.com/stripe-samples/subscription-use-cases)

Server routes for Stripe Billing without Checkout: create an incomplete subscription and confirm it in the browser, preview and apply plan changes, cancel, and a separate set for meters, metered prices and usage events. Eight server stacks each.

- **Create a subscription the browser can confirm**: [`fixed-price-subscriptions/server/nextjs/app/api/create-subscription/route.ts:5`](../../commerce/payment-gateways/examples/stripe-samples/subscription-use-cases/fixed-price-subscriptions/server/nextjs/app/api/create-subscription/route.ts#L5) `POST`. Uses default_incomplete so nothing is active before payment, saves the card as default only on success, and reads the client secret from the invoice's confirmation_secret, where current API versions put it, with checks for it being absent.
- **Preview the invoice for a plan change**: [`fixed-price-subscriptions/server/nextjs/app/api/invoice-preview/route.ts:5`](../../commerce/payment-gateways/examples/stripe-samples/subscription-use-cases/fixed-price-subscriptions/server/nextjs/app/api/invoice-preview/route.ts#L5) `GET`. Passes the existing subscription item id with the new price, so Stripe replaces the plan instead of adding a second one, and returns the amount before the user commits.
- **Usage-based billing routes**: [`usage-based-subscriptions/server/node/server.js:88`](../../commerce/payment-gateways/examples/stripe-samples/subscription-use-cases/usage-based-subscriptions/server/node/server.js#L88) `meterEvents`. Covers the current meter model end to end: create meter, metered price, subscription with pending setup intent, and v2 meter events keyed to the customer.
- **Billing webhook with mandatory verification**: [`fixed-price-subscriptions/server/nextjs/app/api/webhook/route.ts:5`](../../commerce/payment-gateways/examples/stripe-samples/subscription-use-cases/fixed-price-subscriptions/server/nextjs/app/api/webhook/route.ts#L5) `POST`. Never falls back to unsigned events, and lists the billing events to handle, including telling a requested cancellation from an automatic one.
- Use it to: create Stripe subscription with own payment form; preview proration when changing plan; upgrade or cancel subscription; usage-based billing with Stripe meters
- Copy with it: `fixed-price-subscriptions/server/nextjs/lib/stripe.ts`; `fixed-price-subscriptions/server/nextjs/app/api/update-subscription/route.ts`
- Needs: stripe; next or express; body-parser and cookie-parser for the Express version
- Change: Replace the customer cookie with your own login, check that the subscription belongs to that customer in update, cancel and preview, map plan keys to prices in a fixed table, and fill in the empty webhook cases.
- Watch out: Update and cancel accept any subscriptionId with no ownership check. The customer cookie is unsigned and is the only identity. The new price is read from process.env using a name sent by the client, so any environment variable can be named. All webhook cases are empty. The usage-based webhook does accept unsigned events when no secret is set, and its meter events send no identifier of their own for de-duplication. usage-based-subscriptions-legacy is kept next to the current version; do not start from it.

### velixio/paymux

**Adapt** · `Apache-2.0` · [local copy](../../commerce/payment-gateways/vendored/paymux/) · [upstream](https://github.com/velixio/paymux)

A Go payment hub: connectors turn each gateway's API and webhooks into common snapshots, inbound events are verified, stored, deduplicated and queued, and pure transition tables decide what a payment may become. It then sends Standard Webhooks to your own apps.

- **Payment, attempt and refund transition tables**: [`internal/core/state/state.go:101`](../../commerce/payment-gateways/vendored/paymux/internal/core/state/state.go#L101) `PaymentNext`. Pure functions with no database or clock. Accepts a success that arrives after failed or expired and marks it late, sends success-after-cancel and amount mismatches to review, and flags a second success as a duplicate instead of ignoring it.
- **Webhook intake: verify, store, dedupe, enqueue**: [`internal/inbound/inbound.go:192`](../../commerce/payment-gateways/vendored/paymux/internal/inbound/inbound.go#L192) `Ingest`. Stores the event and queues its job in one transaction, so a duplicate queues nothing. Unsigned and forged events get separate id namespaces so they cannot shadow a genuine event, and forged ones are kept only as hash plus short prefix within a budget.
- **Idempotency-Key handling**: [`internal/httpapi/idempotency.go:49`](../../commerce/payment-gateways/vendored/paymux/internal/httpapi/idempotency.go#L49) `idempotent`. Hashes method, path and body, returns 409 for a reused key or one still running, replays stored responses, frees the key on 5xx or panic, and never frees it once an effect may have committed, even if the client hung up.
- **Outgoing HTTP client with SSRF guard**: [`pkg/connector/httpclient.go:72`](../../commerce/payment-gateways/vendored/paymux/pkg/connector/httpclient.go#L72) `NewHTTPClient`. Retries only bodyless GET/HEAD, so a charge is never repeated; adds a token-bucket limit, per-attempt timeout and redacted logs, and refuses cross-host redirects that would leak provider credential headers. DenyPrivate re-checks the address at connect time against DNS rebinding.
- Use it to: payment state machine with late success; idempotency key middleware; receive and deduplicate payment webhooks; route payments across gateways; send signed webhooks with retries
- Copy with it: `pkg/connector`; `internal/store/idempotency.go`; `NOTICE`; `LICENSE`
- Needs: Go; SQLite or PostgreSQL for the store-backed parts
- Change: state.go, internal/routing/routing.go, internal/billing/proration.go and internal/outbound/stdwebhooks use only the standard library and lift out alone. Ingest and idempotent need your own versions of store, jobs, ids and secrets. Keep the Apache NOTICE.
- Watch out: The local copy cannot build: it has the connector SDK, the Zoho connector and config, but not the engine. Inbound rate limits are in memory per process. The client retries network errors and 5xx on GET but not 429, with no jitter and no Retry-After. The Zoho package comment says a completed widget payment and live webhook deliveries were never verified and that its mandate endpoints do not match Zoho's real flow; Paddle subscription and dispute files say they were written from documentation and not run against a sandbox.
- README says otherwise: The gateway table lists Paddle subscriptions and disputes as none, but connectors/paddle has code for both, marked as not yet run against a sandbox. The table also marks Zoho sandbox payments as checked while the Zoho package comment says a completed widget payment is not verified.

### stripe-samples/identity

**Reference only** · `MIT` · link only · [upstream](https://github.com/stripe-samples/identity)

Small Stripe Identity demos: the server creates a document check session, the browser opens Stripe's modal, and a webhook receives the result. Handlers are left empty.

- **Verification result webhook**: [`modal/server/nextjs/app/api/webhook/route.ts:5`](https://github.com/stripe-samples/identity/blob/20a57ffc656fcd27004afbb6ab6f8f23e96fe049/modal/server/nextjs/app/api/webhook/route.ts#L5) (upstream) `POST`. Lists the failure codes to handle when a document needs another try, which is the part people miss.
- **Create a verification session**: [`modal/server/nextjs/app/api/create-verification-session/route.ts:4`](https://github.com/stripe-samples/identity/blob/20a57ffc656fcd27004afbb6ab6f8f23e96fe049/modal/server/nextjs/app/api/create-verification-session/route.ts#L4) (upstream) `POST`. Returns only the client secret to the browser, not the whole session.
- Use it to: verify identity document with Stripe; KYC verification webhook; create identity verification session
- Needs: stripe; next
- Change: Reject unsigned webhooks, require sign-in on the session route, set your real user id in metadata, and write the handlers.
- Watch out: The Next.js webhook accepts unsigned JSON when the secret or the signature header is missing, so a caller can skip the check by omitting the header. The Node TypeScript server always verifies; follow that one. Processing and canceled events are not handled.

### stripe-samples/issuing-treasury

**Reference only** · `MIT` · link only · [upstream](https://github.com/stripe-samples/issuing-treasury)

Next.js demo platforms for issuing cards and holding money through Stripe Connect. Covers onboarding, creating cards, showing card details and moving test funds.

- **Temporary key to reveal card details**: [`_base/src/pages/api/cards/[cardId]/card-keys.ts:14`](https://github.com/stripe-samples/issuing-treasury/blob/173957d7ad6c8abbd521932ea1f2c9e129236672/_base/src/pages/api/cards/%5BcardId%5D/card-keys.ts#L14) (upstream) `createCardKey`. Card number is shown by Stripe.js in the browser and never passes through your server; pins the API version the key needs.
- **Create virtual or physical cards**: [`_base/src/pages/api/cards/index.ts:16`](https://github.com/stripe-samples/issuing-treasury/blob/173957d7ad6c8abbd521932ea1f2c9e129236672/_base/src/pages/api/cards/index.ts#L16) (upstream) `createCard`. Virtual cards start active; physical ones start inactive with shipping details, and the financial account is attached where needed.
- Use it to: issue virtual cards with Stripe; show card number without PCI exposure; embedded finance dashboard; connected account onboarding gate
- Copy with it: `_base/src/utils/stripe-loader.ts`; `_base/src/middleware.ts`; `_base/src/utils/onboarding-helpers.ts`
- Needs: next; stripe; @mui/material; Stripe Issuing and Treasury access
- Change: Start from the generated embedded-finance or expense-management app, because _base files contain @if build markers. Replace test funding and bank details.
- Watch out: send_money.ts just removes the dot from the amount, so '10.5' becomes 105 cents; it also has hard-coded test bank details and no idempotency key. CSP allows unsafe-inline and unsafe-eval. No card authorization webhook found, though the search was not exhaustive.

### stripe-samples/sample-ci

**Reference only** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/stripe-samples/sample-ci)

Shell and Docker Compose helpers that start any language version of a Stripe sample in a container and run one shared RSpec suite against it over HTTP.

- **Compose file generated per server**: [`helpers.sh:9`](https://github.com/stripe-samples/sample-ci/blob/3317de91d2d9dc5ab3b7bc51c449db08cdd3096d/helpers.sh#L9) (upstream) `install_docker_compose_settings_for_integration`. Fills a compose template with sample, language, client folder and image, so one test suite covers every server version.
- **HTTP test helpers**: [`spec/spec_helper.rb:124`](https://github.com/stripe-samples/sample-ci/blob/3317de91d2d9dc5ab3b7bc51c449db08cdd3096d/spec/spec_helper.rb#L124) (upstream) `post_json`. Returns body and status together for both success and error answers and captures redirect targets, so specs stay the same for each language.
- Use it to: test one API implemented in many languages; docker compose CI for multi-language servers
- Needs: Docker Compose; RSpec; Stripe CLI image; jq and envsubst
- Change: No licence is stated: copy the idea, not the files.
- Watch out: No licence. Useful only for repositories laid out like Stripe's samples. setup_dependencies pins jq 1.6 and docker-compose 1.28.2 and pipes a remote install script to a root shell when run under act.

### stripe-samples/terminal-apps-on-devices

**Reference only** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/stripe-samples/terminal-apps-on-devices)

Kotlin app that runs on a Stripe smart reader: connects to the built-in reader, collects and confirms a PaymentIntent created by a backend, then attaches a receipt email and captures.

- **Collect, confirm and capture flow**: [`app/src/main/java/com/stripe/aod/sampleapp/model/CheckoutViewModel.kt:29`](https://github.com/stripe-samples/terminal-apps-on-devices/blob/43465379f0a4cbbe08a8b83ad90cb0a8bcc1a644/app/src/main/java/com/stripe/aod/sampleapp/model/CheckoutViewModel.kt#L29) (upstream) `createAndProcessPaymentIntent`. Retrieves the server-made PaymentIntent, runs collect and confirm in one coroutine call, and reports Terminal errors separately from network errors.
- **Reader connection on the device itself**: [`app/src/main/java/com/stripe/aod/sampleapp/model/MainViewModel.kt:70`](https://github.com/stripe-samples/terminal-apps-on-devices/blob/43465379f0a4cbbe08a8b83ad90cb0a8bcc1a644/app/src/main/java/com/stripe/aod/sampleapp/model/MainViewModel.kt#L70) (upstream) `easyConnect`. Discovers and connects the on-device reader in one call, exposes connection and payment status as flows, and cancels discovery and disconnects when the screen goes away.
- Use it to: take card payment on Stripe S700 reader; Android point-of-sale app with Stripe Terminal; capture in-person payment after receipt email
- Needs: Stripe Terminal Android SDK; Retrofit and OkHttp; a backend that issues connection tokens
- Change: No licence is stated, so write your own from the described flow instead of copying.
- Watch out: No licence file. Capture happens only in the receipt-email step of the view model, so another path needs its own capture. onDisconnect only logs; there is no reconnect. The connection token is retried once, on IO errors only.

### stripe-samples/webmcp

**Reference only** · `MIT` · link only · [upstream](https://github.com/stripe-samples/webmcp)

One script that opens a Stripe Checkout page in a remote browser and pays by calling the tools the page itself offers, instead of clicking through the form.

- **Wait for a page tool to appear**: [`stagehand/index.ts:26`](https://github.com/stripe-samples/webmcp/blob/20904cdb0019ab55d4676bc3e100d481bb5637df/stagehand/index.ts#L26) (upstream) `findTool`. Listens for new tools before listing the current ones, so a tool added in between is not missed; gives up after 30 s.
- **Call a page tool**: [`stagehand/index.ts:49`](https://github.com/stripe-samples/webmcp/blob/20904cdb0019ab55d4676bc3e100d481bb5637df/stagehand/index.ts#L49) (upstream) `invoke`. Used to fill one form field per call, because a page re-render cancels calls made together.
- Use it to: AI agent completes Stripe Checkout; call WebMCP tools on a page; browser agent payment with spending limit
- Needs: @browserbasehq/stagehand; zod; Browserbase account
- Change: Check currency and test/live mode before paying, and confirm the result from the server or a webhook.
- Watch out: The total is compared with a limit but the currency and live mode are not checked. Card number comes from environment variables. Fill errors are swallowed. It waits a fixed 15 s at the end and does not confirm that payment succeeded.

### stripe-samples/.github

**Skip** · `MIT` · link only · [upstream](https://github.com/stripe-samples/.github)

Holds only the default GitHub issue templates, code of conduct, security and contributing text for the stripe-samples organisation.

- Use it to: organisation community health files
- Watch out: No code at all in the upstream file list.

### stripe-samples/samples-list

**Skip** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/stripe-samples/samples-list)

One JSON file that maps sample names to descriptions and repository URLs, consumed as data.

- Use it to: list of Stripe sample repositories
- Watch out: No code and no licence stated. The push-provisioning-samples entry points at a glitch.me address instead of a GitHub repository.

---
[← Payment Gateways & Webhook Verification](./README.md) · [All best parts](../../BEST-PARTS.md)
