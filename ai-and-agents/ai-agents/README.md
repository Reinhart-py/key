# AI Agents, LLM Frameworks, MCP & Local Serving

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/ai-agents/` · **Tags**: `ai-agents`, `mcp`, `vercel-ai-sdk`, `langchain`, `llamaindex`, `ollama`, `vllm`, `dify`, `langflow`

LLM agent frameworks, official MCP reference servers, local inference (Ollama, vLLM, llama.cpp), and visual AI builders (Dify, Flowise, Langflow).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/mcp-reference-servers/`](./examples/mcp-reference-servers/) - Official MCP reference servers: `memory`, `filesystem`, `time` (`MIT`/`Apache-2.0`)
- [`examples/vercel-ai-tool-agent.ts`](./examples/vercel-ai-tool-agent.ts) - Vercel AI SDK tool-calling agent blueprint
- [`configs/docker-compose.ollama.yml`](./configs/docker-compose.ollama.yml) - Local Ollama LLM server Compose config (`MIT`)

## When to Use What

| Layer | Top Picks | License | Best For |
| :--- | :--- | :--- | :--- |
| **TypeScript Agents & Streaming UI** | `Vercel AI SDK` | Apache-2.0 | Tool calling, structured output, React streaming |
| **Python Orchestration / RAG** | `LangChain` / `LlamaIndex` | MIT | Multi-step workflows, RAG pipelines |
| **Tool Standardization** | `MCP Servers` | MIT / Apache-2.0 | Connecting agents to files, DBs, memory, APIs |
| **Local LLM Serving** | `Ollama` / `vLLM` / `llama.cpp` | MIT / Apache-2.0 | Private/offline inference & GPU batch serving |
| **Visual Builders** | `Langflow` (MIT) / `Dify` / `Flowise` | MIT / Modified Apache | Drag-and-drop prompt & agent flows |

## How It Works (Architecture)

```mermaid
flowchart LR
  User["User Prompt"] --> Agent["Agent Runtime (Vercel AI / LangChain)"]
  Agent --> LLM["Cloud API or Ollama / vLLM"]
  Agent --> MCP["MCP Reference Servers (Filesystem / Memory / Time)"]
```

## Dependencies & Prerequisites

- Node.js 20+ or Python 3.11+
- Docker (optional for Ollama)

## Setup & Quickstart

```bash
# Run local Ollama OpenAI-compatible server
docker compose -f ai-and-agents/ai-agents/configs/docker-compose.ollama.yml up -d

# Explore official MCP reference servers
ls ai-and-agents/ai-agents/examples/mcp-reference-servers/src
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [ianwieds/awesome-ai-agents](https://github.com/ianwieds/awesome-ai-agents) | `CC0-1.0` | - | 11 | A curated list of AI agent frameworks, coding agents, browser agents, tools, platforms and research. |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | `MIT` | Python | 151.1k | The agent engineering platform. |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | `MIT` | Python | 53.3k | LlamaIndex is the document processing platform for AI |
| [vercel/ai](https://github.com/vercel/ai) | `Apache-2.0` | TypeScript | 28.7k | The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library ... |
| [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | `MIT` | C# | 28.9k | Integrate cutting-edge LLM technology quickly and easily into your apps |
| [ollama/ollama](https://github.com/ollama/ollama) | `MIT` | Go | 191.0k | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models. |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | `Apache-2.0` | Python | 99.3k | A high-throughput and memory-efficient inference and serving engine for LLMs |
| [huggingface/transformers](https://github.com/huggingface/transformers) | `Apache-2.0` | Python | 170.1k | 🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in text, v... |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | `MIT` | C++ | 140.2k | LLM inference in C/C++ |
| [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | `MIT` | Jupyter Notebook | 78.6k | Examples and guides for using the OpenAI API |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | `MIT / Apache-2.0` | TypeScript | 93.1k | **Vendored** at [`examples/mcp-reference-servers/`](./examples/mcp-reference-servers/) - Model Context Protocol Reference Servers |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | `MIT` | - | 99.5k | A collection of MCP servers. |
| [langgenius/dify](https://github.com/langgenius/dify) | `Dify Open Source (Modified Apache-2.0)` | Python | 163.5k | Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative works... |
| [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise) | `Apache-2.0 / EE License` | TypeScript | 55.6k | Build AI Agents, Visually |
| [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | `MIT` | Python | 157.4k | Langflow is a powerful tool for building and deploying AI-powered agents and workflows. |
<!-- collection:start -->
## Collected Resources

27 resources from the source collection, 25 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Event-driven, serverless, and multi-tenant systems

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [temporalio/temporal](https://github.com/temporalio/temporal) | Durable workflow engine with Go, Java, TypeScript, Python, and .NET SDKs. Retries, timers, signals, and long-running processes. | `MIT` | 25.3k | [`vendored/temporal`](../../data-and-backend/architecture-patterns/vendored/temporal/) | **In this repo** |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | TypeScript workflow automation with hundreds of integrations, webhooks, queues, and a visual editor. | `Sustainable Use` | 215.4k | - | Link only (licence) |

### Agent frameworks and orchestration

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | Stateful agent graphs, durable execution, checkpointing, human-in-the-loop interrupts, streaming, and multi-agent supervision. Python and TypeScript. | `MIT` | 46.7k | [`vendored/langgraph`](vendored/langgraph/) | **In this repo** |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | Role-based crews, task delegation, hierarchical processes, tools, memory, and sequential or parallel execution. | `MIT` | 62.2k | [`vendored/crewAI`](vendored/crewAI/) | **In this repo** |
| [microsoft/autogen](https://github.com/microsoft/autogen) | Conversational multi-agent systems, group chat, tool use, code execution, and event-driven agent runtime. | `MIT` | 62.0k | [`vendored/autogen`](vendored/autogen/) | **In this repo**; archived upstream |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | Python and .NET framework for agents and multi-agent workflows, with orchestration, durability, and enterprise integration. | `MIT` | 486 | [`vendored/agent-framework`](vendored/agent-framework/) | **In this repo** |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | Lightweight agents, handoffs, guardrails, sessions, tracing, tools, and multi-agent workflows using the Responses API. | `MIT` | 31.5k | [`vendored/openai-agents-python`](vendored/openai-agents-python/) | **In this repo** |
| [google/adk-python](https://github.com/google/adk-python) | Google’s Agent Development Kit: hierarchical agents, workflow agents, tools, sessions, memory, evaluation, and deployment. | `Apache-2.0` | 22.8k | [`vendored/adk-python`](vendored/adk-python/) | **In this repo** |
| [camel-ai/camel](https://github.com/camel-ai/camel) | Multi-agent role-playing, agent societies, tool use, memory, and research-oriented agent scaling. | `Apache-2.0` | 18.2k | [`vendored/camel`](vendored/camel/) | **In this repo** |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Software-company simulation with product, architect, engineer, and QA roles. Generates code and documents from requirements. | `MIT` | 71.9k | [`vendored/MetaGPT`](vendored/MetaGPT/) | **In this repo**; listed as `geekan/MetaGPT` |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | Type-safe agent framework with structured outputs, dependency injection, tools, retries, and multi-model support. | `MIT` | 21.9k | [`vendored/pydantic-ai`](vendored/pydantic-ai/) | **In this repo** |
| [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | TypeScript agent framework with workflows, memory, tools, evals, tracing, and multi-provider model routing. | `Apache-2.0` | 30.4k | [`vendored/mastra`](vendored/mastra/) | **In this repo** |
| [deepset-ai/haystack](https://github.com/deepset-ai/haystack) | Production pipelines for RAG, agents, tools, routing, memory, and evaluation. | `Apache-2.0` | 27.3k | [`vendored/haystack`](vendored/haystack/) | **In this repo** |
| [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | Multi-language SDK for agents, plugins, planners, memory, and enterprise LLM integration across Python, .NET, and Java. | `MIT` | 28.9k | [`vendored/semantic-kernel`](vendored/semantic-kernel/) | **In this repo** |
| [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) | Official Python SDK for Claude Agent workflows, tools, permissions, sessions, and streaming. | `MIT` | 8.9k | [`vendored/claude-agent-sdk-python`](vendored/claude-agent-sdk-python/) | **In this repo** |
| [langgenius/dify](https://github.com/langgenius/dify) | Complete LLM application platform with visual workflows, agents, RAG, tools, observability, and API publishing. | `Apache-2.0 + extra conditions` | 163.7k | - | Link only (licence) |
| [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | Visual builder for agents and workflows with reusable components, APIs, and Python customization. | `MIT` | 157.5k | [`vendored/langflow`](vendored/langflow/) | **In this repo** |
| [vercel/ai](https://github.com/vercel/ai) | TypeScript AI SDK with streaming, structured output, tool calling, agents, and dozens of model providers. | `Apache-2.0` | 28.7k | [`vendored/ai`](vendored/ai/) | **In this repo** |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | OpenAI-compatible proxy and SDK for 100+ providers, routing, fallbacks, budgets, rate limits, caching, and logging. | `MIT` | 65.7k | [`vendored/litellm`](vendored/litellm/) | **In this repo** |
| [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | AI gateway with routing, retries, fallbacks, load balancing, guardrails, caching, and observability. | `MIT` | 13.6k | [`vendored/gateway`](vendored/gateway/) | **In this repo** |

### Protocols, permissions, and sandboxing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | Agent2Agent protocol and SDKs for discovery, task exchange, streaming, and interoperability between agent systems. | `Apache-2.0` | 27.1k | [`vendored/A2A`](vendored/A2A/) | **In this repo** |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | Reference MCP servers for files, Git, databases, fetch, memory, and other tools, plus protocol examples. | `MIT AND Apache-2.0` | 93.1k | [`vendored/servers`](vendored/servers/) | **In this repo** |
| [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Isolated sandboxes for code, commands, files, browsers, and desktops, with APIs and coding-agent examples. | `Apache-2.0` | 18.6k | [`vendored/OpenSandbox`](vendored/OpenSandbox/) | **In this repo** |
| [kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) | Kubernetes controller for isolated, stateful, singleton agent workloads and reinforcement-learning environments. | `Apache-2.0` | 5.0k | [`vendored/agent-sandbox`](vendored/agent-sandbox/) | **In this repo** |
| [humanlayer/humanlayer](https://github.com/humanlayer/humanlayer) | Human-in-the-loop approvals for AI agents across email, Slack, and APIs, with audit trails and access controls. | `Apache-2.0` | 13.1k | [`vendored/humanlayer`](vendored/humanlayer/) | **In this repo** |

### Research and deep-research systems

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher) | Autonomous research agent that plans, searches, scrapes, synthesizes, and generates cited reports. | `Apache-2.0` | 31.3k | [`vendored/gpt-researcher`](vendored/gpt-researcher/) | **In this repo** |
| [langchain-ai/open_deep_research](https://github.com/langchain-ai/open_deep_research) | LangGraph-based deep research with scoped research, parallel sub-agents, reflection, and final report generation. | `MIT` | 12.7k | [`vendored/open_deep_research`](vendored/open_deep_research/) | **In this repo**; archived upstream |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
