# Chatbots & Customer Support Platforms

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/chatbots/` · **Tags**: `chatbots`, `support`, `botpress`, `typebot`, `chatwoot`, `rasa`, `omnichannel`

Conversational bot builders (Botpress, Typebot, Rasa) and omnichannel live support (Chatwoot) with vendored Rasa examples.

## What This Category Contains

- [`examples/rasa-examples/`](./examples/rasa-examples/) - Rasa `concertbot` & `formbot` examples (`Apache-2.0`)

## When to Use What

| Platform | License | Best For |
| :--- | :--- | :--- |
| **Botpress** | MIT | Visual conversational AI & NLU bot platform |
| **Rasa** | Apache-2.0 | Deterministic NLU intents, forms, and custom Python actions |
| **Typebot** | FSL-1.1-Apache-2.0 | Embeddable conversational lead-gen & onboarding forms |
| **Chatwoot** | MIT / Enterprise | Omnichannel human-agent inbox (WhatsApp, IG, Web, Email) |

## How It Works (Architecture)

```mermaid
flowchart LR
  Channel["Web / WhatsApp / Telegram"] --> Bot["Botpress / Rasa / Typebot"]
  Bot -->|Resolved| Done["Close Conversation"]
  Bot -->|Needs Human| Inbox["Chatwoot Agent Inbox"]
```

## Dependencies & Prerequisites

- Python 3.10+ (Rasa) or Docker (Chatwoot/Typebot)

## Setup & Quickstart

```bash
# Explore vendored Rasa formbot & concertbot examples
ls ai-and-agents/chatbots/examples/rasa-examples/examples
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [RasaHQ/rasa](https://github.com/RasaHQ/rasa) | `Apache-2.0` | Python | 21.4k | **Vendored** at [`examples/rasa-examples/`](./examples/rasa-examples/) - 💬   Open source machine learning framework to automate text- and voice-based conversations: NLU, dialo... |
| [botpress/botpress](https://github.com/botpress/botpress) | `MIT` | TypeScript | 15.0k | The open-source hub to build & deploy GPT/LLM Agents ⚡️ |
| [baptisteArno/typebot.io](https://github.com/baptisteArno/typebot.io) | `FSL-1.1-Apache-2.0` | TypeScript | 10.8k | 💬 Typebot is a powerful chatbot builder that you can self-host. |
| [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | `MIT / EE License` | Ruby | 41.8k | Open-source live-chat, email support, omni-channel desk. An alternative to Intercom, Zendesk, Salesfor... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
