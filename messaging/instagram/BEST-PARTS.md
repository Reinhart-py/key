# Best Parts: Instagram Platform & Messaging

What to reuse from each project, found by reading its code. 2 projects: 1 reuse as is, 1 adapt.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Log in Instagram business accounts and keep tokens fresh | **amirsarhang/instagram-php-sdk** [`src/Auth/OAuth.php:27`](../../messaging/instagram/examples/instagram-php-sdk/src/Auth/OAuth.php#L27) | Covers the whole code, short token, long token and refresh chain with unit tests. The Python SDK leaves OAuth out on purpose. | On other languages, follow the same four calls and add a state check. |
| Publish images, reels, stories and carousels | **Inoue-AI/Inoue-AI-Instagram-SDK** [`instagram/apis/publishing.py:29`](../../messaging/instagram/vendored/Inoue-AI-Instagram-SDK/instagram/apis/publishing.py#L29) | The only one here that creates containers, polls them and publishes. | In PHP, amirsarhang/instagram-php-sdk has no publishing methods; use its raw get and post and copy this polling logic. |
| Tell expired token, rate limit and permission errors apart | **Inoue-AI/Inoue-AI-Instagram-SDK** [`instagram/exceptions.py:107`](../../messaging/instagram/vendored/Inoue-AI-Instagram-SDK/instagram/exceptions.py#L107) | Maps Meta error codes to separate exception classes ready for retry rules. | In PHP, use GraphException in amirsarhang/instagram-php-sdk and compare errorCode() yourself. |

## Every project

### amirsarhang/instagram-php-sdk

**Reuse as is** · `MIT` · [local copy](../../messaging/instagram/examples/instagram-php-sdk/) · [upstream](https://github.com/amirsarhang/instagram-php-sdk)

Small PHP 8 client for the Instagram API with Instagram Login. It runs the OAuth code to 60-day token flow and wraps comments, direct messages, account and webhook subscription calls over any PSR-18 HTTP client.

- **Instagram Business Login flow**: [`src/Auth/OAuth.php:27`](../../messaging/instagram/examples/instagram-php-sdk/src/Auth/OAuth.php#L27) `OAuth`. Knows the three different hosts involved, posts the code exchange as a form because Instagram refuses JSON there, swaps the short token for a long-lived one, refreshes it, and checks at each step that a token really came back.
- **HTTP client for Graph calls**: [`src/Http/GraphClient.php:31`](../../messaging/instagram/examples/instagram-php-sdk/src/Http/GraphClient.php#L31) `GraphClient`. Works with any PSR-18 client, merges query strings safely, sends the token as a bearer header, and withToken returns a copy so one customer's token cannot leak into another's calls.
- **Graph error object**: [`src/Exception/GraphException.php:24`](../../messaging/instagram/examples/instagram-php-sdk/src/Exception/GraphException.php#L24) `GraphException`. Exposes Meta's error code, subcode, type and trace id with type checks, falls back to the HTTP status when there is no error object, and shortens long bodies in the message.
- Use it to: Instagram business login in PHP; refresh Instagram long-lived token; send Instagram DM from PHP; reply to or hide Instagram comments; subscribe to Instagram webhooks
- Copy with it: `src/Config.php`; `src/Environment.php`; `src/Exception`; `src/Resources`; `src/AttachmentType.php`
- Needs: php >=8.0; php-http/discovery; psr/http-client; psr/http-factory; psr/http-message; a PSR-18 client such as guzzlehttp/guzzle
- Change: Install with composer. Add a state value to loginUrl and check it in your callback. Set the Graph version in Config (default v21.0). Write the webhook receiver yourself: GET challenge reply and X-Hub-Signature-256 check.
- Watch out: loginUrl has no state parameter, so the login has no CSRF protection. TransportException puts the full request URL in its message; the token exchange and refresh URLs carry client_secret and access_token, so a network failure can write secrets to logs. Webhooks.php also puts the token in the query. No retry, no rate limit handling, no paging helper, no post publishing or insights. Unit tests exist and use a mock HTTP client.

### Inoue-AI/Inoue-AI-Instagram-SDK

**Adapt** · `MIT` · [local copy](../../messaging/instagram/vendored/Inoue-AI-Instagram-SDK/) · [upstream](https://github.com/Inoue-AI/Inoue-AI-Instagram-SDK)

Async Python client for the Instagram Graph API on aiohttp and Pydantic. It creates media containers, polls them until processed and publishes images, reels, stories and carousels, and also reads media, comments and insights. A small Go client covers only profile and media reads.

- **Create, wait, publish flow for all Instagram post types**: [`instagram/apis/publishing.py:29`](../../messaging/instagram/vendored/Inoue-AI-Instagram-SDK/instagram/apis/publishing.py#L29) `PublishingAPI`. wait_for_container stops on FINISHED, raises on ERROR or EXPIRED with Meta's reason and times out after 300 s. Carousels wait for each video child before building the parent and enforce 2 to 10 items.
- **Error code to exception mapping**: [`instagram/exceptions.py:107`](../../messaging/instagram/vendored/Inoue-AI-Instagram-SDK/instagram/exceptions.py#L107) `build_api_error`. Separates expired token (190), missing permission (10, 200), rate limit (4, 17, 32) and not found (803), and treats other 5xx replies as server errors, so callers know what to retry.
- Use it to: publish Instagram reel from Python; post Instagram carousel by API; poll Instagram media container status; schedule Instagram posts backend; map Instagram API errors to exceptions
- Copy with it: `instagram/http/session.py`; `instagram/apis/base.py`; `instagram/config.py`; `instagram/models`
- Needs: Python >=3.11; aiohttp; pydantic >=2.5
- Change: Before sending, turn booleans into 'true'/'false' and JSON-encode user_tags and collaborators in publishing.py. Also call wait_for_container before publishing images and the carousel parent. Catch aiohttp and JSON decode errors in session.py, and add retries for rate limits and 5xx.
- Watch out: share_to_feed is passed as a Python bool and user_tags as a list of dicts in the query string; yarl, which aiohttp uses for URLs, raises TypeError for both, so those options should fail (read in code, not run). publish_image, publish_story_image and publish_carousel publish without waiting for the final container. Poll timeout counts only sleep time, not request time. An HTTP error whose JSON has no 'error' key is returned as success. No retry. pyproject points to a tests folder, but the repository has no Python tests, only one Go test file.
- README says otherwise: The quick start publishes a reel with share_to_feed=True, which the code sends as a raw bool that yarl rejects. The README also tells you to run pytest, but there are no Python tests in the repository.

---
[← Instagram Platform & Messaging](./README.md) · [All best parts](../../BEST-PARTS.md)
