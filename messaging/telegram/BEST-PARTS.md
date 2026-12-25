# Best Parts: Telegram Bots & Mini Apps

What to reuse from each project, found by reading its code. 5 projects: 3 reuse as is, 1 reference only, 1 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Run a Telegram webhook on any JavaScript server | **grammyjs/grammY** [`src/convenience/webhook.ts:106`](../../messaging/telegram/vendored/grammY/src/convenience/webhook.ts#L106) | Has the widest set of server adapters read here and a constant-time secret check. | Use telegraf/telegraf if you need its scenes and wizards. |
| Multi-step conversations in Node | **telegraf/telegraf** [`src/scenes/context.ts:33`](../../messaging/telegram/vendored/telegraf/src/scenes/context.ts#L33) | Scenes, expiry and wizard steps are part of the core, and concurrent updates share one session. | Use aiogram's QuizScene pattern in Python. |
| Verify Telegram Mini App login | **aiogram/aiogram** [`aiogram/utils/web_app.py:111`](../../messaging/telegram/vendored/aiogram/aiogram/utils/web_app.py#L111) | Short, constant-time and typed; easy to port. | Use aiogram/utils/web_app_signature.py when your service must not hold the bot token. Add an age check in both cases. |
| Python bot with Redis state | **aiogram/aiogram** [`aiogram/fsm/storage/redis.py:27`](../../messaging/telegram/vendored/aiogram/aiogram/fsm/storage/redis.py#L27) | State, data expiry and a per-user lock in one file, under MIT. | python-telegram-bot is a good design reference but is GPL-3.0. |

## Every project

### aiogram/aiogram

**Reuse as is** · `MIT` · [local copy](../../messaging/telegram/examples/aiogram-examples/) · [core code](../../messaging/telegram/vendored/aiogram/) · [upstream](https://github.com/aiogram/aiogram)

Async Telegram framework for Python with routers, a state machine backed by memory or Redis, aiohttp webhooks, scenes and helpers that verify Mini App login data.

- **Mini App login check with the bot token**: [`aiogram/utils/web_app.py:111`](../../messaging/telegram/vendored/aiogram/aiogram/utils/web_app.py#L111) `check_webapp_signature`. Builds the sorted check string, derives the WebAppData key and compares in constant time; safe_parse_webapp_init_data returns typed user data.
- **Mini App check without the bot token**: [`aiogram/utils/web_app_signature.py:16`](../../messaging/telegram/vendored/aiogram/aiogram/utils/web_app_signature.py#L16) `check_webapp_signature`. Verifies Telegram's Ed25519 signature from the bot id alone, so a third-party service needs no bot secret.
- **Redis state storage and per-user lock**: [`aiogram/fsm/storage/redis.py:27`](../../messaging/telegram/vendored/aiogram/aiogram/fsm/storage/redis.py#L27) `RedisStorage`. Separate expiry for state and data; RedisEventIsolation in the same file stops two updates from one user running together.
- **Quiz scene with back and exit**: [`examples/quiz_scene.py:104`](../../messaging/telegram/examples/aiogram-examples/examples/quiz_scene.py#L104) `QuizScene`. A complete multi-step conversation with back, exit and scoring on the scene API.
- Use it to: verify telegram mini app login; telegram bot in python; redis state for telegram bot; telegram webhook in aiohttp; telegram quiz with back button
- Copy with it: `aiogram/fsm/storage/base.py`; `aiogram/webhook/security.py`; `aiogram/webhook/aiohttp_server.py`
- Needs: aiohttp; pydantic; redis (for RedisStorage); cryptography (for the Ed25519 check)
- Change: The two login helpers lift out easily: copy the function and data models. Add an auth_date age check. Use the package for whole bots.
- Watch out: The login checks do not reject old auth_date values, so captured data can be replayed. Webhook background mode answers 200 before the handler finishes, so failures are not retried. The local copy has only examples.

### grammyjs/grammY

**Reuse as is** · `MIT` · [local copy](../../messaging/telegram/vendored/grammY/) · [upstream](https://github.com/grammyjs/grammY)

Telegram bot framework for Node, Deno and edge runtimes, with a middleware tree, long polling, webhook adapters for many servers and lazy session storage.

- **Webhook adapter for many frameworks**: [`src/convenience/webhook.ts:106`](../../messaging/telegram/vendored/grammY/src/convenience/webhook.ts#L106) `webhookCallback`. Compares the secret token in constant time, has a 10-second timeout policy and refuses to mix polling with webhooks.
- **Polling with safe stop and retry**: [`src/bot.ts:639`](../../messaging/telegram/vendored/grammY/src/bot.ts#L639) `withRetries`. Honours retry_after, doubles the wait on network and server errors and can be aborted. The polling loop treats 401 and 409 as fatal and confirms the offset on stop.
- **Session that writes only when touched**: [`src/convenience/session.ts:234`](../../messaging/telegram/vendored/grammY/src/convenience/session.ts#L234) `PropertySession`. Loads on first access, saves only if the value was read or written, and deletes the key when set to null.
- **API client with request transformers**: [`src/core/client.ts:233`](../../messaging/telegram/vendored/grammY/src/core/client.ts#L233) `ApiClient`. Lets middleware change any call, and races the request against upload-stream errors and a timeout.
- Use it to: telegram bot in typescript; telegram webhook on serverless; telegram long polling with retry; telegram session storage
- Copy with it: `src/convenience/frameworks.ts`; `src/composer.ts`; `src/core/error.ts`; `src/core/payload.ts`; `src/context.ts`; `src/core/api.ts`
- Needs: @grammyjs/types; debug; abort-controller; node-fetch
- Change: Install it as a package. Always pass a secret token to webhookCallback and use shared session storage for more than one process.
- Watch out: Without a secret token every webhook request is accepted. On timeout the handler keeps running. Sessions have no lock, so two updates at once can overwrite each other. The local copy lacks src/context.ts and src/core/api.ts, so it cannot build as it is.

### telegraf/telegraf

**Reuse as is** · `MIT` · [local copy](../../messaging/telegram/examples/telegraf-examples/) · [core code](../../messaging/telegram/vendored/telegraf/) · [upstream](https://github.com/telegraf/telegraf)

Telegram bot framework for Node with middleware, sessions, scenes and step-by-step wizards, running over long polling or a webhook.

- **Session shared by concurrent updates**: [`src/session.ts:5`](../../messaging/telegram/vendored/telegraf/src/session.ts#L5) `session`. Updates for the same key share one in-flight read and one object with a reference count, so quick taps do not overwrite each other inside one process.
- **Scene control with expiry**: [`src/scenes/context.ts:33`](../../messaging/telegram/vendored/telegraf/src/scenes/context.ts#L33) `SceneContextScene`. Handles enter, leave and re-enter with a time limit and guards against leaving twice.
- **Wizard steps**: [`src/scenes/wizard/context.ts:20`](../../messaging/telegram/vendored/telegraf/src/scenes/wizard/context.ts#L20) `WizardContextWizard`. Keeps the step cursor in the scene session, so a wizard continues with the next update.
- **Long-polling loop**: [`src/core/network/polling.ts:47`](../../messaging/telegram/vendored/telegraf/src/core/network/polling.ts#L47) `Polling`. Waits for retry_after and treats 401 and 409 as fatal without confirming the offset.
- Use it to: telegram bot scenes; multi-step telegram wizard; telegram session for concurrent updates
- Copy with it: `src/scenes/stage.ts`; `src/scenes/base.ts`; `src/scenes/wizard/index.ts`; `src/composer.ts`; `src/context.ts`
- Needs: @telegraf/types; node-fetch; abort-controller; debug; p-timeout; safe-compare
- Change: Install the package. Pass your own store to session, and set a fixed webhook path and secret token.
- Watch out: The polling offset is confirmed even when a handler threw, so that batch is not redelivered. The default webhook path depends on the Node version, so an upgrade changes it. Session sharing works in one process only. The default error handler sets a failing exit code and rethrows. The local copy has only the README and an examples README.

### python-telegram-bot/python-telegram-bot

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/python-telegram-bot/python-telegram-bot)

Python Telegram framework with an application object, job queue, persistence and a polling loop built on a reusable network retry helper.

- **Cancellable network retry loop**: [`src/telegram/ext/_utils/networkloop.py:44`](https://github.com/python-telegram-bot/python-telegram-bot/blob/b829721b2ba51ed94f54cc42197a6d2c3298302e/src/telegram/ext/_utils/networkloop.py#L44) (upstream) `network_retry_loop`. A stop event cancels the call in progress, server-given waits are honoured and an invalid token ends the loop at once.
- **Any object behind a button**: [`src/telegram/ext/_callbackdatacache.py:106`](https://github.com/python-telegram-bot/python-telegram-bot/blob/b829721b2ba51ed94f54cc42197a6d2c3298302e/src/telegram/ext/_callbackdatacache.py#L106) (upstream) `CallbackDataCache`. Keeps Python objects in an LRU cache and puts only a short id in the button, avoiding Telegram's 64-byte limit; expired buttons give a clear value.
- Use it to: network retry loop in asyncio; large data behind telegram buttons; telegram bot in python
- Needs: httpx
- Change: GPL-3.0: learn the design, do not copy it into closed or permissive code.
- Watch out: The webhook secret is compared with != and a wrong token is written to the debug log. Updates wait in memory after being accepted, so a crash probably loses them (inferred).

### ebertti/awesome-telegram

**Skip** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/ebertti/awesome-telegram)

A README of Telegram links plus small list-checking scripts.

- Use it to: list of telegram bots and libraries
- Watch out: Nothing to copy. No licence was found.

---
[← Telegram Bots & Mini Apps](./README.md) · [All best parts](../../BEST-PARTS.md)
