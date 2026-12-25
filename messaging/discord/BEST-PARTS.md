# Best Parts: Discord Bots & Slash Commands

What to reuse from each project, found by reading its code. 5 projects: 4 reuse as is, 1 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Call the Discord REST API safely from JavaScript | **discordjs/discord.js** [`packages/rest/src/lib/handlers/SequentialHandler.ts:26`](../../messaging/discord/vendored/discord.js/packages/rest/src/lib/handlers/SequentialHandler.ts#L26) | Handles bucket hashes, global limits and hidden sub-limits. | Use Rapptz/discord.py in Python, bwmarrin/discordgo in Go and discord-net/Discord.Net in C#. |
| Verify Discord interactions sent over HTTP | **bwmarrin/discordgo** [`interactions.go:625`](../../messaging/discord/vendored/discordgo/interactions.go#L625) | One small function that also restores the request body. | For a bot connected by gateway no check is needed; use discord.js or discord.py. |
| Buttons that keep working after a restart | **Rapptz/discord.py** [`examples/views/persistent.py:40`](../../messaging/discord/examples/discord-py-examples/examples/views/persistent.py#L40) | Stores the needed id in the button itself and checks the clicker. | In discord.js, handle the custom id in the interaction event yourself. |
| Start a new bot with command and event folders | **discordjs/discord.js** [`packages/create-discord-bot/template/TypeScript/src/util/loaders.ts:21`](../../messaging/discord/vendored/discord.js/packages/create-discord-bot/template/TypeScript/src/util/loaders.ts#L21) | A complete small template that is present locally. | Start from the discord.py examples if you work in Python. |

## Every project

### bwmarrin/discordgo

**Reuse as is** · `BSD-3-Clause` · [local copy](../../messaging/discord/examples/discordgo-examples/) · [core code](../../messaging/discord/vendored/discordgo/) · [upstream](https://github.com/bwmarrin/discordgo)

Go bindings for the Discord REST and gateway APIs, with an Ed25519 checker for HTTP interactions and a mutex-based limiter. The local folder holds only examples.

- **Signature check for HTTP interactions**: [`interactions.go:625`](../../messaging/discord/vendored/discordgo/interactions.go#L625) `VerifyInteraction`. Checks key and signature length, verifies timestamp plus body and restores the request body so the handler can still read it.
- **Per-bucket rate limiter**: [`ratelimit.go:21`](../../messaging/discord/vendored/discordgo/ratelimit.go#L21) `RateLimiter`. Uses the server's Date header to correct clock skew and has a special limit for reactions.
- **REST call with retry**: [`restapi.go:196`](../../messaging/discord/vendored/discordgo/restapi.go#L196) `RequestWithLockedBucket`. Waits on 429, retries server errors up to a limit and releases the bucket with the response headers.
- Use it to: verify discord interaction webhook; discord bot in go; discord rate limiter in go
- Copy with it: `structs.go`; `endpoints.go`; `discord.go`
- Needs: github.com/gorilla/websocket
- Change: VerifyInteraction stands alone: copy it, limit the body size and reject old timestamps. Use the module for full bots.
- Watch out: VerifyInteraction does not check timestamp age and reads an unlimited body. The limiter sleeps while holding a lock and cannot be cancelled. Server errors are retried with no delay. Buckets are never removed. Debug logging prints the authorization header.

### discord-net/Discord.Net

**Reuse as is** · `MIT` · [local copy](../../messaging/discord/vendored/Discord.Net/) · [upstream](https://github.com/discord-net/Discord.Net)

C# Discord library. The part read is its request queue, which holds, redirects and retries calls by Discord rate-limit bucket.

- **Rate-limit bucket**: [`src/Discord.Net.Rest/Net/Queue/RequestQueueBucket.cs:16`](../../messaging/discord/vendored/Discord.Net/src/Discord.Net.Rest/Net/Queue/RequestQueueBucket.cs#L16) `RequestBucket`. Starts with one request until headers arrive, moves to the real bucket once its hash is known, and respects a per-request timeout and cancel token.
- Use it to: discord bot in c#; discord rate limit in .net
- Needs: .NET
- Change: Install it as a package (RequestBucket is internal, so it cannot be used directly). Set the retry mode per request if you want 502 and timeouts retried.
- Watch out: 502 and timeouts are retried only when the request's retry mode asks for it; other server errors throw. Only the queue was read, not the gateway or command framework.

### discordjs/discord.js

**Reuse as is** · `Apache-2.0` · [local copy](../../messaging/discord/vendored/discord.js/) · [upstream](https://github.com/discordjs/discord.js)

Monorepo of Discord packages: a REST client with rate-limit queues, a sharded gateway client and the main bot library, plus a generator with bot templates.

- **Rate-limit queue per Discord bucket**: [`packages/rest/src/lib/handlers/SequentialHandler.ts:26`](../../messaging/discord/vendored/discord.js/packages/rest/src/lib/handlers/SequentialHandler.ts#L26) `SequentialHandler`. Learns bucket hashes from headers, handles global limits and hidden sub-limits with a second queue, and counts invalid requests to avoid an API ban.
- **Gateway connection with resume**: [`packages/ws/src/ws/WebSocketShard.ts:91`](../../messaging/discord/vendored/discord.js/packages/ws/src/ws/WebSocketShard.ts#L91) `WebSocketShard`. Detects dead heartbeats, picks resume or fresh login from the close code, holds sends under the limit and supports compression.
- **Folder loader for commands and events**: [`packages/create-discord-bot/template/TypeScript/src/util/loaders.ts:21`](../../messaging/discord/vendored/discord.js/packages/create-discord-bot/template/TypeScript/src/util/loaders.ts#L21) `loadStructures`. Loads each file and checks its shape with a predicate, so a bad file is skipped rather than registered.
- Use it to: discord rest rate limit queue; discord gateway websocket reconnect; discord bot command loader; register discord slash commands
- Copy with it: `packages/create-discord-bot/template/TypeScript/src/util/deploy.ts`; `packages/rest/src/lib/handlers/Shared.ts`; `packages/rest/src/lib/utils`; `packages/ws/src/utils`; `packages/util/src`
- Needs: @discordjs/rest; @discordjs/ws; discord-api-types; Node 22+ for the template loader
- Change: Install @discordjs/rest or @discordjs/ws rather than copying. Copy the template for a new bot and add an error reply to interactionCreate.
- Watch out: The local copy lacks the source of rest, ws, core, builders, voice and the main package; only configs and bot templates are there. The template loader needs fs.promises.glob. The template logs command errors but does not answer the user. Rate limits are tracked per process.

### Rapptz/discord.py

**Reuse as is** · `MIT` · [local copy](../../messaging/discord/examples/discord-py-examples/) · [core code](../../messaging/discord/vendored/discord.py/) · [upstream](https://github.com/Rapptz/discord.py)

Async Discord library for Python with a rate-limited HTTP client, gateway, slash commands, UI components and a background-task decorator. The local folder holds its examples.

- **Buttons that work after a restart**: [`examples/views/persistent.py:40`](../../messaging/discord/examples/discord-py-examples/examples/views/persistent.py#L40) `DynamicButton`. Rebuilds the button from a pattern in its custom_id and checks who clicked, so no in-memory view is needed.
- **Background task loop**: [`discord/ext/tasks/__init__.py:138`](../../messaging/discord/vendored/discord.py/discord/ext/tasks/__init__.py#L138) `Loop`. Runs on an interval or at set times of day, corrects clock drift and backs off on connection errors.
- **HTTP client with bucket limits**: [`discord/http.py:515`](../../messaging/discord/vendored/discord.py/discord/http.py#L515) `HTTPClient`. Retries five times on 429 and gateway errors, pauses everything on a global limit and raises on a Cloudflare block instead of looping.
- **Settings panel from selects and a modal**: [`examples/views/settings.py:79`](../../messaging/discord/examples/discord-py-examples/examples/views/settings.py#L79) `ChannelSetting`. A layout with a channel select, option select and number modal that redraws in place.
- Use it to: discord bot in python; discord buttons that survive restart; background task loop in asyncio; discord settings panel; discord rate limit in python
- Copy with it: `discord/backoff.py`; `discord/utils.py`; `discord/errors.py`
- Needs: aiohttp
- Change: Copy the examples and install the package. To lift Loop alone, bring discord/backoff.py and two helpers from discord/utils.py, and replace its other uses of the discord package.
- Watch out: The settings example keeps one global in-memory object for all servers. DynamicButton gives no message when the wrong user clicks. The local copy lacks the whole discord package.

### jacc/awesome-discord

**Skip** · `CC-BY-NC-4.0` · link only · [upstream](https://github.com/jacc/awesome-discord)

A README of links to Discord bots, libraries and communities. It has no code.

- Use it to: list of discord bots and libraries
- Watch out: Nothing to copy. The licence is non-commercial.

---
[← Discord Bots & Slash Commands](./README.md) · [All best parts](../../BEST-PARTS.md)
