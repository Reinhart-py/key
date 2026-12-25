# Best Parts: Meta Platform & Graph Webhooks

What to reuse from each project, found by reading its code. 2 projects: 1 reuse as is, 1 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Send server-side conversion events to Meta | **facebook/facebook-nodejs-business-sdk** [`src/objects/serverside/event-request.js:24`](https://github.com/meta/facebook-nodejs-business-sdk/blob/83321d06ba8c38f7f2a16df5dbaa38cca846c551/src/objects/serverside/event-request.js#L24) (upstream) | The only one here with event normalising, customer data hashing and the events endpoint built in. | In Go, use huandu/facebook and post to the pixel's events edge yourself; you must write the hashing. |
| Call the Graph API from a backend service | **huandu/facebook** [`session.go:551`](../../messaging/meta/examples/facebook-go-sdk/session.go#L551) | No dependencies, removes tokens from network errors, reads all usage headers and supports cancellation. | In Node, or when you need typed ad, campaign and pixel objects, use facebook/facebook-nodejs-business-sdk. |
| Verify a Facebook signed_request | **huandu/facebook** [`app.go:59`](../../messaging/meta/examples/facebook-go-sdk/app.go#L59) | Correct HMAC input, algorithm check and constant-time compare. The Node SDK files read here have no such check. | This is not webhook verification: neither project's code read here checks X-Hub-Signature-256, so write that against the raw request body. |

## Every project

### huandu/facebook

**Reuse as is** · `MIT` · [local copy](../../messaging/meta/examples/facebook-go-sdk/) · [core code](../../messaging/meta/vendored/facebook/) · [upstream](https://github.com/huandu/facebook)

Go Graph API client using only the standard library. An App handles OAuth and signed requests; a Session sends calls to graph.facebook.com, graph-video or graph.instagram.com and returns a map-like Result with typed decoding, paging, batch and usage data.

- **signed_request verification**: [`app.go:59`](../../messaging/meta/examples/facebook-go-sdk/app.go#L59) `ParseSignedRequest`. Computes the HMAC over the still-encoded payload rather than the decoded bytes, rejects any algorithm except HMAC-SHA256 and compares with constant-time hmac.Equal.
- **Graph request core**: [`session.go:551`](../../messaging/meta/examples/facebook-go-sdk/session.go#L551) `sendRequest`. Go puts the full URL in network errors; this strips access_token and input_token from it before returning the error. Also supports context cancellation, bearer header instead of query token, and a swappable HTTP client.
- **Rate limit usage reader**: [`session.go:662`](../../messaging/meta/examples/facebook-go-sdk/session.go#L662) `addUsageInfo`. Parses five separate Meta headers (app, page, ad account, business use case, ads insights) into one struct attached to every result, so you can slow down before being blocked.
- **Page walker**: [`paging_result.go:17`](../../messaging/meta/vendored/facebook/paging_result.go#L17) `PagingResult`. Follows Meta's next/previous links, re-adds appsecret_proof without repeating the token, clears old links before decoding so the last page does not loop, and stops on an empty page.
- Use it to: call Facebook Graph API from Go; verify Facebook signed_request; exchange Facebook token for long-lived token; walk Graph API pages in Go; read Meta rate limit usage headers
- Copy with it: `api.go`; `app.go`; `session.go`; `params.go`; `result.go`; `error.go`; `paging_result.go`; `batch_result.go`; `conversion.go`; `filedata.go`
- Change: Import github.com/huandu/facebook/v2 rather than copying. Set Session.Version (empty by default, so calls are unversioned), give it an http.Client with a timeout (the default client has none), call UseAuthorizationHeader, and set Instagram=true for Instagram Login tokens. Check the OAuth state value yourself.
- Watch out: No retry or back-off; it only reports usage. The appsecret_proof cache is written without a lock, so sharing a new Session between goroutines is a data race. Validate puts the full access token in its error text. MakeParams returns nil for the whole struct if one pointer field is nil and lacks omitempty. A nil value in a multipart upload would panic. go.mod says Go 1.13 but the code uses url.Values.Has and StructField.IsExported from Go 1.17. The signed request test skips itself without real credentials.

### facebook/facebook-nodejs-business-sdk

**Reference only** · `Meta Platform SDK License` · link only · [upstream](https://github.com/meta/facebook-nodejs-business-sdk)

Flow/Babel client for the Marketing API, mostly generated object classes over a small axios core. The hand-written part is src/objects/serverside: it normalises and SHA-256 hashes customer fields, builds Conversions API requests and sends them in batches.

- **Conversions API request: normalises every event, adds the app secret proof and posts to the pixel**: [`src/objects/serverside/event-request.js:24`](https://github.com/meta/facebook-nodejs-business-sdk/blob/83321d06ba8c38f7f2a16df5dbaa38cca846c551/src/objects/serverside/event-request.js#L24) (upstream) `EventRequest`. Signs the access token with HMAC-SHA256 (appsecret_proof) when an app secret is set, carries test_event_code and offline upload fields, and accepts your own HTTP client through http_service.
- **Bulk event sender with a limit on parallel requests**: [`src/objects/serverside/batch-processor.js:14`](https://github.com/meta/facebook-nodejs-business-sdk/blob/83321d06ba8c38f7f2a16df5dbaa38cca846c551/src/objects/serverside/batch-processor.js#L14) (upstream) `BatchProcessor`. Slices events by batch size, clones the request settings for each slice and waits for each group of parallel requests before starting the next. Generator versions let the caller handle each group.
- Use it to: send Meta Conversions API events from Node; hash customer data for Meta ads; manage Facebook ads from JavaScript; batch server-side pixel events; paginate Marketing API results
- Needs: axios; capi-param-builder-nodejs; js-sha256; currency-codes; iso-3166-1; email-validator
- Change: Install the npm package instead of copying source: the licence only grants use with Facebook services. Pass crash_log=false when you call FacebookAdsApi.init yourself; EventRequest does not offer that switch, so call CrashReporter.disable() if you do not want reports sent. Add your own retry around execute().
- Watch out: Every new EventRequest calls FacebookAdsApi.init, which replaces the global default API token and registers an uncaughtException handler that can send SDK crash reports to Meta: risky with several tenants in one process. cloneWithoutEvents drops app_secret and http_service, so BatchProcessor.processEvents sends without appsecret_proof. File upload looks broken: src/http.js deletes options.data whenever files or multipart are used, so VideoUploader would post an empty body; its status checker also reads a promise without awaiting it. FacebookAdsApiBatch puts the constructor callback at index 0, which shifts all per-call callbacks, and does not URL-encode values. No automatic retry of failed events.

---
[← Meta Platform & Graph Webhooks](./README.md) · [All best parts](../../BEST-PARTS.md)
