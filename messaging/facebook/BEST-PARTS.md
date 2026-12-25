# Best Parts: Facebook Graph API & Page Integrations

What to reuse from each project, found by reading its code. 4 projects: 1 reuse as is, 1 adapt, 2 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Send Facebook leads to a CRM or sheet | **saizul/meta-lead-ads-sync** [`src/processor.ts:44`](../../messaging/facebook/examples/meta-lead-ads-sync/src/processor.ts#L44) | The only one read here with claims, per-destination retry and crash recovery. | kazimshah39/facebook-leads-to-crm-forwarder shows a PHP flow but has no licence. |
| Verify a Meta webhook signature | **saizul/meta-lead-ads-sync** [`src/signature.ts:21`](../../messaging/facebook/examples/meta-lead-ads-sync/src/signature.ts#L21) | Strict format, constant-time and no dependencies; the same header is used by WhatsApp. | Use pywa for Python. Do not copy the C# sample, which has no check. |
| Read lead data from the Graph API with retries | **saizul/meta-lead-ads-sync** [`src/graph.ts:48`](../../messaging/facebook/examples/meta-lead-ads-sync/src/graph.ts#L48) | Separates temporary Graph codes from permanent ones. | Use mobolic/facebook-sdk in Python after updating its version list and adding retries. |
| Parse signed_request or exchange tokens in Python | **mobolic/facebook-sdk** [`facebook/__init__.py:478`](../../messaging/facebook/examples/facebook-sdk-python/facebook/__init__.py#L478) | One file covers signed requests, paging and token exchange. | See kazimshah39/facebook-leads-to-crm-forwarder for the idea of refreshing before expiry. |
| Send CRM events to the Conversions API | **fbsamples/lead-ads-webhook-sample** [`omni/prjOmniCapi/workers/SignalSender.cs:14`](../../messaging/facebook/examples/lead-ads-webhook-sample/omni/prjOmniCapi/workers/SignalSender.cs#L14) | The only Conversions API sender in this group. | Use it for the payload shape only; hash fields and check responses in your own code. |

## Every project

### saizul/meta-lead-ads-sync

**Reuse as is** · `MIT` · [local copy](../../messaging/facebook/examples/meta-lead-ads-sync/) · [upstream](https://github.com/saizul/meta-lead-ads-sync)

Node service that receives Lead Ads webhooks, checks the signature, fetches each lead from the Graph API and delivers it to one or more destinations, recording per lead which ones succeeded.

- **Idempotent delivery to several destinations**: [`src/processor.ts:44`](../../messaging/facebook/examples/meta-lead-ads-sync/src/processor.ts#L44) `LeadProcessor`. Claims each lead id atomically, records success per destination so a retry sends only to those that failed, and recovers claims left by a crash.
- **Meta signature check**: [`src/signature.ts:21`](../../messaging/facebook/examples/meta-lead-ads-sync/src/signature.ts#L21) `verifySignature`. Works on the raw body, accepts only a strict 64-digit hex value, compares in constant time and reports why it failed.
- **Graph API fetch with error classes**: [`src/graph.ts:48`](../../messaging/facebook/examples/meta-lead-ads-sync/src/graph.ts#L48) `GraphClient`. Knows which Graph codes are temporary, adds appsecret_proof, accepts only numeric ids and has a 15-second timeout.
- **SQLite claim store**: [`src/store/sqlite.ts:33`](../../messaging/facebook/examples/meta-lead-ads-sync/src/store/sqlite.ts#L33) `SqliteStore`. Claims inside BEGIN IMMEDIATE so two processes cannot take the same lead, using Node's built-in SQLite.
- Use it to: facebook lead ads to crm; verify meta webhook signature; idempotent webhook processing; graph api retry; google sheets lead sync
- Copy with it: `src/errors.ts`; `src/retry.ts`; `src/logger.ts`; `src/types.ts`; `src/store`; `src/queue.ts`; `src/webhook.ts`; `src/server.ts`; `src/mapping.ts`
- Needs: Node.js 22.13+ for the SQLite store
- Change: signature.ts and retry.ts lift out alone. Replace the destinations and phone rule with yours. Use the after-processing reply mode if losing an accepted lead is not acceptable.
- Watch out: In the default mode the queue is in memory, so a lead accepted but not yet claimed is lost if the process dies (the README says so). A crash between delivery and saving can send a lead twice. Phone normalising covers Bangladeshi mobile numbers only, per its README.

### mobolic/facebook-sdk

**Adapt** · `Apache-2.0` · [local copy](../../messaging/facebook/examples/facebook-sdk-python/) · [upstream](https://github.com/mobolic/facebook-sdk)

Single-file Python client for the Graph API: get, put and delete objects, walk connections, exchange and debug tokens, and parse signed_request data and login cookies.

- **Signed request parser**: [`facebook/__init__.py:478`](../../messaging/facebook/examples/facebook-sdk-python/facebook/__init__.py#L478) `parse_signed_request`. Restores base64 padding, checks the algorithm name and verifies the HMAC-SHA256 before trusting the data.
- **Graph client with cursor paging and token exchange**: [`facebook/__init__.py:48`](../../messaging/facebook/examples/facebook-sdk-python/facebook/__init__.py#L48) `GraphAPI`. Adds appsecret_proof when a secret is given, pages with a generator and covers extend and debug token calls.
- Use it to: facebook graph api in python; parse facebook signed_request; exchange facebook token for a long-lived one; page through graph api results
- Needs: requests
- Change: Change the default version and the list of allowed versions, use hmac.compare_digest, set a timeout and add retries.
- Watch out: Allowed versions stop at 8.0, the default is 3.1 and the version pattern rejects v10 and later. The signature is compared with !=. The HTTPError branch calls e.read(), which requests errors do not have. No timeout by default. A signed_request without a dot raises ValueError. No tests in the local copy.

### fbsamples/lead-ads-webhook-sample

**Reference only** · `MIT` · [local copy](../../messaging/facebook/examples/lead-ads-webhook-sample/) · [upstream](https://github.com/fbsamples/lead-ads-webhook-sample)

Two C# samples: a small Web API that answers the Lead Ads webhook handshake and echoes the lead id, and a console app that maps CSV rows to Conversions API events and posts them.

- **Conversions API sender**: [`omni/prjOmniCapi/workers/SignalSender.cs:14`](../../messaging/facebook/examples/lead-ads-webhook-sample/omni/prjOmniCapi/workers/SignalSender.cs#L14) `SignalSender`. Serialises an event batch without null fields and posts it to the dataset; the mapper files show how CRM columns become event fields.
- **Webhook handshake**: [`prjFBLeadAds/Controllers/WebhooksController.cs:36`](../../messaging/facebook/examples/lead-ads-webhook-sample/prjFBLeadAds/Controllers/WebhooksController.cs#L36) `VerificationRequest`. Shows the mode, token and challenge exchange in ASP.NET.
- Use it to: send crm events to conversions api; meta conversions api in c#; lead ads webhook handshake
- Needs: .NET; Newtonsoft.Json
- Change: Write a new webhook with a signature check and a lead fetch; use the sender only as a payload guide. Hash personal fields before sending.
- Watch out: The webhook POST has no signature check, reads only the first change and never fetches the lead. The verify token is hard-coded. The sender does not hash personal fields, creates an HttpClient per request and ignores the response status. Settings come from machine-level Windows variables.

### kazimshah39/facebook-leads-to-crm-forwarder

**Reference only** · `No License Declared` · link only · [upstream](https://github.com/kazimshah39/facebook-leads-to-crm-forwarder)

Small PHP webhook that checks the Meta signature, fetches one lead, maps its fields and posts it to a CRM URL. It checks the access token on each lead and exchanges it when it is close to expiry.

- **Token check and early refresh**: [`token_manager.php:155`](https://github.com/kazimshah39/facebook-leads-to-crm-forwarder/blob/a3feecbd8e51a918e8a262df775ce731ca525968/token_manager.php#L155) (upstream) `getValidAccessToken`. Exchanges the token before it expires, because an expired one cannot be exchanged, and keeps using the current one if the exchange fails.
- **Signed webhook entry**: [`index.php:24`](https://github.com/kazimshah39/facebook-leads-to-crm-forwarder/blob/a3feecbd8e51a918e8a262df775ce731ca525968/index.php#L24) (upstream) `hash_equals`. Verifies the raw body with hash_equals before parsing and answers 500 on errors so Meta can retry.
- Use it to: facebook lead webhook in php; refresh facebook token before expiry
- Needs: PHP with curl; Sentry
- Change: No licence is declared, so write your own version. Keep the token in a database or secret store, not in a PHP file.
- Watch out: Reads only the first change, so batched leads are lost. A failed CRM call is only logged and Meta still gets 200, so the lead is not resent. Lead answers are written to the log. The refreshed token is written back into config.php with a regex. Field names are specific to one course business. No dedupe.

---
[← Facebook Graph API & Page Integrations](./README.md) · [All best parts](../../BEST-PARTS.md)
