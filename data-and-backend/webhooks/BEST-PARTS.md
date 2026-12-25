# Best Parts: Reliable Webhooks & Event Delivery

What to reuse from each project, found by reading its code. 5 projects: 1 reuse as is, 2 adapt, 2 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Verify webhooks you receive | **standard-webhooks/standard-webhooks** [`libraries/javascript/src/index.ts:172`](../../data-and-backend/webhooks/examples/standard-webhooks/libraries/javascript/src/index.ts#L172) | Checks raw bytes, time and signature, supports secret rotation, and has versions for several languages. | The svix/svix-webhooks packages do the same check and also accept svix- headers. |
| Send webhooks to customers from your own Go service | **hookdeck/outpost** [`internal/scheduler/scheduler.go:254`](../../data-and-backend/webhooks/vendored/outpost/internal/scheduler/scheduler.go#L254) | Has separate parts for retries, dead letters, signing and failure alerts under a permissive licence. | Run the svix/svix-webhooks server if you want a ready service with client libraries. Convoy has a restrictive licence. |
| Stop customer URLs from reaching your internal network | **hookdeck/outpost** [`internal/netguard/guard.go:78`](../../data-and-backend/webhooks/vendored/outpost/internal/netguard/guard.go#L78) | Checks the address at connect time, needs only the Go standard library and uses the IANA tables. | Use the delivery client of svix/svix-webhooks in Rust. The URL allowlist in qdrant/qdrant suits a fixed list of allowed hosts. |
| Process each webhook only once | **hookdeck/outpost** [`internal/idempotence/idempotence.go:116`](../../data-and-backend/webhooks/vendored/outpost/internal/idempotence/idempotence.go#L116) | Redis claim per key that also handles two workers running at the same time. | Signature checks in standard-webhooks/standard-webhooks do not stop repeats, so use both. |
| Handle endpoints that keep failing | **svix/svix-webhooks** [`server/svix-server/src/worker.rs:131`](../../data-and-backend/webhooks/vendored/svix-webhooks/server/svix-server/src/worker.rs#L131) | Simple rule: disable only after failures with no success for a set period. | Use the alert part of hookdeck/outpost for warnings before that. Read frain-dev/convoy for a circuit breaker shared by all workers. |
| Test webhooks on your own computer | **hookdeck/hookdeck-cli** [`pkg/listen/proxy/proxy.go:142`](https://github.com/hookdeck/hookdeck-cli/blob/e14e0c5ee987ea53400830ff26c0d6d60330dc57/pkg/listen/proxy/proxy.go#L142) (upstream) | Installable tool that forwards events to localhost and reconnects by itself. Needs a Hookdeck account. | Sign a sample request with standard-webhooks/standard-webhooks if you only need to test your handler. |

## Every project

### standard-webhooks/standard-webhooks

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/webhooks/examples/standard-webhooks/) · [upstream](https://github.com/standard-webhooks/standard-webhooks)

A shared format for signing webhooks, with small libraries in several languages. The signature covers the message id, the time and the exact body bytes.

- **JavaScript sign and verify**: [`libraries/javascript/src/index.ts:172`](../../data-and-backend/webhooks/examples/standard-webhooks/libraries/javascript/src/index.ts#L172) `Webhook`. Works on raw bytes, rejects messages more than five minutes old or early, and accepts several signatures in one header so secrets can be rotated.
- **Python sign and verify**: [`libraries/python/standardwebhooks/webhooks.py:86`](../../data-and-backend/webhooks/examples/standard-webhooks/libraries/python/standardwebhooks/webhooks.py#L86) `Webhook`. Same rules using only the standard library, with hmac.compare_digest for the comparison. Refuses an empty secret.
- **Go sign and verify**: [`libraries/go/webhook.go:71`](../../data-and-backend/webhooks/examples/standard-webhooks/libraries/go/webhook.go#L71) `Verify`. About 200 lines on the standard library with clear named errors.
- **Public key variant**: [`libraries/javascript/src/index.ts:282`](../../data-and-backend/webhooks/examples/standard-webhooks/libraries/javascript/src/index.ts#L282) `WebhookAsymmetric`. Checks Ed25519 signatures against a list of trusted keys, so receivers never hold a secret that could forge messages.
- Use it to: verify incoming webhooks; sign outgoing webhooks; rotate webhook secrets; public key webhook signatures
- Copy with it: `libraries/javascript/src/timing_safe_equal.ts`
- Needs: @noble/hashes, @noble/ed25519 and @scure/base (JavaScript); cryptography (Python, only for public keys)
- Change: Install the package for your language and pass the raw request body, before any JSON parsing. Store message ids yourself to drop repeats.
- Watch out: Verification does not remember message ids, so a replay inside five minutes still passes. The JavaScript timingSafeEqual ignores the offset of a sliced buffer; it is fine for how the library calls it, but do not reuse it for Node Buffer slices.

### hookdeck/outpost

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/webhooks/vendored/outpost/) · [upstream](https://github.com/hookdeck/outpost)

Go service that delivers events to customer webhooks and queues. It handles retries, signing, failure alerts and protection against calls to internal networks.

- **Guard for user-supplied URLs**: [`internal/netguard/guard.go:78`](../../data-and-backend/webhooks/vendored/outpost/internal/netguard/guard.go#L78) `DialContext`. Checks each address just before the socket connects, so a changed DNS answer cannot slip through. Uses tables copied from the IANA registries and plugs into a normal http.Transport.
- **Run once per key**: [`internal/idempotence/idempotence.go:116`](../../data-and-backend/webhooks/vendored/outpost/internal/idempotence/idempotence.go#L116) `Exec`. Claims a key in Redis with a unique token, waits if another worker holds it, clears only its own claim, and handles a panic in your callback.
- **Delayed task runner**: [`internal/scheduler/scheduler.go:254`](../../data-and-backend/webhooks/vendored/outpost/internal/scheduler/scheduler.go#L254) `Monitor`. Takes a free slot before receiving, backs off failed tasks, moves repeat failures to a dead-letter queue, and lets running tasks finish on shutdown.
- **Failure alerts**: [`internal/alert/evaluator.go:139`](../../data-and-backend/webhooks/vendored/outpost/internal/alert/evaluator.go#L139) `Evaluate`. Turns each delivery result into plain signals: which failure threshold was crossed and whether retries ran out. Leaves the action to the caller.
- Use it to: block requests to private networks in Go; process each message once with Redis; delayed retry queue on Redis; sign webhooks with custom formats; alert when an endpoint keeps failing
- Copy with it: `internal/netguard/iana.go`; `internal/netguard/allowlist.go`; `internal/netguard/errors.go`
- Needs: Go standard library (netguard); go-redis and OpenTelemetry (idempotence); the internal rsmq package (scheduler)
- Change: Copy the netguard folder as is and set its DialContext on your transport. For Exec, swap the internal Redis wrapper for your client. Set the claim timeout longer than your slowest job.
- Watch out: The default claim lasts five seconds and is not renewed, so slower work can run twice. The guard does not apply when a forward proxy is used. The exponential backoff in internal/backoff has no random part or default cap.

### svix/svix-webhooks

**Adapt** · `MIT` · [local copy](../../data-and-backend/webhooks/vendored/svix-webhooks/) · [upstream](https://github.com/svix/svix-webhooks)

Webhook sending service: a Rust server plus client libraries for many languages. The server signs messages, delivers them with retries and turns off endpoints that fail for too long.

- **Delivery client that blocks private addresses**: [`server/svix-server/src/core/webhook_http_client.rs:681`](../../data-and-backend/webhooks/vendored/svix-webhooks/server/svix-server/src/core/webhook_http_client.rs#L681) `NonLocalDnsResolver`. Checks addresses inside the resolver used for the connection itself, so a DNS answer cannot change between check and use. Also keeps only a limited part of each response body and retries once if the failure was very fast.
- **When to disable a failing endpoint**: [`server/svix-server/src/worker.rs:131`](../../data-and-backend/webhooks/vendored/svix-webhooks/server/svix-server/src/worker.rs#L131) `process_endpoint_failure`. Remembers the first failure in the cache and disables only after an unbroken failing period, so one bad day does not switch a customer off.
- **API client retries in Go**: [`go/internal/svix_http_client.go:139`](../../data-and-backend/webhooks/vendored/svix-webhooks/go/internal/svix_http_client.go#L139) `executeRequestWithRetries`. Short loop that rewinds the request body, retries server errors and 423, and stops when the caller has cancelled.
- Use it to: send webhooks to customer URLs safely; block private network requests in Rust; disable webhook endpoints that keep failing; call the Svix API from Go
- Needs: hyper, hyper-openssl, hickory-resolver and ipnet (delivery client); Go standard library (Go client)
- Change: For a full webhook service, run the server. To reuse only the delivery client, copy its file and replace the crate config types. For checking signatures, use the standard-webhooks library, which the JavaScript package already wraps.
- Watch out: When an HTTP proxy is set, the target name goes to the proxy, so the private address check on names must happen there. TLS checks can be turned off by a setting. The Go retry loop sleeps without watching for cancellation.

### frain-dev/convoy

**Reference only** · `Elastic-style proprietary` · link only · [upstream](https://github.com/frain-dev/convoy)

Webhook gateway in Go that receives, signs, retries and delivers events. The parts read are its shared circuit breaker and its signature header builder.

- **Circuit breaker shared by all workers**: [`pkg/circuit_breaker/circuit_breaker_manager.go:205`](https://github.com/frain-dev/convoy/blob/b5fcc2781443c37d038d05660c1e171c0f3232c8/pkg/circuit_breaker/circuit_breaker_manager.go#L205) (upstream) `sampleStore`. One worker at a time samples recent results for every endpoint and stores open, half-open or closed state, so all workers agree. An endpoint with no record is allowed through.
- **Signature header with several secrets**: [`pkg/signature/signature.go:58`](https://github.com/frain-dev/convoy/blob/b5fcc2781443c37d038d05660c1e171c0f3232c8/pkg/signature/signature.go#L58) (upstream) `ComputeHeaderValue`. Puts a timestamp and one signature per active secret and scheme version in the header, so receivers keep working while a secret is replaced.
- Use it to: stop sending to failing endpoints; rotate webhook signing secrets; webhook gateway
- Needs: Go; Redis or PostgreSQL (breaker state)
- Change: Do not copy: the licence is not open source. Run it as a separate service if its terms suit you, or write the breaker pattern yourself.
- Watch out: The breaker reacts only at the next sample, so calls continue to a failing endpoint until then. If its store cannot be reached, the check returns an error instead of letting the call through.

### hookdeck/hookdeck-cli

**Reference only** · `Apache-2.0` · link only · [upstream](https://github.com/hookdeck/hookdeck-cli)

Command line tool in Go that receives webhooks through Hookdeck over a WebSocket and forwards them to a local server.

- **Reconnect loop**: [`pkg/listen/proxy/proxy.go:142`](https://github.com/hookdeck/hookdeck-cli/blob/e14e0c5ee987ea53400830ff26c0d6d60330dc57/pkg/listen/proxy/proxy.go#L142) (upstream) `canConnect`. Gives up after a set number of tries only if it never connected; after one success it keeps trying. Resets the wait after each good connection and stops at once when access was refused.
- **Clean versus dropped connections**: [`pkg/websocket/client.go:245`](https://github.com/hookdeck/hookdeck-cli/blob/e14e0c5ee987ea53400830ff26c0d6d60330dc57/pkg/websocket/client.go#L245) (upstream) `closeForReconnect`. A deliberate stop sends a normal close so the server drops the session, while a reconnect closes without one so the server keeps the session for a short time.
- Use it to: forward webhooks to localhost; command line tool that stays connected; WebSocket client with reconnect in Go
- Needs: Go; github.com/gorilla/websocket; a Hookdeck account
- Change: Install the tool to test webhooks locally. For your own client, use the reconnect rules as a guide; the server side is Hookdeck's own service and is not in this code.
- Watch out: The reconnect wait has no random part, so many clients dropped together return together. It only works with the Hookdeck service.

---
[← Reliable Webhooks & Event Delivery](./README.md) · [All best parts](../../BEST-PARTS.md)
