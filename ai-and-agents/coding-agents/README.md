# Coding Agents

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/coding-agents/` · **Tags**: `coding-agent`, `cli`, `swe-bench`

Terminal, IDE and autonomous software-engineering agents.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Autonomous issue-to-PR work | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) ([local](vendored/OpenHands/)) | Sandboxed execution |
| IDE agent with approvals | [cline/cline](https://github.com/cline/cline) ([local](vendored/cline/)) | Human-in-the-loop edits |
| Terminal agent internals | [openai/codex](https://github.com/openai/codex) ([local](vendored/codex/)) | Sandbox and approval design |
| Benchmarking | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) ([local](vendored/SWE-agent/)) | Reproducible evaluation |

## How It Works

```mermaid
graph LR
  Task --> Plan --> Edit --> Test
  Test -->|fail| Plan
  Test -->|pass| Review[Human review] --> Merge
```

## Dependencies & Prerequisites

- A model API key and an isolated working copy
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls ai-and-agents/coding-agents/vendored
cat ai-and-agents/coding-agents/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

9 resources from the source collection, 9 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Coding and software engineering agents

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | Autonomous software engineering agent with sandboxed execution, browser use, terminal, file editing, and issue-to-PR workflows. | `MIT` | 96.3k | [`vendored/OpenHands`](vendored/OpenHands/) | **In this repo**; listed as `All-Hands-AI/OpenHands` |
| [cline/cline](https://github.com/cline/cline) | IDE, CLI, and SDK coding agent with file editing, terminal execution, browser control, MCP tools, and human approval. | `Apache-2.0` | 72.3k | [`vendored/cline`](vendored/cline/) | **In this repo** |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | Terminal coding agent with provider flexibility, sessions, tools, and a client/server architecture. | `MIT` | 236.0k | [`vendored/opencode`](vendored/opencode/) | **In this repo**; listed as `sst/opencode` |
| [aaif-goose/goose](https://github.com/aaif-goose/goose) | Local autonomous coding agent with extensions, MCP support, and desktop or CLI operation. | `Apache-2.0` | 58.2k | [`vendored/goose`](vendored/goose/) | **In this repo**; listed as `block/goose` |
| [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | Research-grade agent that turns GitHub issues into patches, with reproducible SWE-bench evaluation. | `MIT` | 21.0k | [`vendored/SWE-agent`](vendored/SWE-agent/) | **In this repo** |
| [openai/codex](https://github.com/openai/codex) | OpenAI’s terminal coding agent with sandboxing, approvals, MCP, and repository-aware workflows. | `Apache-2.0` | 139.9k | [`vendored/codex`](vendored/codex/) | **In this repo** |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | Terminal agent with Gemini models, MCP tools, large context, scripting, and interactive approval modes. | `Apache-2.0` | 110.2k | [`vendored/gemini-cli`](vendored/gemini-cli/) | **In this repo** |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | Pair-programming agent with repository mapping, git-native edits, test execution, and multi-model support. | `Apache-2.0` | 50.6k | [`vendored/aider`](vendored/aider/) | **In this repo** |
| [continuedev/continue](https://github.com/continuedev/continue) | Open-source IDE assistant and coding agent with custom models, rules, tools, and CI integration. | `Apache-2.0` | 36.7k | [`vendored/continue`](vendored/continue/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
