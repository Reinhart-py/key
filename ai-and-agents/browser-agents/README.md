# Browser & Computer-Use Agents

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/browser-agents/` · **Tags**: `browser`, `computer-use`, `playwright`

Agents that drive browsers and desktops.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| LLM-driven browsing in Python | [browser-use/browser-use](https://github.com/browser-use/browser-use) ([local](vendored/browser-use/)) | Structured actions |
| Natural-language steps beside Playwright | [browserbase/stagehand](https://github.com/browserbase/stagehand) ([local](vendored/stagehand/)) | Mix code and AI |
| Whole-desktop control | [trycua/cua](https://github.com/trycua/cua) ([local](vendored/cua/)) | OS sandboxes and benchmarks |

## How It Works

```mermaid
graph LR
  Goal --> Observe[DOM / screenshot] --> Decide[LLM] --> Act[Click / type]
  Act --> Observe
  Decide -->|risky| Human[Approval]
```

## Dependencies & Prerequisites

- Run in an isolated browser profile; page text is untrusted input
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls ai-and-agents/browser-agents/vendored
cat ai-and-agents/browser-agents/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

5 resources from the source collection, 4 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Browser and computer-use agents

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | LLM-driven browser automation with Playwright, structured actions, memory, and multi-step task execution. | `MIT` | 124.3k | [`vendored/browser-use`](vendored/browser-use/) | **In this repo** |
| [Skyvern-AI/skyvern](https://github.com/Skyvern-AI/skyvern) | Browser workflow automation using vision and DOM understanding, with APIs and self-hosting. | `AGPL-3.0` | 23.8k | - | Link only (licence) |
| [browserbase/stagehand](https://github.com/browserbase/stagehand) | AI browser automation SDK with natural-language actions, structured extraction, and Playwright interoperability. | `MIT` | 26.4k | [`vendored/stagehand`](vendored/stagehand/) | **In this repo** |
| [trycua/cua](https://github.com/trycua/cua) | Computer-use agents with cross-OS sandboxes, drivers, benchmarks, and training or evaluation infrastructure. | `MIT` | 37.0k | [`vendored/cua`](vendored/cua/) | **In this repo** |
| [simular-ai/Agent-S](https://github.com/simular-ai/Agent-S) | Open computer-use agent with GUI grounding, planning, and a private on-device mode. | `Apache-2.0` | 13.3k | [`vendored/Agent-S`](vendored/Agent-S/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
