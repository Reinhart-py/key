# MCP Servers, SDKs & Gateways

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/mcp/` · **Tags**: `mcp`, `tools`, `gateway`, `registry`

Model Context Protocol SDKs, servers, gateways and security tools.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Build a server in TypeScript | [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) ([local](vendored/typescript-sdk/)) | Official SDK |
| Build a server in Python quickly | [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp) ([local](vendored/fastmcp/)) | Decorators and auth helpers |
| Give an agent a browser | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) ([local](vendored/playwright-mcp/)) | Accessibility snapshots |
| Postgres access | [crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp) ([local](vendored/postgres-mcp/)) | Restricted mode |
| Turn stdio into HTTP | [supercorp-ai/supergateway](https://github.com/supercorp-ai/supergateway) ([local](vendored/supergateway/)) | Transport bridge |
| Test a server | [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector) ([local](vendored/inspector/)) | Official debugger |

## How It Works

```mermaid
sequenceDiagram
  Host->>Server: initialize
  Server-->>Host: capabilities
  Host->>Server: tools/list
  Host->>User: Approve call?
  Host->>Server: tools/call
  Server-->>Host: result (untrusted data)
```

## Dependencies & Prerequisites

- Least-privilege credentials, read-only where possible
- Review third-party servers before you install them
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls ai-and-agents/mcp/vendored
cat ai-and-agents/mcp/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

45 resources from the source collection, 40 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Protocols, permissions, and sandboxing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | Reference MCP servers for files, Git, databases, fetch, memory, and other tools, plus protocol examples. | `MIT AND Apache-2.0` | 93.1k | [`vendored/servers`](../ai-agents/vendored/servers/) | **In this repo** |

### SDKs, frameworks, and reference implementations

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) | Official TypeScript server and client SDK. Tools, resources, prompts, stdio, and Streamable HTTP. | `MIT AND Apache-2.0` | 14.0k | [`vendored/typescript-sdk`](vendored/typescript-sdk/) | **In this repo** |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | Official Python SDK with FastMCP integration, sync and async clients, stdio, and HTTP transports. | `MIT` | 25.2k | [`vendored/python-sdk`](vendored/python-sdk/) | **In this repo** |
| [modelcontextprotocol/go-sdk](https://github.com/modelcontextprotocol/go-sdk) | Official Go SDK maintained with Google. | `MIT AND Apache-2.0` | 5.5k | [`vendored/go-sdk`](vendored/go-sdk/) | **In this repo** |
| [modelcontextprotocol/csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk) | Official .NET SDK for servers and clients. | `MIT AND Apache-2.0` | 4.7k | [`vendored/csharp-sdk`](vendored/csharp-sdk/) | **In this repo** |
| [modelcontextprotocol/java-sdk](https://github.com/modelcontextprotocol/java-sdk) | Official Java SDK with Spring integration examples. | `MIT` | 3.8k | [`vendored/java-sdk`](vendored/java-sdk/) | **In this repo** |
| [modelcontextprotocol/rust-sdk](https://github.com/modelcontextprotocol/rust-sdk) | Official Rust SDK for high-performance servers and clients. | `MIT AND Apache-2.0` | 4.3k | [`vendored/rust-sdk`](vendored/rust-sdk/) | **In this repo** |
| [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) | Official community registry and metadata API for publicly accessible MCP servers. | `MIT AND Apache-2.0` | 7.6k | [`vendored/registry`](vendored/registry/) | **In this repo** |
| [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp) | High-level Python framework for building MCP servers and clients with decorators, auth, and deployment helpers. | `Apache-2.0` | 29.1k | [`vendored/fastmcp`](vendored/fastmcp/) | **In this repo**; listed as `jlowin/fastmcp` |
| [mcp-use/mcp-use](https://github.com/mcp-use/mcp-use) | Full-stack TypeScript framework for MCP servers, clients, and MCP Apps for ChatGPT and Claude. | `MIT` | 11.1k | [`vendored/mcp-use`](vendored/mcp-use/) | **In this repo** |

### Clients, gateways, discovery, and hosting

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector) | Official debugging UI for testing tools, resources, prompts, and server behavior. | `MIT AND Apache-2.0` | 11.6k | [`vendored/inspector`](vendored/inspector/) | **In this repo** |
| [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | MCP gateway and registry with federation, virtual servers, auth, rate limiting, and observability. | `Apache-2.0` | 5.1k | [`vendored/mcp-context-forge`](vendored/mcp-context-forge/) | **In this repo** |
| [metatool-ai/metamcp](https://github.com/metatool-ai/metamcp) | MCP aggregator that combines multiple servers into one namespace, with a web UI and API. | `MIT` | 2.8k | [`vendored/metamcp`](vendored/metamcp/) | **In this repo**; archived upstream |
| [docker/mcp-gateway](https://github.com/docker/mcp-gateway) | Docker-based MCP server management, discovery, and isolated execution. | `MIT` | 1.7k | [`vendored/mcp-gateway`](vendored/mcp-gateway/) | **In this repo**; archived upstream |
| [open-webui/mcpo](https://github.com/open-webui/mcpo) | Converts MCP servers into OpenAPI endpoints for clients that only support REST. | `MIT` | 4.5k | [`vendored/mcpo`](vendored/mcpo/) | **In this repo** |
| [supercorp-ai/supergateway](https://github.com/supercorp-ai/supergateway) | Bridges stdio MCP servers to SSE or Streamable HTTP and back. | `MIT` | 3.1k | [`vendored/supergateway`](vendored/supergateway/) | **In this repo** |
| [sparfenyuk/mcp-proxy](https://github.com/sparfenyuk/mcp-proxy) | Proxies between stdio, SSE, and Streamable HTTP transports. | `MIT` | 2.9k | [`vendored/mcp-proxy`](vendored/mcp-proxy/) | **In this repo** |
| [smithery-ai/cli](https://www.npmjs.com/package/@smithery/cli) | CLI for discovering, installing, and running hosted or local MCP servers from the Smithery registry. | - | - | - | **Unavailable**: the listed repo returns 404; link goes to the official source |

### Code, browser, and database servers

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [github/github-mcp-server](https://github.com/github/github-mcp-server) | Official GitHub server for repositories, issues, pull requests, Actions, code search, and security alerts. | `MIT` | 35.5k | [`vendored/github-mcp-server`](vendored/github-mcp-server/) | **In this repo** |
| [gitlab-org/gitlab-mcp](https://docs.gitlab.com/user/model_context_protocol/mcp_server/) | Official GitLab MCP server for projects, issues, merge requests, and repository operations. | - | - | - | **Unavailable**: the listed repo returns 404; link goes to the official source |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Official Playwright browser automation through accessibility snapshots rather than screenshots. | `Apache-2.0` | 41.4k | [`vendored/playwright-mcp`](vendored/playwright-mcp/) | **In this repo** |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Chrome DevTools access for performance traces, network inspection, console, and page automation. | `BSD-3-Clause` | 64.6k | [`vendored/chrome-devtools-mcp`](vendored/chrome-devtools-mcp/) | **In this repo** |
| [supabase/mcp](https://github.com/supabase/mcp) | Official-community Supabase server for database queries, migrations, edge functions, and project management. | `Apache-2.0` | 3.1k | [`vendored/supabase-mcp`](vendored/supabase-mcp/) | **In this repo**; listed as `supabase-community/supabase-mcp` |
| [crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp) | PostgreSQL analysis, index tuning, explain plans, health checks, and safe query execution. | `MIT` | 3.6k | [`vendored/postgres-mcp`](vendored/postgres-mcp/) | **In this repo** |
| [designcomputer/mysql_mcp_server](https://github.com/designcomputer/mysql_mcp_server) | MySQL schema inspection and SQL execution. | `MIT` | 1.4k | [`vendored/mysql_mcp_server`](vendored/mysql_mcp_server/) | **In this repo** |
| [redis/mcp-redis](https://github.com/redis/mcp-redis) | Official Redis server for key inspection, querying, and data management. | `MIT` | 653 | [`vendored/mcp-redis`](vendored/mcp-redis/) | **In this repo** |

### Productivity, communication, and business tools

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [taylorwilsdon/google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp) | Google Drive, Gmail, Calendar, Docs, Sheets, and Tasks through one server. | `MIT` | 3.7k | [`vendored/google_workspace_mcp`](vendored/google_workspace_mcp/) | **In this repo** |
| [korotovsky/slack-mcp-server](https://github.com/korotovsky/slack-mcp-server) | Slack channels, messages, search, threads, and user operations. | `MIT` | 1.9k | [`vendored/slack-mcp-server`](vendored/slack-mcp-server/) | **In this repo** |
| [SaseQ/discord-mcp](https://github.com/SaseQ/discord-mcp) | Discord server, channel, message, and moderation operations. | `MIT` | 666 | [`vendored/discord-mcp`](vendored/discord-mcp/) | **In this repo** |
| [lharries/whatsapp-mcp](https://github.com/lharries/whatsapp-mcp) | WhatsApp message search, sending, and media access through a local bridge. | `MIT` | 7.1k | [`vendored/whatsapp-mcp`](vendored/whatsapp-mcp/) | **In this repo** |
| [stripe/ai](https://github.com/stripe/ai) | Stripe MCP and agent tools for customers, payments, invoices, products, and refunds. | `MIT` | 2.2k | [`vendored/ai`](vendored/ai/) | **In this repo**; listed as `stripe/agent-toolkit` |
| [Shopify/dev-mcp](https://www.npmjs.com/package/@shopify/dev-mcp) | Shopify Dev MCP for documentation search, API schema exploration, and app development. | - | - | - | **Unavailable**: the listed repo returns 404; link goes to the official source |
| [makenotion/notion-mcp-server](https://github.com/makenotion/notion-mcp-server) | Official Notion server for pages, databases, search, comments, and content updates. | `MIT` | 4.8k | [`vendored/notion-mcp-server`](vendored/notion-mcp-server/) | **In this repo** |
| [jerhadf/linear-mcp-server](https://github.com/jerhadf/linear-mcp-server) | Linear issues, projects, teams, comments, and status updates. | `MIT` | 347 | [`vendored/linear-mcp-server`](vendored/linear-mcp-server/) | **In this repo** |
| [sooperset/mcp-atlassian](https://github.com/sooperset/mcp-atlassian) | Jira and Confluence search, issue management, pages, and comments. | `MIT` | 6.2k | [`vendored/mcp-atlassian`](vendored/mcp-atlassian/) | **In this repo** |
| [brave/brave-search-mcp-server](https://github.com/brave/brave-search-mcp-server) | Official Brave Search server for web, news, image, video, and local search. | `MIT` | 1.7k | [`vendored/brave-search-mcp-server`](vendored/brave-search-mcp-server/) | **In this repo** |
| [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) | Web scraping, crawling, search, extraction, and batch jobs. | `MIT` | 8.1k | [`vendored/firecrawl-mcp-server`](vendored/firecrawl-mcp-server/) | **In this repo** |
| [upstash/context7](https://github.com/upstash/context7) | Up-to-date library documentation retrieval for coding agents. | `MIT` | 66.9k | [`vendored/context7`](vendored/context7/) | **In this repo** |

### Cloud, infrastructure, monitoring, and security

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [awslabs/mcp](https://github.com/awslabs/mcp) | Collection of official AWS MCP servers for documentation, cost analysis, infrastructure, databases, and services. | `Apache-2.0` | 10.1k | [`vendored/awslabs-mcp`](vendored/awslabs-mcp/) | **In this repo** |
| [googleapis/mcp-toolbox](https://github.com/googleapis/mcp-toolbox) | Database and cloud tool server with MCP support, connection pooling, auth, and observability. | `Apache-2.0` | 17.4k | [`vendored/mcp-toolbox`](vendored/mcp-toolbox/) | **In this repo**; listed as `googleapis/genai-toolbox` |
| [containers/kubernetes-mcp-server](https://github.com/containers/kubernetes-mcp-server) | Kubernetes and OpenShift resource inspection, pod operations, events, and logs. | `Apache-2.0` | 2.4k | [`vendored/kubernetes-mcp-server`](vendored/kubernetes-mcp-server/) | **In this repo** |
| [getsentry/toolkit](https://github.com/getsentry/toolkit) | Official Sentry server for issues, events, traces, projects, and error analysis. | `FSL-1.1` | 1.0k | - | Link only (licence); listed as `getsentry/sentry-mcp` |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | Security scanner for MCP servers, tool poisoning, prompt injection, and dangerous capabilities. | `Apache-2.0` | 3.4k | [`vendored/agent-scan`](vendored/agent-scan/) | **In this repo**; listed as `invariantlabs-ai/mcp-scan` |
| [eqtylab/mcp-guardian](https://github.com/eqtylab/mcp-guardian) | Policy proxy for approving, denying, and auditing MCP tool calls. | `Apache-2.0` | 205 | [`vendored/mcp-guardian`](vendored/mcp-guardian/) | **In this repo** |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | Full AI interface with MCP client support, tool servers, RAG, users, and role-based access. | `Open WebUI licence` | 162.0k | - | Link only (licence) |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
