# AI Agents, LLM Frameworks, MCP & Local Serving

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/ai-agents/` · **Tags**: `ai-agents`, `mcp`, `vercel-ai-sdk`, `langchain`, `llamaindex`, `ollama`, `vllm`, `dify`, `langflow`

LLM agent frameworks, official MCP reference servers, local inference (Ollama, vLLM, llama.cpp), and visual AI builders (Dify, Flowise, Langflow).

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

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
