# Telegram Bots & Mini Apps

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/telegram/` · **Tags**: `telegram`, `bot-api`, `grammy`, `telegraf`, `aiogram`, `typescript`, `python`

Production Telegram bot frameworks (grammY, Telegraf, aiogram) with async webhook & polling examples.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/aiogram-examples/`](./examples/aiogram-examples/) - aiogram 3.x async Python bot examples (`MIT`)
- [`examples/telegraf-examples/`](./examples/telegraf-examples/) - Telegraf Node/TS bot examples (`MIT`)

## When to Use What

| Stack | Recommended Framework | License | Why |
| :--- | :--- | :--- | :--- |
| TypeScript / Node.js / Edge | `grammY` or `Telegraf` | MIT | First-class TypeScript types, middleware, serverless webhooks |
| Python (permissive MIT) | `aiogram` | MIT | Modern asyncio, FSM routers, webhook support |
| Python (copyleft) | `python-telegram-bot` | GPL-3.0 | Mature ecosystem; link/install via pip only if GPL fits |

## How It Works (Architecture)

```mermaid
flowchart LR
  TG["Telegram Bot API"] -->|Webhook HTTPS or Long Polling| Router["aiogram / grammY Router"]
  Router --> Cmd["Command & Callback Handlers"]
  Router --> FSM["Redis/Valkey FSM State"]
```

## Dependencies & Prerequisites

- Bot token from `@BotFather`
- Node.js 18+ or Python 3.10+

## Setup & Quickstart

```bash
# Python async examples (aiogram, MIT)
ls messaging/telegram/examples/aiogram-examples/examples

# TypeScript examples (Telegraf, MIT)
ls messaging/telegram/examples/telegraf-examples/docs/examples
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [grammyjs/grammY](https://github.com/grammyjs/grammY) | `MIT` | TypeScript | 3.8k | The Telegram Bot Framework. |
| [telegraf/telegraf](https://github.com/telegraf/telegraf) | `MIT` | TypeScript | 9.2k | **Vendored** at [`examples/telegraf-examples/`](./examples/telegraf-examples/) - Modern Telegram Bot Framework for Node.js |
| [aiogram/aiogram](https://github.com/aiogram/aiogram) | `MIT` | Python | 6.0k | **Vendored** at [`examples/aiogram-examples/`](./examples/aiogram-examples/) - aiogram is a modern and fully asynchronous framework for Telegram Bot API written in Python using asyncio |
| [python-telegram-bot/python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) | `GPL-3.0` | Python | 29.7k | We have made you a wrapper you can't refuse |
| [ebertti/awesome-telegram](https://github.com/ebertti/awesome-telegram) | `Unlicensed / Check Upstream` | - | 6.4k | Collection great groups, channels, bots and libraries for Telegram |

## Official Docs & Design Resources

- [Telegram Bot API Docs](https://core.telegram.org/bots/api)
<!-- collection:start -->
## Collected Resources

3 resources from the source collection, 2 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Google, Microsoft, and developer platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [python-telegram-bot/python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) | Telegram Bot API client with async support, webhooks, and conversation handlers. | `GPL-3.0` | 29.7k | - | Link only (licence) |

### WhatsApp and chatbot platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [telegraf/telegraf](https://github.com/telegraf/telegraf) | Telegram bot framework with middleware, sessions, inline queries, and webhooks. | `MIT` | 9.2k | [`vendored/telegraf`](vendored/telegraf/) | **In this repo** |
| [grammyjs/grammY](https://github.com/grammyjs/grammY) | Modern Telegram bot framework with typed contexts and plugins. | `MIT` | 3.8k | [`vendored/grammY`](vendored/grammY/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
