# Best Parts: SaaS Integrations & Connectors

What to reuse from each project, found by reading its code. 25 projects: 11 reuse as is, 5 adapt, 8 reference only, 1 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Fetch a user-supplied URL safely | **ComposioHQ/composio** [`ts/packages/core/src/utils/ssrfGuard.node.ts:360`](../../data-and-backend/integrations/vendored/composio/ts/packages/core/src/utils/ssrfGuard.node.ts#L360) | Widest address checks of those read, and it pins the checked IP and re-checks redirects. MIT licence. | Study PipedreamHQ/pipedream for checking inside the DNS lookup, or firecrawl/firecrawl for checking the open socket; neither may be copied. |
| Verify incoming webhooks | **slackapi/python-slack-sdk** [`slack_sdk/signature/__init__.py:20`](../../data-and-backend/integrations/vendored/python-slack-sdk/slack_sdk/signature/__init__.py#L20) | Small, strict and with a time window; easy to adapt to other HMAC senders in Python. | Use ComposioHQ/composio for TypeScript and rotating secrets, Shopify/shopify-api-js for Shopify, sendgrid/sendgrid-python for SendGrid's public-key signatures. |
| Keep OAuth tokens fresh | **slackapi/python-slack-sdk** [`slack_sdk/oauth/token_rotation/rotator.py:9`](../../data-and-backend/integrations/vendored/python-slack-sdk/slack_sdk/oauth/token_rotation/rotator.py#L9) | Clear refresh-before-expiry code that may be reused; add a lock when several workers run. | For many providers and customers, run NangoHQ/nango as a separate service and learn from its lock and re-read order. |
| Upload large files to cloud storage | **aws/aws-sdk-js-v3** [`lib/lib-storage/src/Upload.ts:46`](../../data-and-backend/integrations/vendored/aws-sdk-js-v3/lib/lib-storage/src/Upload.ts#L46) | Parallel parts, clean-up after failure and a part count check. | Use googleapis/google-api-python-client for Drive uploads that must resume in another process, cloudinary/cloudinary_npm for media. |
| Retry HTTP calls in Python | **goshippo/shippo-python-sdk** [`src/shippo/utils/retries.py:293`](../../data-and-backend/integrations/vendored/shippo-python-sdk/src/shippo/utils/retries.py#L293) | One self-contained file that reads seconds, dates and milliseconds and has an overall time limit. | Use the slackapi/python-slack-sdk handlers for Slack; python-gitlab/python-gitlab is a simpler design to learn from. |
| Add OAuth to an MCP server | **ArcadeAI/arcade-mcp** [`libs/arcade-mcp-server/arcade_mcp_server/resource_server/validators/jwks.py:59`](../../data-and-backend/integrations/vendored/arcade-mcp/libs/arcade-mcp-server/arcade_mcp_server/resource_server/validators/jwks.py#L59) | Strict token checks plus middleware that sends the correct challenge headers. | Choose ComposioHQ/composio when you want hosted tools and account connections instead of your own server. |
| Install a Shopify app with OAuth | **Shopify/shopify-api-js** [`packages/shopify-api/lib/auth/oauth/oauth.ts:128`](../../data-and-backend/integrations/vendored/shopify-api-js/packages/shopify-api/lib/auth/oauth/oauth.ts#L128) | Covers signed state, HMAC, bots and shop host checks together. | Take the newer version from Shopify/shopify-app-js, which I did not read. |
| Combine exchange rates from several sources | **lineofflight/frankfurter** [`lib/consensus.rb:5`](../../data-and-backend/integrations/vendored/frankfurter/lib/consensus.rb#L5) | The only project here that removes bad quotes before blending and handles stale days. | Call its API instead of porting the Ruby code if you only need rates. |

## Every project

### aws/aws-sdk-js-v3

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/integrations/vendored/aws-sdk-js-v3/) · [upstream](https://github.com/aws/aws-sdk-js-v3)

Modular AWS SDK for JavaScript. Most packages are generated clients; the hand-written helpers below hold the difficult logic.

- **Managed S3 upload**: [`lib/lib-storage/src/Upload.ts:46`](../../data-and-backend/integrations/vendored/aws-sdk-js-v3/lib/lib-storage/src/Upload.ts#L46) `Upload`. Sends parts in parallel (4 by default), uses one PUT for small bodies, aborts the multipart upload on failure, checks the part count and explains the CORS setting when ETag is hidden.
- **Presigned S3 links**: [`packages/s3-request-presigner/src/getSignedUrl.ts:19`](../../data-and-backend/integrations/vendored/aws-sdk-js-v3/packages/s3-request-presigner/src/getSignedUrl.ts#L19) `getSignedUrl`. Clones the client's middleware so the live client is not changed, removes per-request headers and supports multi-region and S3 Express signing.
- **CloudFront signing**: [`packages/cloudfront-signer/src/sign.ts:185`](../../data-and-backend/integrations/vendored/aws-sdk-js-v3/packages/cloudfront-signer/src/sign.ts#L185) `getSignedCookies`. Builds simple or custom policies with time and IP limits, for links and cookies.
- Use it to: upload large files to S3; create a presigned S3 URL; sign CloudFront URLs or cookies
- Needs: @aws-sdk/client-s3
- Change: Install @aws-sdk/lib-storage, @aws-sdk/s3-request-presigner or @aws-sdk/cloudfront-signer from npm; there is no reason to copy them.
- Watch out: Object tags are set in a separate call after the upload. The maximum-parts check allows one part too many before it fails. The Upload object remembers only one progress event name. Presigned links last 900 s by default.

### cloudinary/cloudinary_npm

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/cloudinary_npm/) · [upstream](https://github.com/cloudinary/cloudinary_npm)

Node.js SDK for Cloudinary: signed upload and admin calls, media address building, chunked uploads and access tokens.

- **Request signing**: [`lib/utils/index.js:1111`](../../data-and-backend/integrations/vendored/cloudinary_npm/lib/utils/index.js#L1111) `api_sign_request`. Sorts parameters and escapes & in values so a value cannot smuggle in another signed parameter; supports SHA-1 and SHA-256.
- **Chunked upload**: [`lib/uploader.js:122`](../../data-and-backend/integrations/vendored/cloudinary_npm/lib/uploader.js#L122) `upload_chunked_stream`. Splits a stream into 20 MB parts under one upload id and sends an unknown total until the last part.
- **CDN access token**: [`lib/auth_token.js:11`](../../data-and-backend/integrations/vendored/cloudinary_npm/lib/auth_token.js#L11) `digest`. Signs a token limited by path, IP address and time for private media.
- Use it to: upload images and video to Cloudinary; sign direct browser uploads; upload large files in chunks; make expiring media links
- Copy with it: `lib/config.js`; `lib/utils`
- Needs: lodash
- Change: Install cloudinary from npm. Add chunk retry around large uploads and set resource_type yourself.
- Watch out: A failed chunk is not retried and the write callback is never called, so the source stream can hang. Webhook signatures are compared with === and future timestamps pass. auth_token changes the options you pass in. Requests time out at 60 s by default. upload_large defaults to raw files. I saw no tests locally.

### docusign/docusign-esign-node-client

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/docusign-esign-node-client/) · [upstream](https://github.com/docusign/docusign-esign-node-client)

Generated Node.js client for DocuSign eSignature with hand-written JWT and authorization-code sign-in.

- **Sign-in and request client**: [`src/ApiClient.js:1067`](../../data-and-backend/integrations/vendored/docusign-esign-node-client/src/ApiClient.js#L1067) `requestJWTUserToken`. Builds the RS256 assertion with the right issuer, user, audience and scope and exchanges it for a token. The same file exchanges login codes and reads the user's accounts.
- **Passport login**: [`src/auth/strategy.js:48`](../../data-and-backend/integrations/vendored/docusign-esign-node-client/src/auth/strategy.js#L48) `Strategy`. OAuth2 login strategy with DocuSign's user info mapped to a profile.
- Use it to: send documents for e-signature; get a DocuSign token with JWT; let users sign in with DocuSign
- Copy with it: `src/OAuth.js`; `src/oauth`
- Needs: axios; jsonwebtoken; passport-oauth2
- Change: Install docusign-esign from npm. Cache the JWT token and refresh it before it expires. Use EnvelopesApi for sending; it is not in the local copy.
- Watch out: PDF downloads listen only for data and end, so a stream error leaves the call hanging. generateAccessToken ignores the proxy and sets no timeout. No retry or token caching in the client code I read. The Passport error handling looks copied from a Facebook strategy.
- README says otherwise: The library listing mentions webhooks, but I found no webhook signature check in the upstream file names.

### googleapis/google-api-python-client

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/integrations/vendored/google-api-python-client/) · [upstream](https://github.com/googleapis/google-api-python-client)

Python client that builds Google API methods from discovery documents at run time and sends them over httplib2.

- **Resumable upload and request**: [`googleapiclient/http.py:912`](../../data-and-backend/integrations/vendored/google-api-python-client/googleapiclient/http.py#L912) `HttpRequest`. next_chunk asks the server how much arrived after an error and continues from there; to_json and from_json let another process resume. Very long GET addresses are sent as POST with a method override.
- **Batch calls**: [`googleapiclient/http.py:1281`](../../data-and-backend/integrations/vendored/google-api-python-client/googleapiclient/http.py#L1281) `BatchHttpRequest`. Builds and splits multipart bodies, calls back per request and refreshes the token to re-send only the parts that got 401.
- **Which errors to retry**: [`googleapiclient/http.py:81`](../../data-and-backend/integrations/vendored/google-api-python-client/googleapiclient/http.py#L81) `_should_retry_response`. Retries 5xx and 429, but a 403 only when the reason is a rate limit, so real permission errors fail at once.
- Use it to: upload a large file to Google Drive with resume; call Gmail, Calendar or Drive from Python; batch many Google API calls; retry Google API rate limits
- Needs: httplib2; google-auth; google-auth-httplib2; google-api-core; uritemplate
- Change: Install google-api-python-client with pip instead of copying. Always pass num_retries to execute and next_chunk.
- Watch out: num_retries defaults to 0. Delays ignore Retry-After and have no upper limit. A network error during a chunk upload is raised to the caller, who must call next_chunk again. Batches cannot hold media.

### googleapis/google-cloud-python

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/integrations/vendored/google-cloud-python/) · [upstream](https://github.com/googleapis/google-cloud-python)

Monorepo of Google Cloud Python clients. Most are generated; BigQuery has hand-written job and retry logic.

- **Start a query safely**: [`packages/google-cloud-bigquery/google/cloud/bigquery/_job_helpers.py:115`](../../data-and-backend/integrations/vendored/google-cloud-python/packages/google-cloud-bigquery/google/cloud/bigquery/_job_helpers.py#L115) `query_jobs_insert`. Creates the job id on the client, so when a retry returns 409 it fetches the job already running instead of starting a second one. Uses a new id only for a true job retry.
- **Two levels of retry**: [`packages/google-cloud-bigquery/google/cloud/bigquery/retry.py:197`](../../data-and-backend/integrations/vendored/google-cloud-python/packages/google-cloud-bigquery/google/cloud/bigquery/retry.py#L197) `DEFAULT_JOB_RETRY`. Keeps retrying the HTTP call separate from re-running a failed job, each with its own reasons and time limit.
- Use it to: run BigQuery queries from Python; retry a BigQuery job without running it twice; use Google Cloud services from Python
- Needs: google-api-core; google-cloud-core; google-auth; requests
- Change: Install google-cloud-bigquery, or the package for your service, with pip. Copy only the job id pattern if you build your own client.
- Watch out: The local copy holds configs and samples, not library code. I read only two BigQuery files, not the other clients.
- README says otherwise: The library listing mentions Cloud Storage and Pub/Sub, but I found no google-cloud-storage or google-cloud-pubsub package folder in the upstream file list.

### goshippo/shippo-python-sdk

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/shippo-python-sdk/) · [upstream](https://github.com/goshippo/shippo-python-sdk)

Generated Python client for Shippo's shipping API with typed models, request hooks and a self-contained retry helper.

- **HTTP retry helper**: [`src/shippo/utils/retries.py:293`](../../data-and-backend/integrations/vendored/shippo-python-sdk/src/shippo/utils/retries.py#L293) `retry_with_backoff`. Growing delay with jitter, reads Retry-After as seconds or a date and retry-after-ms, accepts patterns such as 5XX and returns the last response when time runs out.
- **Request pipeline**: [`src/shippo/basesdk.py:240`](../../data-and-backend/integrations/vendored/shippo-python-sdk/src/shippo/basesdk.py#L240) `do_request`. Runs hooks before and after each call and on errors, so logging or signing can be added in one place.
- Use it to: buy shipping labels from Python; compare carrier rates; retry HTTP calls with Retry-After
- Needs: httpx; pydantic
- Change: Install shippo with pip for shipping. To copy only the retry helper, take retries.py and cap the server's Retry-After value.
- Watch out: Retry-After is not limited by the maximum delay or time budget, so a large value can block for long. Debug logs include request headers. I found no webhook signature check. The files that create shipments and labels are missing locally.

### microsoftgraph/msgraph-sdk-python

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/msgraph-sdk-python/) · [upstream](https://github.com/microsoftgraph/msgraph-sdk-python)

Generated async Python client for Microsoft Graph, with a small hand-written layer for sign-in and the /me path.

- **Client set-up**: [`msgraph/graph_service_client.py:21`](../../data-and-backend/integrations/vendored/msgraph-sdk-python/msgraph/graph_service_client.py#L21) `GraphServiceClient`. Turns an Azure credential and scopes into an authenticated client, and exposes me and batch.
- **Request adapter**: [`msgraph/graph_request_adapter.py:21`](../../data-and-backend/integrations/vendored/msgraph-sdk-python/msgraph/graph_request_adapter.py#L21) `GraphRequestAdapter`. Uses the Graph middleware client and rewrites the placeholder user path to /me before sending.
- Use it to: read Outlook mail or calendar from Python; call Microsoft Graph with an Azure credential; access OneDrive or Teams data
- Needs: azure-identity; msgraph_core; microsoft-kiota-serialization-json; Python 3.10+
- Change: Install msgraph-sdk with pip. Do not copy: the local copy is a fragment of about 17,000 upstream files and cannot be imported.
- Watch out: Retry, paging and batching are in the separate msgraph_core and kiota packages, not here. I found no tests folder upstream. The full package is very large.

### octokit/octokit.js

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/octokit.js/) · [upstream](https://github.com/octokit/octokit.js)

Bundle that joins the Octokit packages: REST and GraphQL calls, paging, retry, throttling, GitHub App auth, OAuth and webhooks.

- **Ready API client**: [`src/octokit.ts:17`](../../data-and-backend/integrations/vendored/octokit.js/src/octokit.ts#L17) `Octokit`. Combines paging, retry and throttling, and retries once after a primary or secondary rate limit.
- **Webhook and OAuth middleware**: [`src/app.ts:21`](../../data-and-backend/integrations/vendored/octokit.js/src/app.ts#L21) `createNodeMiddleware`. Picks the app or OAuth-only handler from what is configured, so one server covers both.
- Use it to: call the GitHub API from JavaScript; build a GitHub App with webhooks; page through all GitHub results; handle GitHub rate limits
- Copy with it: `src/version.ts`
- Needs: @octokit/core; @octokit/app; @octokit/oauth-app; @octokit/plugin-retry; @octokit/plugin-throttling; @octokit/webhooks
- Change: Install octokit from npm. Override the throttle handlers if one retry is not enough. For less weight, install only the @octokit packages you need.
- Watch out: This repo is a thin layer: signature checks, throttling and token handling are in the separate @octokit packages. After the single retry a rate-limited call fails.

### sendgrid/sendgrid-python

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/sendgrid-python/) · [upstream](https://github.com/sendgrid/sendgrid-python)

Python client for SendGrid's v3 API with helpers for building mail, checking event webhooks and parsing inbound mail.

- **Event webhook check**: [`sendgrid/helpers/eventwebhook/__init__.py:8`](../../data-and-backend/integrations/vendored/sendgrid-python/sendgrid/helpers/eventwebhook/__init__.py#L8) `EventWebhook`. Verifies the ECDSA signature over timestamp plus raw body and converts SendGrid's public key format.
- **Inbound mail parser**: [`sendgrid/helpers/inbound/parse.py:9`](../../data-and-backend/integrations/vendored/sendgrid-python/sendgrid/helpers/inbound/parse.py#L9) `Parse`. Reads attachments in both the parsed and raw posting modes.
- **Mail builder**: [`sendgrid/helpers/mail/mail.py:20`](../../data-and-backend/integrations/vendored/sendgrid-python/sendgrid/helpers/mail/mail.py#L20) `Mail`. Builds SendGrid's nested message format, including separate recipients and data per personalization.
- Use it to: send email with SendGrid; verify SendGrid event webhooks; receive inbound email with attachments
- Needs: python-http-client; cryptography; werkzeug
- Change: Install sendgrid with pip. Add a timestamp age check around the webhook verifier, and clean attachment file names before saving.
- Watch out: The webhook check has no age limit, and bad base64 or a missing key raises instead of returning false. A single cc given as a tuple becomes a To recipient. The API key guard only spots a key at the start of the text. Raw-mode attachments are returned undecoded. I saw no retry.

### slackapi/python-slack-sdk

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/python-slack-sdk/) · [upstream](https://github.com/slackapi/python-slack-sdk)

Official Slack toolkit: web API clients, request signature check, OAuth install stores, token rotation, retries and Socket Mode.

- **Request signature check**: [`slack_sdk/signature/__init__.py:20`](../../data-and-backend/integrations/vendored/python-slack-sdk/slack_sdk/signature/__init__.py#L20) `SignatureVerifier`. Rejects requests outside a 5 minute window, reads headers in any case, compares in constant time and refuses an empty secret.
- **Token rotation**: [`slack_sdk/oauth/token_rotation/rotator.py:9`](../../data-and-backend/integrations/vendored/python-slack-sdk/slack_sdk/oauth/token_rotation/rotator.py#L9) `TokenRotator`. Refreshes bot and user tokens separately before they expire (120 minutes by default) and returns nothing when no refresh is needed.
- **Socket Mode client**: [`slack_sdk/socket_mode/builtin/client.py:29`](../../data-and-backend/integrations/vendored/python-slack-sdk/slack_sdk/socket_mode/builtin/client.py#L29) `SocketModeClient`. Opens the new connection before closing the old one, watches for dead sessions and retries a failed send once after reconnecting.
- **Rate limit retry**: [`slack_sdk/http_retry/builtin_handlers.py:52`](../../data-and-backend/integrations/vendored/python-slack-sdk/slack_sdk/http_retry/builtin_handlers.py#L52) `RateLimitErrorRetryHandler`. Waits for Retry-After plus jitter on 429.
- Use it to: verify Slack request signatures; rotate Slack OAuth tokens; receive Slack events over Socket Mode; send Slack messages from Python
- Copy with it: `slack_sdk/signature/__init__.py`
- Change: Install slack-sdk with pip. SignatureVerifier can also be copied alone. Add the rate limit handler yourself and lock around token refresh.
- Watch out: Token refresh has no lock, so two workers can refresh the same token. The SQLite state store reads then deletes in two steps, and the stateless one can be replayed until it expires. The handlers retry once by default.

### tweepy/tweepy

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/tweepy/) · [upstream](https://github.com/tweepy/tweepy)

Python client for the X (Twitter) v1.1 and v2 APIs with streaming, paging and sign-in helpers.

- **Stream with reconnect**: [`tweepy/streaming.py:33`](../../data-and-backend/integrations/vendored/tweepy/tweepy/streaming.py#L33) `BaseStream`. Uses different delays per failure: linear for network errors, doubling to 320 s for HTTP errors and at least 60 s for rate limits; resets after a good connection.
- **Result paging**: [`tweepy/pagination.py:12`](../../data-and-backend/integrations/vendored/tweepy/tweepy/pagination.py#L12) `Paginator`. Sends the right token name for each endpoint and flattens pages with an overall limit.
- **Sign-in with PKCE**: [`tweepy/auth.py:189`](../../data-and-backend/integrations/vendored/tweepy/tweepy/auth.py#L189) `OAuth2UserHandler`. Builds the S256 challenge and exchanges the returned address for a token.
- Use it to: stream posts from X; page through X API results; sign in with X using OAuth2 PKCE
- Needs: requests; requests-oauthlib; oauthlib
- Change: Install tweepy with pip. Set max_retries on streams, add a request timeout and write your own token refresh.
- Watch out: Streams retry forever by default, even on 401 or 403. Debug logs include headers with the bearer token. With wait_on_rate_limit and no reset header the call repeats at once. The v2 client sets no request timeout. I saw no refresh helper in the PKCE handler.

### ArcadeAI/arcade-mcp

**Adapt** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/arcade-mcp/) · [upstream](https://github.com/ArcadeAI/arcade-mcp)

Python framework for MCP servers. It validates bearer tokens as an OAuth resource server and runs tool functions with checked input and structured errors.

- **JWT access token validator**: [`libs/arcade-mcp-server/arcade_mcp_server/resource_server/validators/jwks.py:59`](../../data-and-backend/integrations/vendored/arcade-mcp/libs/arcade-mcp-server/arcade_mcp_server/resource_server/validators/jwks.py#L59) `JWKSTokenValidator`. Allows only asymmetric algorithms, pins the algorithm against token and key, matches the key id and always checks audience as well as issuer and time claims. Reads scopes from scope or scp.
- **ASGI auth middleware**: [`libs/arcade-mcp-server/arcade_mcp_server/resource_server/middleware.py:33`](../../data-and-backend/integrations/vendored/arcade-mcp/libs/arcade-mcp-server/arcade_mcp_server/resource_server/middleware.py#L33) `ResourceServerMiddleware`. Checks every request and answers 401 or 403 with a WWW-Authenticate header that points to the resource metadata and names the missing scope. Header values are cleaned.
- **Tool runner**: [`libs/arcade-core/arcade_core/executor.py:54`](../../data-and-backend/integrations/vendored/arcade-mcp/libs/arcade-core/arcade_core/executor.py#L54) `ToolExecutor`. Validates input with pydantic, tells the model the valid parameter names after a bad call, runs sync functions in a thread and returns structured errors without echoing rejected values.
- **Several token issuers**: [`libs/arcade-mcp-server/arcade_mcp_server/resource_server/validators/auth.py:27`](../../data-and-backend/integrations/vendored/arcade-mcp/libs/arcade-mcp-server/arcade_mcp_server/resource_server/validators/auth.py#L27) `ResourceServerAuth`. Tries each configured authorization server, stops at once on an expired token and builds the protected-resource metadata.
- Use it to: protect an MCP server with OAuth; validate JWT access tokens against JWKS; run LLM tool calls with validated input; return MCP 401 and 403 auth challenges
- Copy with it: `libs/arcade-mcp-server/arcade_mcp_server/resource_server/base.py`; `libs/arcade-mcp-server/arcade_mcp_server/resource_server/headers.py`; `libs/arcade-mcp-server/arcade_mcp_server/resource_server/scope_enforcement.py`
- Needs: joserfc; httpx; starlette; pydantic
- Change: Take the resource_server folder on its own and wrap any ASGI app. Refetch the key set when a key id is unknown. Require exp.
- Watch out: The key set is not refetched for an unknown key id, so key rotation fails until the cache expires (3600 s). A token without exp is accepted. CORS is set to *. One algorithm per authorization server.

### ComposioHQ/composio

**Adapt** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/composio/) · [upstream](https://github.com/ComposioHQ/composio)

TypeScript and Python client for Composio's hosted tool service. The tools and account connections run on Composio's servers; the reusable code is the client's safe fetch, webhook check and connection polling.

- **Fetch that blocks internal addresses**: [`ts/packages/core/src/utils/ssrfGuard.node.ts:360`](../../data-and-backend/integrations/vendored/composio/ts/packages/core/src/utils/ssrfGuard.node.ts#L360) `ssrfSafeFetch`. Resolves every address and blocks private, link-local, CGNAT and cloud metadata ranges, including IPv6 forms that wrap an IPv4 address. Pins the checked IP so DNS cannot change after the check, re-checks up to 5 redirects and drops auth headers when the origin changes.
- **Webhook signature check**: [`ts/packages/core/src/utils/webhookVerification.ts:128`](../../data-and-backend/integrations/vendored/composio/ts/packages/core/src/utils/webhookVerification.ts#L128) `verifyWebhookSignature`. HMAC-SHA256 over id.timestamp.body, accepts several signatures at once so secrets can rotate, compares in constant time. The same file limits body size and checks the timestamp.
- **Poll until an account is connected**: [`ts/packages/core/src/models/ConnectionRequest.ts:91`](../../data-and-backend/integrations/vendored/composio/ts/packages/core/src/models/ConnectionRequest.ts#L91) `waitForConnection`. Polls to a deadline with a growing delay, honours Retry-After on 429 and stops at once on failed, expired or revoked states.
- Use it to: fetch a user-supplied URL without SSRF; verify signed webhooks with key rotation; wait for a user to finish connecting an account; connect an AI agent to third-party apps
- Copy with it: `ts/packages/core/src/utils/pinnedDispatcher.node.ts`; `ts/packages/core/src/utils/crypto.ts`; `ts/packages/core/src/utils/readResponseBody.ts`; `ts/packages/core/src/utils/userCallback.ts`; `ts/packages/core/src/errors/SsrfErrors.ts`; `ts/packages/core/src/errors/TriggerErrors.ts`
- Needs: undici; Node.js; Composio account and API key for the hosted tools only
- Change: Copy the utils files with their error classes and rename the errors. Set requirePinnedConnection if a proxy may be configured. Pass the raw request body to the webhook check.
- Watch out: IP pinning is skipped when an env proxy or custom dispatcher is in use, unless requirePinnedConnection is set. If a parsed object is passed as the webhook body it is turned back into JSON, so the signature may not match. Triggers.parse returns unverified data when no secret is given.

### lineofflight/frankfurter

**Adapt** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/frankfurter/) · [upstream](https://github.com/lineofflight/frankfurter)

Self-hostable exchange rate API in Ruby. It collects daily rates from many official providers, removes outliers and blends the rest.

- **Outlier removal**: [`lib/consensus.rb:5`](../../data-and-backend/integrations/vendored/frankfurter/lib/consensus.rb#L5) `Consensus`. Flags a rate only when at least four providers exist and it is far from the median by both spread and percentage, so normal small differences stay.
- **Recency weighting**: [`lib/weighted_average.rb:6`](../../data-and-backend/integrations/vendored/frankfurter/lib/weighted_average.rb#L6) `WeightedAverage`. Gives older quotes less weight after three days of grace, so a provider on holiday does not pull the rate.
- **Fill gaps over a range**: [`lib/carry_forward.rb:5`](../../data-and-backend/integrations/vendored/frankfurter/lib/carry_forward.rb#L5) `CarryForward`. Looks back up to 14 days and moves through the dates once, instead of searching again for every day.
- **Fixed currency pegs**: [`lib/peg_anchor.rb:25`](../../data-and-backend/integrations/vendored/frankfurter/lib/peg_anchor.rb#L25) `PegAnchor`. Replaces blended values with the official fixed rate for pegged currencies.
- Use it to: get free currency exchange rates; combine rates from several central banks; drop wrong exchange rates automatically; fill missing weekend rates
- Copy with it: `lib/blender.rb`; `lib/base_conversion.rb`; `lib/peg.rb`
- Needs: Ruby; Sequel; SQLite
- Change: Port the blending classes, or call or host the API. Provider adapters are missing locally, so fetching needs the upstream files.
- Watch out: The median takes the upper middle value for an even count instead of the average. SQL uses SQLite date functions. I did not read the individual provider adapters or base_conversion.rb.
- README says otherwise: The library listing describes European Central Bank data; the code blends many providers.

### Shopify/shopify-api-js

**Adapt** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/shopify-api-js/) · [upstream](https://github.com/Shopify/shopify-api-js)

TypeScript library for Shopify apps: OAuth, session tokens, webhook checks and API clients over a runtime adapter. This repo is the old home of the code.

- **OAuth start and callback**: [`packages/shopify-api/lib/auth/oauth/oauth.ts:128`](../../data-and-backend/integrations/vendored/shopify-api-js/packages/shopify-api/lib/auth/oauth/oauth.ts#L128) `callback`. Uses a signed state cookie that lasts 60 s, checks HMAC and state in constant time, turns bots away and cleans the shop host before sending the app secret.
- **HMAC checks**: [`packages/shopify-api/lib/utils/hmac-validator.ts:72`](../../data-and-backend/integrations/vendored/shopify-api-js/packages/shopify-api/lib/utils/hmac-validator.ts#L72) `validateHmac`. Handles both admin and app-proxy query formats with a 90 s clock window; a second function checks webhooks on the raw body.
- **Shop domain check**: [`packages/shopify-api/lib/utils/shop-validator.ts:7`](../../data-and-backend/integrations/vendored/shopify-api-js/packages/shopify-api/lib/utils/shop-validator.ts#L7) `sanitizeShop`. An anchored pattern stops the token exchange going to an attacker's host.
- **Session token check**: [`packages/shopify-api/lib/session/decode-session-token.ts:15`](../../data-and-backend/integrations/vendored/shopify-api-js/packages/shopify-api/lib/session/decode-session-token.ts#L15) `decodeSessionToken`. Accepts HS256 only, allows 10 s clock drift and checks the audience is your app.
- Use it to: install a Shopify app with OAuth; verify Shopify webhook HMAC; check a Shopify session token; validate a shop domain
- Copy with it: `packages/shopify-api/runtime/http`; `packages/shopify-api/runtime/crypto`
- Needs: jose; isbot; @shopify/network
- Change: For new apps install @shopify/shopify-api, now developed in Shopify/shopify-app-js. If you copy, bring a runtime adapter for http and crypto.
- Watch out: Repository has moved, so this copy will age. In webhooks/process.ts the sub-topic string is spread into single letters, which shifts the handler's later arguments. Webhooks are not checked for duplicates. I did not read token-exchange.ts in full.

### Stirling-Tools/Stirling-PDF

**Adapt** · `MIT` · [local copy](../../data-and-backend/integrations/vendored/Stirling-PDF/) · [upstream](https://github.com/Stirling-Tools/Stirling-PDF)

Java web app with many PDF tools, built on PDFBox and outside programs, with shared services for memory, processes and redaction.

- **Open PDFs by size and free memory**: [`app/common/src/main/java/stirling/software/common/service/CustomPDFDocumentFactory.java:206`](../../data-and-backend/integrations/vendored/Stirling-PDF/app/common/src/main/java/stirling/software/common/service/CustomPDFDocumentFactory.java#L206) `loadAdaptively`. Chooses memory, mixed or file storage from file size and free heap, limits parallel loads, deletes temp files on close and repairs false page counts.
- **Run outside programs**: [`app/common/src/main/java/stirling/software/common/util/ProcessExecutor.java:142`](../../data-and-backend/integrations/vendored/Stirling-PDF/app/common/src/main/java/stirling/software/common/util/ProcessExecutor.java#L142) `runCommandWithOutputHandling`. Limits parallel runs per tool, applies a timeout, kills child processes, reads both outputs in their own threads and uses no shell.
- **Text redaction**: [`app/core/src/main/java/stirling/software/SPDF/controller/api/security/TextRedactionService.java:132`](../../data-and-backend/integrations/vendored/Stirling-PDF/app/core/src/main/java/stirling/software/SPDF/controller/api/security/TextRedactionService.java#L132) `performTextReplacement`. Removes the text from the page content instead of only drawing a box, and refuses when a page cannot be verified.
- Use it to: redact text in a PDF for real; open large PDFs without running out of memory; run OCR or office converters safely from Java; self-host PDF tools
- Needs: Apache PDFBox; Spring Boot; JPDFium; LibreOffice, Tesseract and similar tools per feature
- Change: Take one service at a time and replace the Spring settings classes. Check the result of redaction yourself. Avoid files outside the MIT parts.
- Watch out: Redaction can fall back to boxes only and still report success; search terms over 4096 characters are dropped silently. Small input files are deleted after loading. The process runner logs full command lines. SsrfProtectionService checks only the first DNS address and does not pin it. app/proprietary, app/saas, engine and some frontend folders have other licences.

### airbytehq/airbyte

**Reference only** · `Elastic-2.0` · link only · [upstream](https://github.com/airbytehq/airbyte)

Data sync platform with many connectors and a Kotlin toolkit for bulk reading and loading.

- **Release checkpoints in order**: [`airbyte-cdk/bulk/core/load/src/main/kotlin/io/airbyte/cdk/load/dataflow/state/StateStore.kt:21`](https://github.com/airbytehq/airbyte/blob/ab668d2438f7cbf1a170860bb70e6c143c0c05ff/airbyte-cdk/bulk/core/load/src/main/kotlin/io/airbyte/cdk/load/dataflow/state/StateStore.kt#L21) (upstream) `StateStore`. Holds each checkpoint until all rows before it are counted as stored and all earlier checkpoints are out, per stream or for the whole sync. Prevents a restart from skipping unsaved rows.
- **Collect source progress**: [`airbyte-cdk/bulk/core/extract/src/main/kotlin/io/airbyte/cdk/read/StateManager.kt:17`](https://github.com/airbytehq/airbyte/blob/ab668d2438f7cbf1a170860bb70e6c143c0c05ff/airbyte-cdk/bulk/core/extract/src/main/kotlin/io/airbyte/cdk/read/StateManager.kt#L17) (upstream) `StateManager`. Keeps pending progress per stream or shared across streams, attaches row counts and emits a checkpoint only when something is new.
- Use it to: sync data and resume after failure; commit a checkpoint only after rows are saved; build a data source connector
- Needs: JVM; Kotlin coroutines
- Change: Elastic License 2.0: run Airbyte as its own service and use its API or connectors. Do not copy the code; reuse the ordering rule in your own loader.
- Watch out: Checkpoints must be all global or all per stream; mixing them raises an error. A checkpoint without a source row count is rejected. Needs Kotlin, coroutines and Micronaut-style injection.

### firecrawl/firecrawl

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/firecrawl/firecrawl)

Web scraping and crawling service that fetches pages with several engines and returns markdown or structured data.

- **Safe scraping connection**: [`apps/api/src/scraper/scrapeURL/engines/utils/safeFetch.ts:161`](https://github.com/firecrawl/firecrawl/blob/25528c1c5e872a67638ddabebeffc331f6d77db2/apps/api/src/scraper/scrapeURL/engines/utils/safeFetch.ts#L161) (upstream) `getSecureDispatcher`. Rejects private IP addresses written in the URL on every hop, then checks the address the socket really connected to, which also catches DNS tricks. Gives each caller its own cookie jar.
- **Per-team job limits**: [`apps/api/src/lib/concurrency-limit.ts:201`](https://github.com/firecrawl/firecrawl/blob/25528c1c5e872a67638ddabebeffc331f6d77db2/apps/api/src/lib/concurrency-limit.ts#L201) (upstream) `pushConcurrencyLimitedJobs`. Keeps waiting jobs in Redis with an expiry on both the queue entry and the job data, so abandoned jobs clear themselves.
- Use it to: crawl a website into markdown; block private addresses while scraping; limit parallel scrape jobs per team; respect robots.txt
- Needs: Redis; undici; Node.js; queue and browser services from the repo
- Change: AGPL-3.0: run it as a separate service or use the hosted API; do not copy the code into a closed product.
- Watch out: The address check runs after the connection opens. With a proxy set, the socket's address is the proxy's, so the target is checked only when the URL holds a literal IP. Up to 5000 redirects are followed. A failed robots.txt fetch is treated as an empty file, so everything is allowed.

### merge-api/merge-python-client

**Reference only** · `Merge SDK licence` · link only · [upstream](https://github.com/merge-api/merge-python-client)

Generated Python client for Merge's hosted unified API. All the data mapping happens on Merge's servers.

- **Retry delay and request loop**: [`src/merge/core/http_client.py:99`](https://github.com/merge-api/merge-python-client/blob/f240f08498ae520c9699b45d522b5db9008712b6/src/merge/core/http_client.py#L99) (upstream) `_retry_timeout`. Uses Retry-After, then the rate-limit reset header, then growing delays with jitter, with a cap. The client retries 408, 409, 429 and 5xx, twice by default, and hides secret headers in logs.
- Use it to: read HR, ATS or accounting data through one API; retry API calls using rate-limit headers
- Needs: httpx; pydantic; Merge account
- Change: Use the pip package with a Merge account; the SDK licence does not allow general copying.
- Watch out: The retry-after-ms value is compared as a string with a number; the error is swallowed, so that header is ignored. Retries also apply to writes. Streaming requests are not retried. I found webhook receiver settings calls but no webhook signature helper in the file names I listed.

### meta/facebook-python-business-sdk

**Reference only** · `Meta Platform licence` · link only · [upstream](https://github.com/meta/facebook-python-business-sdk)

Python SDK for Meta's marketing APIs: mostly generated object classes over a small request layer.

- **Clean and hash customer data**: [`facebook_business/adobjects/serverside/normalize.py:35`](https://github.com/meta/facebook-python-business-sdk/blob/71a8e11d4c46c961f6b41a9391dc885258252eaa/facebook_business/adobjects/serverside/normalize.py#L35) (upstream) `Normalize`. Cleans emails, phones, cities, countries and birth dates field by field before SHA-256, and leaves values that already look hashed alone so they are not hashed twice.
- **Chunked video upload**: [`facebook_business/video_uploader.py:180`](https://github.com/meta/facebook-python-business-sdk/blob/71a8e11d4c46c961f6b41a9391dc885258252eaa/facebook_business/video_uploader.py#L180) (upstream) `VideoUploadTransferRequestManager`. Lets the server choose each next byte range and, on the wrong-offset error, moves to the offset it returns.
- Use it to: send Meta Conversions API events; hash customer data for ad matching; upload a video to Meta ads
- Needs: requests; pycountry; six; curlify for debug
- Change: Meta's platform licence: install facebook-business and use it only with Meta's services; do not copy the code into other work.
- Watch out: A transient upload error is retried every second with no limit. The general call method has no retry. Batch execute returns a new batch of unanswered calls that the caller must run. Debug mode prints full curl commands, which can expose tokens.

### NangoHQ/nango

**Reference only** · `Elastic-2.0` · link only · [upstream](https://github.com/NangoHQ/nango)

Self-hostable service that keeps customer OAuth connections and refreshes their tokens for many providers.

- **Token refresh with locking**: [`packages/shared/lib/services/connections/credentials/refresh.ts:208`](https://github.com/NangoHQ/nango/blob/65fa432f17ff4f36b80e17a79b17ed272d50c311/packages/shared/lib/services/connections/credentials/refresh.ts#L208) (upstream) `refreshCredentialsIfNeeded`. Joins identical refreshes inside one process, takes a lock across processes, then reads the connection again so a waiting worker uses the new token instead of spending the refresh token twice. A caller above it applies a cool-down after failures.
- **Lock used by the refresh**: [`packages/kvstore/lib/Locking.ts:7`](https://github.com/NangoHQ/nango/blob/65fa432f17ff4f36b80e17a79b17ed272d50c311/packages/kvstore/lib/Locking.ts#L7) (upstream) `Locking`. Small time-limited lock with an acquire timeout; shows the shape needed, see risks.
- Use it to: refresh OAuth tokens for many customers; stop two workers refreshing the same token; store API credentials for customer integrations
- Needs: Postgres; Redis for a shared lock
- Change: Elastic License 2.0: run it as a separate service and call its API. Do not offer it as a hosted service or copy the code. Write your own refresh using the same order: lock, re-read, refresh, save, unlock.
- Watch out: The refresh lock lasts 10 s and release deletes the key without checking the owner, so a slow refresh can lose the lock and then remove another worker's. Some providers (Facebook, Instagram, Threads) refresh only when asked to.

### PipedreamHQ/pipedream

**Reference only** · `Pipedream Source Available` · link only · [upstream](https://github.com/PipedreamHQ/pipedream)

Large set of Node.js connector components plus a small platform library. The components are thin API wrappers; sign-in is handled by Pipedream's service.

- **Path, URL or data URL to stream**: [`platform/lib/file-stream.ts:52`](https://github.com/PipedreamHQ/pipedream/blob/0241cc942c3ae807a6383fe31b340bf2d46268e6/platform/lib/file-stream.ts#L52) (upstream) `getFileStreamAndMetadata`. Checks the address inside the socket's own DNS lookup, so the checked address is the one used. Rejects the host if any address is private and re-checks each redirect.
- **Request helper with OAuth1**: [`platform/lib/axios.ts:120`](https://github.com/PipedreamHQ/pipedream/blob/0241cc942c3ae807a6383fe31b340bf2d46268e6/platform/lib/axios.ts#L120) (upstream) `callAxios`. Cleans the config, gets the OAuth1 signature from a remote signer and gives a short error summary.
- Use it to: turn a file path or URL into a stream; write app connectors for workflows; sign OAuth1 API requests
- Needs: Pipedream platform; axios
- Change: Do not copy: the source-available licence limits use. Use Pipedream itself or its published packages under their terms; write your own version of the DNS-time check.
- Watch out: The private address check misses 6to4 and IPv4-compatible IPv6 forms. Connectors need Pipedream's runtime and managed auth.

### python-gitlab/python-gitlab

**Reference only** · `LGPL-3.0` · link only · [upstream](https://github.com/python-gitlab/python-gitlab)

Python client for GitLab's REST and GraphQL APIs with a shared request layer and object classes.

- **Retry policy**: [`gitlab/utils.py:92`](https://github.com/python-gitlab/python-gitlab/blob/c6bb4aa07aacedfefa4a715a655723f98286c9c6/gitlab/utils.py#L92) (upstream) `Retry`. Obeys Retry-After, then the rate-limit reset time, else doubles a short delay. Can also retry server errors and the 409 'Resource lock' case, which plain clients miss.
- **REST client**: [`gitlab/client.py:849`](https://github.com/python-gitlab/python-gitlab/blob/c6bb4aa07aacedfefa4a715a655723f98286c9c6/gitlab/client.py#L849) (upstream) `http_list`. Returns a lazy page iterator or one page, and warns when results were cut off because only the first page was read.
- Use it to: automate GitLab from Python; list all GitLab results across pages; retry GitLab rate limits
- Needs: requests; gql and httpx for GraphQL
- Change: LGPL-3.0: install python-gitlab and import it as a separate package; do not paste its code into yours. Turn on retry_transient_errors if you want network and 5xx retries.
- Watch out: Only 429 is retried by default. Retry-After must be whole seconds; a date value would raise. list() returns only the first page unless get_all or iterator is set.

### zapier/zapier-platform

**Reference only** · `Zapier Platform terms` · link only · [upstream](https://github.com/zapier/zapier-platform)

Zapier's SDK and CLI for writing integrations. The core wraps HTTP calls, runs checks on results and stores files.

- **File stasher**: [`packages/core/src/tools/create-file-stasher.js:209`](https://github.com/zapier/zapier-platform/blob/b9693a203dbe6260c2a1f90e7f532d90e64948fb/packages/core/src/tools/create-file-stasher.js#L209) (upstream) `createFileStasher`. Accepts a stream, buffer or HTTP response, writes streams of unknown length to a temp file to learn the size, applies limits, then uploads to a presigned address.
- **OAuth1 request signing**: [`packages/core/src/http-middlewares/before/oauth1-sign-request.js:75`](https://github.com/zapier/zapier-platform/blob/b9693a203dbe6260c2a1f90e7f532d90e64948fb/packages/core/src/http-middlewares/before/oauth1-sign-request.js#L75) (upstream) `oauth1SignRequest`. Handles repeated parameters and form bodies in the signature base, which short versions often get wrong.
- Use it to: build a Zapier integration; pass files between apps without filling memory; check that polling triggers return unique ids
- Needs: zapier-platform-core; Zapier account
- Change: Zapier's platform terms apply: use the published zapier-platform packages only to build Zapier integrations; do not copy the code elsewhere.
- Watch out: The redirect guard I read blocks only literal localhost, 127.0.0.1 and ::1, not other private addresses.

### zoom/zoom-sdk-electron

**Skip** · `Custom (see upstream)` · link only · [upstream](https://github.com/zoom/zoom-sdk-electron)

Archived repository with no code: only a changelog, contributors file, licence PDF and a short README.

- Use it to: embed Zoom in an Electron app; find Zoom's current Electron sample
- Change: Nothing to lift. Use Zoom's current SDK from Zoom, under its own terms.
- Watch out: No source files exist upstream. The README says the repo is archived and points to zoom/videosdk-electron-sample, which I did not read.

---
[← SaaS Integrations & Connectors](./README.md) · [All best parts](../../BEST-PARTS.md)
