# Discord Bots & Slash Commands

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/discord/` · **Tags**: `discord`, `slash-commands`, `bots`, `nodejs`, `python`, `go`, `dotnet`

Discord Gateway & Interaction bot examples across Python (`discord.py`), Go (`discordgo`), JS, and .NET.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/discord-py-examples/`](./examples/discord-py-examples/) - discord.py cogs, slash commands, and views (`MIT`)
- [`examples/discordgo-examples/`](./examples/discordgo-examples/) - discordgo Go bot examples (`BSD-3-Clause`)

## When to Use What

| Language | Recommended SDK | License |
| :--- | :--- | :--- |
| JavaScript / TypeScript | `discord.js` | Apache-2.0 |
| Python | `discord.py` | MIT |
| Go | `discordgo` | BSD-3-Clause |
| C# / .NET | `Discord.Net` | MIT |

## How It Works (Architecture)

```mermaid
flowchart LR
  GW["Discord Gateway WebSocket / Interactions HTTP"] --> Bot["Bot Client"]
  Bot --> Slash["Slash Commands & Modals"]
  Bot --> Events["Guild / Message Listeners"]
```

## Dependencies & Prerequisites

- Discord Application & Bot Token
- Message Content / Guild Intents enabled when needed

## Setup & Quickstart

```bash
ls messaging/discord/examples/discord-py-examples/examples
ls messaging/discord/examples/discordgo-examples/examples
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [discordjs/discord.js](https://github.com/discordjs/discord.js) | `Apache-2.0` | TypeScript | 26.9k | A powerful JavaScript library for interacting with the Discord API |
| [Rapptz/discord.py](https://github.com/Rapptz/discord.py) | `MIT` | Python | 16.2k | **Vendored** at [`examples/discord-py-examples/`](./examples/discord-py-examples/) - An API wrapper for Discord written in Python. |
| [discord-net/Discord.Net](https://github.com/discord-net/Discord.Net) | `MIT` | C# | 3.5k | An unofficial .Net wrapper for the Discord API (https://discord.com/) |
| [bwmarrin/discordgo](https://github.com/bwmarrin/discordgo) | `BSD-3-Clause` | Go | 6.0k | **Vendored** at [`examples/discordgo-examples/`](./examples/discordgo-examples/) - (Golang) Go bindings for Discord |
| [jacc/awesome-discord](https://github.com/jacc/awesome-discord) | `CC-BY-NC-4.0` | - | 543 | 🕹 A curated list of awesome things on Discord. |
<!-- collection:start -->
## Collected Resources

1 resources from the source collection, 1 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Google, Microsoft, and developer platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [discordjs/discord.js](https://github.com/discordjs/discord.js) | Discord bot and API client with gateway events, slash commands, and voice support. | `Apache-2.0` | 26.9k | [`vendored/discord.js`](vendored/discord.js/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
