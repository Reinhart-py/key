# Best Parts: AI Agents, LLM Frameworks, MCP & Local Serving

What to reuse from each project, found by reading its code. 35 projects: 6 reuse as is, 24 adapt, 5 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Build an agent workflow that survives crashes and waits for people | **langchain-ai/langgraph** [`libs/langgraph/langgraph/pregel/_algo.py:233`](../../ai-and-agents/ai-agents/vendored/langgraph/libs/langgraph/langgraph/pregel/_algo.py#L233) | Saves every round with pending parallel writes, so finished work is kept, and resumes from an interrupt. | Use crewAIInc/crewAI flows for a single machine where SQLite is enough. Use langchain-ai/langchain middleware if you only need approval before tools. |
| Fetch a URL that a user or model supplied | **BerriAI/litellm** [`litellm/litellm_core_utils/url_utils.py:620`](../../ai-and-agents/ai-agents/vendored/litellm/litellm/litellm_core_utils/url_utils.py#L620) | Checks each redirect and pins HTTP to the checked address, which closes the DNS gap that gpt-researcher admits. | Use assafelovic/gpt-researcher url_security.py for a much smaller file. Use microsoft/semantic-kernel for calls built from an OpenAPI spec. |
| Shorten a long agent history without breaking tool calls | **microsoft/semantic-kernel** [`python/semantic_kernel/contents/history_reducer/chat_history_reducer_utils.py:63`](../../ai-and-agents/ai-agents/vendored/semantic-kernel/python/semantic_kernel/contents/history_reducer/chat_history_reducer_utils.py#L63) | Small, easy to port, and keeps every remaining tool result with its call. | Use google/adk-python when confirmations or logins can still be open. Use langchain-ai/langchain to clear only old tool outputs. |
| Run untrusted agent code in isolation | **kubernetes-sigs/agent-sandbox** [`extensions/controllers/sandboxclaim_controller.go:1423`](../../ai-and-agents/ai-agents/vendored/agent-sandbox/extensions/controllers/sandboxclaim_controller.go#L1423) | On Kubernetes it gives each agent its own pod and hands out warm ones with careful ownership transfer. | Use opensandbox-group/OpenSandbox for isolation inside one Linux container and for domain-level egress rules. camel-ai/camel DockerRuntime suits a local test only, because its server has no login. |
| Give an agent custom tools and control which ones may run | **anthropics/claude-agent-sdk-python** [`src/claude_agent_sdk/_internal/sdk_mcp_bridge.py:343`](../../ai-and-agents/ai-agents/vendored/claude-agent-sdk-python/src/claude_agent_sdk/_internal/sdk_mcp_bridge.py#L343) | Tools run in your own process and a callback can allow, deny or edit each call. | Use langchain-ai/langchain for other models with human approval. Add google/adk-python signing if stored history could be changed by others. |
| Turn functions or JSON Schema into tool definitions | **crewAIInc/crewAI** [`lib/crewai/src/crewai/utilities/pydantic_schema_utils.py:1009`](../../ai-and-agents/ai-agents/vendored/crewAI/lib/crewai/src/crewai/utilities/pydantic_schema_utils.py#L1009) | Goes from JSON Schema to Pydantic with circular refs, and cleans schemas for three providers' strict modes. | Use huggingface/transformers get_json_schema when you start from a Python function. |
| Get valid JSON out of a model | **ggml-org/llama.cpp** [`common/json-schema-to-grammar.cpp:358`](../../ai-and-agents/ai-agents/vendored/llama.cpp/common/json-schema-to-grammar.cpp#L358) | Restricts the model while it writes, so there is little left to repair. | With a hosted model you cannot restrict, use FoundationAgents/MetaGPT repair_llm_raw_output and validate afterwards. |
| Build a deep web research agent | **assafelovic/gpt-researcher** [`gpt_researcher/skills/deep_research.py:266`](../../ai-and-agents/ai-agents/vendored/gpt-researcher/gpt_researcher/skills/deep_research.py#L266) | The only one here with a finished search, follow-up and report loop, including limits on breadth and depth. | Use langchain-ai/langgraph to write your own loop when you need saved state or checked citations. |
| Fetch URLs that users or models supply | **pydantic/pydantic-ai** [`pydantic_ai_slim/pydantic_ai/_ssrf.py:824`](../../ai-and-agents/ai-agents/vendored/pydantic-ai/pydantic_ai_slim/pydantic_ai/_ssrf.py#L824) | The most complete check of the ones read: it connects to the checked address, drops credentials on a new origin and caps the size. | In Node use FlowiseAI/Flowise httpSecurity.ts, but strip Authorization on redirects. vercel/ai does not resolve DNS. |
| Shorten long agent history | **microsoft/agent-framework** [`python/packages/core/agent_framework/_compaction.py:2373`](../../ai-and-agents/ai-agents/vendored/agent-framework/python/packages/core/agent_framework/_compaction.py#L2373) | Several strategies, never splits a tool call from its result, and changes nothing if the summary fails. | In TypeScript use the token limiter in mastra-ai/mastra, or pruneMessages in vercel/ai for a simple cut. |
| Route and fall back between model providers | **Portkey-AI/gateway** [`src/handlers/handlerUtils.ts:476`](../../ai-and-agents/ai-agents/vendored/gateway/src/handlers/handlerUtils.ts#L476) | Fallback, load balancing and rules can be nested in one config. | In Python use FallbackModel in pydantic/pydantic-ai. For safe retries of one provider use openai/openai-agents-python. |
| Ask a person before a tool runs | **humanlayer/humanlayer** [`apps/riptide-daemon/src/effects/services/claude-sessions/workflows/approvals.ts:62`](../../ai-and-agents/ai-agents/vendored/humanlayer/apps/riptide-daemon/src/effects/services/claude-sessions/workflows/approvals.ts#L62) | Shows the full wait: allow list, saved request, decision, abort, and deny on error. | If approvals come back from a browser, add the signatures from vercel/ai. For an MCP server, see confirm-delete.ts in modelcontextprotocol/servers. |
| Deep research agent | **langchain-ai/open_deep_research** [`src/open_deep_research/deep_researcher.py:178`](../../ai-and-agents/ai-agents/vendored/open_deep_research/src/open_deep_research/deep_researcher.py#L178) | A complete small graph: scope, parallel researchers, then a report. | If you only need search over your own documents, start with run-llama/llama_index. |
| Run code written by a model | **microsoft/autogen** [`python/packages/autogen-ext/src/autogen_ext/code_executors/docker/_docker_code_executor.py:85`](../../ai-and-agents/ai-agents/vendored/autogen/python/packages/autogen-ext/src/autogen_ext/code_executors/docker/_docker_code_executor.py#L85) | Short Docker runner with time limit, cancel and clean-up. | Add memory, network and user limits first; it sets none. The project is archived, so you own the copy. |
| Give an agent safe file access | **modelcontextprotocol/servers** [`src/filesystem/path-validation.ts:109`](../../ai-and-agents/ai-agents/examples/mcp-reference-servers/src/filesystem/path-validation.ts#L109) | Small path check that also covers Windows tricks, with matching edit and delete code beside it. | Resolve symlinks before calling it, as lib.ts in the same server does. |
| Show structured output while it streams | **vercel/ai** [`packages/ai/src/util/fix-json.ts:28`](../../ai-and-agents/ai-agents/vendored/ai/packages/ai/src/util/fix-json.ts#L28) | One file with no imports that turns cut-off JSON into valid JSON. | If you self-host the model and need streamed text decoding, read vllm-project/vllm. |

## Every project

### a2aproject/A2A

**Reuse as is** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/A2A/) · [upstream](https://github.com/a2aproject/A2A)

The Agent2Agent protocol definition. This repository holds the spec and docs, with no client or server code.

- **Protocol definition**: [`specification/a2a.proto`](../../ai-and-agents/ai-agents/vendored/A2A/specification/a2a.proto). One file defines the service, HTTP routes, task states (including waiting for input or for sign-in), streamed artifact chunks, push notification settings and the agent card. You can generate types from it or copy its task states.
- Use it to: define an API between agents; describe an agent with a public card; long-running agent tasks with streaming
- Needs: protobuf tooling; googleapis proto files for the HTTP annotations
- Change: Generate code from the proto, or use an official A2A SDK from its own repository. For a private API, borrow the task states and the append / last-chunk idea.
- Watch out: It is only a contract: push notification calls, access checks and task storage are left for you to write.
- README says otherwise: The catalog describes it as protocol and SDKs, but no SDK code is in this repository. specification/json has only a README; the JSON schema is generated by a script.

### anthropics/claude-agent-sdk-python

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/claude-agent-sdk-python/) · [upstream](https://github.com/anthropics/claude-agent-sdk-python)

Python SDK that starts the Claude Code CLI as a subprocess and talks to it in newline-delimited JSON. It adds in-process MCP tools, permission callbacks, hooks and pluggable session storage.

- **In-process MCP server bridge**: [`src/claude_agent_sdk/_internal/sdk_mcp_bridge.py:343`](../../ai-and-agents/ai-agents/vendored/claude-agent-sdk-python/src/claude_agent_sdk/_internal/sdk_mcp_bridge.py#L343) `SdkMcpBridge`. Runs an MCP server over memory streams, matches replies by JSON-RPC id, answers ping, refuses unsupported server requests with method-not-found, and fails waiting calls if the server dies instead of hanging.
- **Transcript batcher**: [`src/claude_agent_sdk/_internal/transcript_mirror_batcher.py:46`](../../ai-and-agents/ai-agents/vendored/claude-agent-sdk-python/src/claude_agent_sdk/_internal/transcript_mirror_batcher.py#L46) `TranscriptMirrorBatcher`. Bounded by entry count and bytes, merges writes per file and keeps order. Retries errors but not timeouts, because a timed-out write may still land. The final flush is shielded from cancellation.
- **Contract tests for any session store**: [`src/claude_agent_sdk/testing/session_store_conformance.py:54`](../../ai-and-agents/ai-agents/vendored/claude-agent-sdk-python/src/claude_agent_sdk/testing/session_store_conformance.py#L54) `run_session_store_conformance`. Fourteen behaviour checks you can run against your own Postgres, Redis or S3 store.
- **Permission answer builder**: [`src/claude_agent_sdk/_internal/permissions.py:50`](../../ai-and-agents/ai-agents/vendored/claude-agent-sdk-python/src/claude_agent_sdk/_internal/permissions.py#L50) `answer_permission_request`. Handles allow, deny and edited input, and replaces an empty deny message because the API rejects one.
- Use it to: build an agent on Claude Code from Python; define in-process MCP tools; approve or deny agent tool calls in code; mirror agent transcripts to a database
- Copy with it: `src/claude_agent_sdk/_internal/_mcp_compat.py`; `src/claude_agent_sdk/_internal/_task_compat.py`
- Needs: Python >=3.10; anyio; mcp; jsonschema; typing_extensions; Claude Code CLI
- Change: Install claude-agent-sdk as a dependency rather than copying. Lift the batcher or bridge only for your own agent host.
- Watch out: The package is marked Alpha. The permission callback gets signal=None, so aborting is not supported yet. MCP notifications (logging, progress, list changed) are dropped, and sampling and elicitation are refused. The simple type-to-schema helper turns Literal, Enum and tuple into plain string, so pass a full JSON schema for those.

### ggml-org/llama.cpp

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/llama.cpp/) · [upstream](https://github.com/ggml-org/llama.cpp)

C/C++ engine that runs GGUF language models on CPU and GPU, with an HTTP server. Only the JSON Schema to grammar converter was read here.

- **JSON Schema to grammar**: [`common/json-schema-to-grammar.cpp:358`](../../ai-and-agents/ai-agents/vendored/llama.cpp/common/json-schema-to-grammar.cpp#L358) `common_chat_schema_converter`. Handles recursive $ref, optional properties in any subset, extra properties that must not repeat a known name, string patterns, lengths and formats, with a nesting limit. The model then cannot produce text outside the schema.
- **Integer range rule**: [`common/json-schema-to-grammar.cpp:48`](../../ai-and-agents/ai-agents/vendored/llama.cpp/common/json-schema-to-grammar.cpp#L48) `build_min_max_int`. Turns minimum and maximum into digit patterns, including negative and open-ended ranges, which is easy to get wrong by hand.
- Use it to: force a local model to output valid JSON; convert JSON Schema to a GBNF grammar; limit generated integers to a range
- Needs: C++ toolchain
- Change: Run llama.cpp's server and send it a JSON schema instead of lifting the converter. To embed it, link the common library, since the schema parser lives in other files.
- Watch out: Limits on non-integer numbers are ignored: every number uses the same rule. Properties must come out in schema order. Anything it can only partly convert is a warning on stderr, so still validate the result. A length limit can also cut the output before the JSON is closed.

### huggingface/transformers

**Reuse as is** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/transformers/) · [upstream](https://github.com/huggingface/transformers)

Python library with model code, tokenizers and text generation for thousands of open models. Only the chat template helpers were read here.

- **Function to tool schema**: [`src/transformers/utils/chat_template_utils.py:291`](../../ai-and-agents/ai-agents/vendored/transformers/src/transformers/utils/chat_template_utils.py#L291) `get_json_schema`. Builds the schema from type hints and a Google-style docstring, covering Enum, Literal, Union, nested lists and choices. Raises a clear error for types it cannot describe instead of guessing.
- **Chat token injection guard**: [`src/transformers/utils/chat_template_utils.py:479`](../../ai-and-agents/ai-agents/vendored/transformers/src/transformers/utils/chat_template_utils.py#L479) `mark_control_tokens`. Marks control tokens found in user text, so encode_marked_chat can encode them as plain text while the template's own tokens keep their meaning. Removes forged markers first.
- Use it to: turn a Python function into a tool schema; stop users injecting chat control tokens; run open models in Python
- Needs: jinja2
- Change: get_json_schema and its helpers can be lifted out; remove the image and torch type mapping. For injection safety use it through the tokenizer.
- Watch out: get_json_schema needs a docstring describing every argument, in the Google layout only. Optional types become nullable: true, which is OpenAPI style and not plain JSON Schema. Dictionary keys are not marked by the guard, and tokens that a template builds from pieces can be missed.

### langchain-ai/langchain

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/langchain/) · [upstream](https://github.com/langchain-ai/langchain)

Python library with common interfaces for models, tools and messages, and an agent loop that you extend with middleware. The middleware folder is the most reusable part.

- **Human approval middleware**: [`libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:402`](../../ai-and-agents/ai-agents/vendored/langchain/libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py#L402) `HumanInTheLoopMiddleware`. Supports approve, edit, reject and respond per tool, with an optional condition. Keeps the model's own call in history and runs the reviewer's edited one, and clears old edits so they cannot apply to a later turn.
- **Old tool result clearing**: [`libs/langchain_v1/langchain/agents/middleware/context_editing.py:58`](../../ai-and-agents/ai-agents/vendored/langchain/libs/langchain_v1/langchain/agents/middleware/context_editing.py#L58) `ClearToolUsesEdit`. Replaces old tool outputs with a placeholder but keeps the messages, so calls and results stay paired. Works on a copy, so saved history is not changed.
- Use it to: ask a human before an agent runs a tool; clear old tool results from context; rate limit LLM calls in Python
- Needs: langchain; langgraph with a checkpointer
- Change: Install langchain and pass the middleware to the agent. Approval needs a LangGraph checkpointer so the run can pause and resume.
- Watch out: In the batch approval mode decisions are matched to tool calls by position, so a UI that reorders them approves the wrong call; per_call mode uses tool call ids. Tools not listed in interrupt_on run without asking. Clearing starts even if it cannot reach clear_at_least. The in-memory rate limiter works in one process only and counts requests, not tokens.

### ollama/ollama

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/ollama/) · [upstream](https://github.com/ollama/ollama)

Go server that downloads models, starts a runner process for each one and serves its own API plus OpenAI and Anthropic style APIs. The scheduler decides what stays in GPU memory.

- **Model scheduler**: [`server/sched.go:286`](../../ai-and-agents/ai-agents/vendored/ollama/server/sched.go#L286) `processPending`. Reuses a loaded model, evicts an idle one first, waits for running requests before unloading, and polls the GPU until memory is really freed, because drivers report it late.
- **Streaming thinking parser**: [`thinking/parser.go:57`](../../ai-and-agents/ai-agents/vendored/ollama/thinking/parser.go#L57) `AddContent`. Splits thinking from the answer while text is still arriving, holding back only the few characters that might be the start of a tag.
- Use it to: run local models behind an API; load and unload models by GPU memory; parse tool calls from streamed text; separate thinking text from the answer
- Needs: Go; GPU drivers (optional)
- Change: Run Ollama as a service. The thinking parser is a small file with no dependencies and is easy to lift into another Go app.
- Watch out: Pending requests are handled one at a time, so a slow model load makes other requests wait. Eviction picks by keep-alive time, not by which model would free enough room. The separate tool call parser in tools/tools.go does not support a call with no arguments object, as its TODO says.

### assafelovic/gpt-researcher

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/gpt-researcher/) · [upstream](https://github.com/assafelovic/gpt-researcher)

Research agent that turns a question into sub-queries, searches and scrapes the web, trims the context and writes a cited report. The deep mode repeats this in a tree of follow-up questions.

- **Recursive research loop**: [`gpt_researcher/skills/deep_research.py:266`](../../ai-and-agents/ai-agents/vendored/gpt-researcher/gpt_researcher/skills/deep_research.py#L266) `DeepResearchSkill`. Runs queries under a semaphore, halves the breadth at each level, stops when a level finds nothing, parses findings from either JSON or loose lines, and keeps findings first when trimming.
- **URL safety check**: [`gpt_researcher/utils/url_security.py:63`](../../ai-and-agents/ai-agents/vendored/gpt-researcher/gpt_researcher/utils/url_security.py#L63) `validate_url`. Checks the scheme, resolves the host and checks every address, blocks any non-global address (which covers cloud metadata and carrier NAT) and rejects backslash tricks. A redirect hook applies the same check to each hop.
- **Rate limiter shared by all scrapers**: [`gpt_researcher/utils/rate_limiter.py:15`](../../ai-and-agents/ai-agents/vendored/gpt-researcher/gpt_researcher/utils/rate_limiter.py#L15) `GlobalRateLimiter`. Reserves a time slot under a thread lock and sleeps outside it, so it works across event loops. Gives the slot back if the task is cancelled.
- **WebSocket origin check**: [`backend/server/ws_security.py:55`](../../ai-and-agents/ai-agents/vendored/gpt-researcher/backend/server/ws_security.py#L55) `is_ws_origin_allowed`. CORS does not protect WebSockets; this compares the Origin header with an allowlist.
- Use it to: build a deep web research agent; block SSRF when fetching user URLs; rate limit scrapers across threads and event loops; check WebSocket origin
- Needs: langchain packages; a search API; an LLM API
- Change: Copy the three security and rate helpers alone. For deep research take the upstream skills folder, replace GPTResearcher with your own search call and ask the user the follow-up questions.
- Watch out: Each node runs a full research job, so cost grows as breadth to the power of depth. Follow-up questions are answered automatically with a fixed sentence. Trimming counts words, not tokens. Clients can define stdio MCP servers unless RESTRICT_CLIENT_MCP_STDIO is on, which means remote command execution if the server is public. A missing Origin header is allowed. The URL check admits a DNS rebinding gap.
- README says otherwise: The README promises factual and unbiased reports. In the code read, citations are URLs supplied by the model and are not compared with the pages visited.

### BerriAI/litellm

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/litellm/) · [upstream](https://github.com/BerriAI/litellm)

Library and proxy that puts one API in front of many LLM providers, with routing, fallbacks, budgets and caching. The local copy holds only prompt templates, context compression and deploy files.

- **Safe URL fetch**: [`litellm/litellm_core_utils/url_utils.py:620`](../../ai-and-agents/ai-agents/vendored/litellm/litellm/litellm_core_utils/url_utils.py#L620) `safe_get`. Checks every redirect hop, connects HTTP to the address it checked so DNS cannot change in between, and blocks NAT64, IPv4-mapped and Azure metadata addresses. Has an async twin and a host allowlist.
- **Cooldown decision**: [`litellm/router_utils/cooldown_handlers.py:565`](../../ai-and-agents/ai-agents/vendored/litellm/litellm/router_utils/cooldown_handlers.py#L565) `_should_cooldown_deployment`. Cools down on 429 only if another deployment exists, needs a minimum number of requests before trusting a failure rate, and never removes the only deployment.
- **Context compression**: [`litellm/compression/compress.py:502`](../../ai-and-agents/ai-agents/vendored/litellm/litellm/compression/compress.py#L502) `compress`. Ranks old messages with BM25, protects system, recent and cached ones, keeps tool call and result pairs together, and leaves stubs plus a retrieval tool.
- **Redis leader lock**: [`litellm/proxy/db/db_transaction_queue/pod_lock_manager.py:30`](../../ai-and-agents/ai-agents/vendored/litellm/litellm/proxy/db/db_transaction_queue/pod_lock_manager.py#L30) `PodLockManager`. SET NX with expiry, and a Lua script so a pod only releases a lock it still owns.
- Use it to: fetch user-supplied URLs without SSRF; cool down failing LLM deployments; compress long agent context; hold a Redis lock across pods
- Needs: httpx; redis (lock only)
- Change: Use litellm as a dependency for provider calls. To lift safe_get, replace its settings lookups with your own config. To use compress locally, also bring litellm/compression/scoring.
- Watch out: safe_get sends the caller's headers on every redirect hop, even to another host, so do not pass secrets. In compress the docstring says the default target is half the trigger but the code uses 70 percent, and dropped tool exchanges are not cached, so the retrieval tool cannot bring them back. The local compression folder cannot import because scoring is absent. The lock falls back to a non-atomic release and has no fencing token. The enterprise folder has a different licence.

### camel-ai/camel

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/camel/) · [upstream](https://github.com/camel-ai/camel)

Multi-agent framework where a Workforce splits a job, assigns parts to workers and tracks dependencies. The local copy has the tool runtimes (Docker, remote HTTP, LLM guard) but not agents, societies, memories, toolkits or models.

- **Task hand-off channel**: [`camel/societies/workforce/task_channel.py:85`](../../ai-and-agents/ai-agents/vendored/camel/camel/societies/workforce/task_channel.py#L85) `TaskChannel`. One asyncio condition guards lookup, status and per-worker queues, so claiming a task and marking it as processing happen in one step and two workers cannot take the same one.
- **Task failure policy**: [`camel/societies/workforce/workforce.py:4633`](../../ai-and-agents/ai-agents/vendored/camel/camel/societies/workforce/workforce.py#L4633) `_handle_failed_task`. Treats fixed pipelines and self-planned work differently: a pipeline passes the failure to later steps, a planned job stops. Also halts when pending tasks pass a limit, to prevent runaway splitting.
- **Tools moved into a container**: [`camel/runtimes/docker_runtime.py:38`](../../ai-and-agents/ai-agents/vendored/camel/camel/runtimes/docker_runtime.py#L38) `DockerRuntime`. Swaps each tool's function for an HTTP call into the container, so the agent code does not change. Copies files in, runs setup tasks and starts the in-container server.
- **LLM risk gate for tools**: [`camel/runtimes/llm_guard_runtime.py:63`](../../ai-and-agents/ai-agents/vendored/camel/camel/runtimes/llm_guard_runtime.py#L63) `LLMGuardRuntime`. Judges the real arguments, not only the tool name, and refuses the call if the judge gives no score.
- Use it to: hand tasks between agent workers; run agent tools inside Docker; score tool call risk with an LLM; retry failed tasks in a multi-agent team
- Copy with it: `camel/runtimes/api.py`; `camel/runtimes/base.py`
- Needs: docker; requests; fastapi; uvicorn
- Change: TaskChannel needs only a task object with an id. For DockerRuntime, bind the port to 127.0.0.1, add a token to api.py and a timeout to requests.post.
- Watch out: The container server listens on 0.0.0.0 with no authentication and the port is published on all host interfaces, so anyone who can reach it can call the tools. HTTP calls have no timeout. build() returns before the server is ready, so call wait() after it. Captured stdout is process-wide while four threads run tools, so outputs can mix. The guard gives the model an ignore-risk tool, so it is a hint and not a security boundary. TaskChannel is in memory only and a crashed worker leaves its task marked as processing.

### crewAIInc/crewAI

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/crewAI/) · [upstream](https://github.com/crewAIInc/crewAI)

Framework for teams of role-based agents and event-driven flows. The local copy has CLI templates and package shells; the agent library itself is absent.

- **JSON Schema to Pydantic**: [`lib/crewai/src/crewai/utilities/pydantic_schema_utils.py:1009`](../../ai-and-agents/ai-agents/vendored/crewAI/lib/crewai/src/crewai/utilities/pydantic_schema_utils.py#L1009) `create_model_from_schema`. Handles circular $ref with forward references, allows only local refs, merges allOf and makes aliases for names Python cannot use. The same file has strict-schema cleaners for OpenAI, Anthropic and Bedrock.
- **OAuth2 and OIDC server checks**: [`lib/crewai/src/crewai/a2a/auth/server_schemes.py:374`](../../ai-and-agents/ai-agents/vendored/crewAI/lib/crewai/src/crewai/a2a/auth/server_schemes.py#L374) `OAuth2ServerAuth`. Verifies JWTs with cached keys, issuer, audience, required claims and clock skew, or uses token introspection. Returns 503 when the key server is down instead of blaming the caller with 401.
- **SQLite flow state**: [`lib/crewai/src/crewai/flow/persistence/sqlite.py:46`](../../ai-and-agents/ai-agents/vendored/crewAI/lib/crewai/src/crewai/flow/persistence/sqlite.py#L46) `SQLiteFlowPersistence`. WAL mode, a cross-process lock, append-only snapshots and a separate table for flows waiting on human feedback.
- **Output guardrail loop**: [`lib/crewai/src/crewai/task.py:1529`](../../ai-and-agents/ai-agents/vendored/crewAI/lib/crewai/src/crewai/task.py#L1529) `_invoke_guardrail_function`. Sends the validation error back to the agent and counts retries per guardrail.
- Use it to: turn JSON Schema into Pydantic models; make tool schemas OpenAI strict; authenticate agent-to-agent requests; save and resume agent flows in SQLite; check agent output with guardrails
- Needs: pydantic; PyJWT; httpx
- Change: Lift pydantic_schema_utils.py on its own. For the auth schemes, keep the issuer string exactly as given and set the JWKS URL yourself.
- Watch out: OIDCAuth strips the trailing slash from the issuer, so tokens from providers whose iss ends in a slash would fail. The JWKS URL is guessed rather than discovered, and key fetching blocks the event loop. Introspection is not cached. Flow state is plain JSON on disk with no pruning seen.

### deepset-ai/haystack

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/haystack/) · [upstream](https://github.com/deepset-ai/haystack)

Framework for search and agent pipelines made of typed components. The local copy has serialization, tools, dataclasses and utilities, but not the pipeline engine, components or document stores.

- **Import allowlist check**: [`haystack/core/serialization_security.py:421`](../../ai-and-agents/ai-agents/vendored/haystack/haystack/core/serialization_security.py#L421) `_check_resolved_module_allowed`. Checks the module the object really comes from, not the path written in the file, so re-exported dangerous functions are caught. Denies eval, exec and import functions by identity.
- **Safe callable loader**: [`haystack/utils/callable_serialization.py:74`](../../ai-and-agents/ai-agents/vendored/haystack/haystack/utils/callable_serialization.py#L74) `deserialize_callable`. Checks before importing, refuses dunder attributes, checks each step of the dotted path, and refuses functions that would widen its own allowlist.
- **Prompt template sandbox**: [`haystack/utils/jinja2_sandbox.py:37`](../../ai-and-agents/ai-agents/vendored/haystack/haystack/utils/jinja2_sandbox.py#L37) `HaystackSandboxedEnvironment`. Goes beyond Jinja's sandbox by blocking modules as attributes and calls into os, subprocess and similar.
- **Component run order**: [`haystack/core/pipeline/base.py:1467`](../../ai-and-agents/ai-agents/vendored/haystack/haystack/core/pipeline/base.py#L1467) `_calculate_priority`. Ranks components as blocked, ready or deferred, so graphs with loops and optional inputs keep moving.
- Use it to: load pipeline YAML without running attacker code; sandbox Jinja prompt templates; schedule a graph with loops; filter documents by metadata
- Needs: jinja2; pydantic; python-dateutil; networkx
- Change: Lift serialization_security.py with callable_serialization.py and set the allowlist to your own packages. For pipelines, install haystack-ai.
- Watch out: HAYSTACK_UNSAFE_DESERIALIZATION turns every check off. Nested allowlist contexts can only widen. Jinja filters bypass the call check, as its docstring says. is_valid_http_url checks only scheme and host, so it is not SSRF protection.

### FlowiseAI/Flowise

**Adapt** · `Apache-2.0 / EE License` · link only · [upstream](https://github.com/FlowiseAI/Flowise)

Drag-and-drop builder and Node server for agent flows. A queue-based runner decides when each node has the inputs it needs, handles branches, loops and pauses, and a small HTTP module guards outbound calls.

- **Guarded fetch and axios**: [`packages/components/src/httpSecurity.ts:235`](https://github.com/FlowiseAI/Flowise/blob/9291856d1ea4a4ceea9f8fef8ce14f4f6c81e8eb/packages/components/src/httpSecurity.ts#L235) (upstream) `secureFetch`. Resolves the host, checks every returned address against the deny list, then connects to that exact address so DNS cannot change in between. Follows redirects by hand and repeats the check on each hop; unwraps IPv4-mapped IPv6. Has a 20 KB test file.
- **Join logic for branching flows**: [`packages/server/src/utils/buildAgentflow.ts:672`](https://github.com/FlowiseAI/Flowise/blob/9291856d1ea4a4ceea9f8fef8ce14f4f6c81e8eb/packages/server/src/utils/buildAgentflow.ts#L672) (upstream) `setupNodeDependencies`. Splits a node's inputs into 'all required' and 'one from each condition', so a join after an if/else does not wait forever for the branch that was not taken.
- Use it to: safe fetch for user-supplied URLs in Node; block SSRF in axios; run a node graph with branches, joins and loops; pause a flow for human input and resume
- Needs: ipaddr.js; node-fetch; axios; express, TypeORM and BullMQ for the server
- Change: httpSecurity.ts lifts out alone. The runner functions are private to a 2,471-line file: copy setupNodeDependencies, findConditionParent, hasReceivedRequiredInputs and processNodeOutputs and replace the hard-coded node names. Leave packages/server/src/enterprise alone; it has a commercial licence.
- Watch out: Redirects keep all headers, so Authorization can go to another host. Host names in HTTP_DENY_LIST are compared with resolved IPs and never match. The default list omits 100.64.0.0/10, 6to4 and NAT64. The pinned lookup always returns a single address; check it on Node 20+, where lookup may be asked for a list. In the runner, only the first edge of an untaken branch is skipped, findConditionParent follows only the first incoming edge, and a loop stops one short of maxLoopCount repeats.

### FoundationAgents/MetaGPT

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/MetaGPT/) · [upstream](https://github.com/FoundationAgents/MetaGPT)

Multi-agent framework that imitates a software team, with roles, actions and shared messages. The local copy has the root modules (schema, config, repo parser) and examples; roles, actions, tools and utilities are absent.

- **Plan as a task graph**: [`metagpt/schema.py:496`](../../ai-and-agents/ai-agents/vendored/MetaGPT/metagpt/schema.py#L496) `Plan`. Sorts tasks by dependency, keeps the finished start of the plan when the model rewrites it, and resets every later task that depended on a changed one.
- **LLM output repair**: [`metagpt/utils/repair_llm_raw_output.py:157`](../../ai-and-agents/ai-agents/vendored/MetaGPT/metagpt/utils/repair_llm_raw_output.py#L157) `repair_llm_raw_output`. Fixes wrong key case, missing closing tags, extra brackets and comments in JSON. repair_invalid_json then uses the parser's line and column to fix one spot per retry.
- **File edit with lint feedback**: [`metagpt/tools/libs/editor.py:509`](../../ai-and-agents/ai-agents/vendored/MetaGPT/metagpt/tools/libs/editor.py#L509) `_edit_file_impl`. Reports only lint errors the edit introduced, shows the model the code before and after, and tells it not to repeat the same command.
- **Notebook code runner**: [`metagpt/actions/di/execute_nb_code.py:69`](../../ai-and-agents/ai-agents/vendored/MetaGPT/metagpt/actions/di/execute_nb_code.py#L69) `ExecuteNbCode`. Keeps variables between runs, interrupts on timeout, restarts a dead kernel, and keeps the end of an error but the start of normal output.
- Use it to: repair broken JSON from an LLM; keep an agent plan as dependent tasks; let an agent edit files with lint feedback; run agent code in a Jupyter kernel
- Needs: pydantic; tenacity; nbclient; nbformat
- Change: Lift Plan by removing the TaskReporter call and register_tool. Pass your own flag to the repair helpers instead of Config.default(). Before using the editor, write the backup file even when linting is off.
- Watch out: Plan recurses forever if the model creates a dependency cycle (marked FIXME). In the editor, linting is off by default and the backup is then empty, yet the general error path moves that backup over your file, which would wipe it. edit_file_by_replace replaces whole lines, so text outside the match on those lines is lost. The case repair replaces every match, including inside values. The notebook runs code with your own user rights, and any code containing !pip is reported as failed.

### google/adk-python

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/adk-python/) · [upstream](https://github.com/google/adk-python)

Google's agent kit: agents, sessions, tools and workflows run by a Runner, with plugins that hook into each stage. The local copy has the plugins and runner but not agents, sessions, tools or flows.

- **Signed tool calls**: [`src/google/adk/plugins/_tool_call_integrity_plugin.py:147`](../../ai-and-agents/ai-agents/vendored/adk-python/src/google/adk/plugins/_tool_call_integrity_plugin.py#L147) `ToolCallIntegrityPlugin`. Signs session, invocation, branch, author, tool name, id and arguments with HMAC, then checks again just before the tool runs. Supports key rotation, normalises numbers and rejects repeated stamps.
- **Tool output clipping**: [`src/google/adk/plugins/_tool_output_clipping_plugin.py:583`](../../ai-and-agents/ai-agents/vendored/adk-python/src/google/adk/plugins/_tool_output_clipping_plugin.py#L583) `ToolOutputClippingPlugin`. Clips inside the JSON structure, keeps small fields whole, shares the budget between large ones, keeps media parts and saves the full output as an artifact.
- **Safe place to cut history**: [`src/google/adk/apps/compaction.py:742`](../../ai-and-agents/ai-agents/vendored/adk-python/src/google/adk/apps/compaction.py#L742) `_longest_self_contained_prefix`. Only compacts where no tool call, confirmation or login request is still open, and a second pass ignores calls that can never finish so one orphan does not block compaction forever.
- Use it to: detect tampered agent tool calls; clip huge tool outputs; compact agent history safely; add plugins around tool calls
- Needs: google-genai
- Change: Install google-adk and enable the plugins. Register the integrity plugin before others. For another framework, keep the canonical JSON and HMAC parts and rewrite the hooks.
- Watch out: Workflow nodes are not covered by signing, and allow_unstamped_calls removes the protection against stripped stamps. Clipping counts characters, not tokens, and returning a clipped result skips later plugins and the agent's own after_tool callbacks.

### humanlayer/humanlayer

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/humanlayer/) · [upstream](https://github.com/humanlayer/humanlayer)

Platform for running coding agents with a daemon, API and web UI. Tool calls can wait for a person's decision, and a sweeper marks dead sessions as lost.

- **Wait for approval before a tool runs**: [`apps/riptide-daemon/src/effects/services/claude-sessions/workflows/approvals.ts:62`](../../ai-and-agents/ai-agents/vendored/humanlayer/apps/riptide-daemon/src/effects/services/claude-sessions/workflows/approvals.ts#L62) `requestToolApproval`. Checks the allow list and earlier grants first, then saves an approval record and waits for the decision or an abort. It looks again for a decision made just before it started listening, and any error counts as a denial.
- **Sweeper for stuck sessions**: [`apps/stale-daemon-sweeper/lost-sessions.ts:257`](../../ai-and-agents/ai-agents/vendored/humanlayer/apps/stale-daemon-sweeper/lost-sessions.ts#L257) `sweepLostSessionsBatch`. Uses a different time limit for each session status and skips sessions still inside a long tool call. Works in batches with row locks, so two sweepers do not clash.
- **Save the decision**: [`apps/riptide-api/src/orpc/api/approvals/resolve.effect.ts:25`](../../ai-and-agents/ai-agents/vendored/humanlayer/apps/riptide-api/src/orpc/api/approvals/resolve.effect.ts#L25) `resolveApprovalEffectProcedure`. In one transaction it checks access, ignores an approval that was already decided, records who answered, and sets the session running again once nothing is pending.
- Use it to: ask a person before an agent runs a tool; clean up stuck agent sessions; approve or deny API with access checks
- Copy with it: `apps/riptide-daemon/src/agents/claudecode/whitelist.ts`
- Needs: effect; @anthropic-ai/claude-agent-sdk; drizzle-orm with Postgres; @sentry
- Change: The code is tied to Effect, their database package and a sync layer. Keep the order of checks and the deny-on-error rule, and rewrite storage and waiting for your stack.
- Watch out: The resolve query reads the pending row without a lock and updates by id only, so two people answering at once can overwrite each other.
- README says otherwise: The catalog describes an approvals SDK for email and Slack. The current code is a coding-agent platform; I did not find that SDK in it.

### kubernetes-sigs/agent-sandbox

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/agent-sandbox/) · [upstream](https://github.com/kubernetes-sigs/agent-sandbox)

Kubernetes controller with Sandbox, SandboxClaim, SandboxTemplate and SandboxWarmPool resources. A claim takes over a ready pod from the pool or starts a new one. The local copy has metrics, Helm charts and examples but no controllers or API types.

- **Warm sandbox hand-over**: [`extensions/controllers/sandboxclaim_controller.go:1423`](../../ai-and-agents/ai-agents/vendored/agent-sandbox/extensions/controllers/sandboxclaim_controller.go#L1423) `adoptSandboxFromCandidates`. Records the choice on the claim first, then moves ownership with an optimistic lock. After a conflict it settles that same sandbox instead of taking another, so one claim does not use up two.
- **Guard against over-creation**: [`extensions/controllers/warmpool_expectations.go:68`](../../ai-and-agents/ai-agents/vendored/agent-sandbox/extensions/controllers/warmpool_expectations.go#L68) `warmPoolExpectations`. Remembers creates and deletes the cache has not shown yet, so fast repeated reconciles do not each fill the pool again. Expires after five minutes in case an event is lost.
- **Label and annotation rules**: [`extensions/controllers/sandboxclaim_controller.go:1891`](../../ai-and-agents/ai-agents/vendored/agent-sandbox/extensions/controllers/sandboxclaim_controller.go#L1891) `validateAdditionalPodMetadata`. Users may only set labels under allowed domains, so a claim cannot join another NetworkPolicy or pose as the router.
- **Candidate queue**: [`extensions/controllers/queue/simple_sandbox_queue.go:39`](../../ai-and-agents/ai-agents/vendored/agent-sandbox/extensions/controllers/queue/simple_sandbox_queue.go#L39) `SimpleSandboxQueue`. Runs your picking function outside the lock and retries if another worker took the item meanwhile.
- Use it to: run each agent in its own Kubernetes pod; keep a warm pool of sandboxes; stop a controller creating too many pods; claim a pre-started sandbox
- Needs: Kubernetes cluster; controller-runtime
- Change: Install the controller and create SandboxClaim objects. In your own operator, warmpool_expectations.go lifts out almost unchanged.
- Watch out: A lost watch event can stop a pool from refilling for up to five minutes, by design. The queue is in memory. Isolation strength depends on the runtime class you choose, such as gVisor or Kata. The controller files are very long, over 3,000 lines for claims.

### langchain-ai/langgraph

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/langgraph/) · [upstream](https://github.com/langchain-ai/langgraph)

Graph runtime for agents: steps run in rounds, writes go to versioned channels, and each round is saved so a run can stop and resume. The local copy has only CLI examples and package files.

- **Deterministic state update**: [`libs/langgraph/langgraph/pregel/_algo.py:233`](../../ai-and-agents/ai-agents/vendored/langgraph/libs/langgraph/langgraph/pregel/_algo.py#L233) `apply_writes`. Sorts parallel tasks by path before applying writes, so the result does not depend on which finished first. Tracks channel versions to decide what runs next.
- **Postgres checkpoint schema**: [`libs/checkpoint-postgres/langgraph/checkpoint/postgres/base.py:43`](../../ai-and-agents/ai-agents/vendored/langgraph/libs/checkpoint-postgres/langgraph/checkpoint/postgres/base.py#L43) `MIGRATIONS`. Stores checkpoints, versioned channel values and pending writes apart, so unchanged values are not written again and finished parallel work survives a crash.
- **Step retry**: [`libs/langgraph/langgraph/pregel/_retry.py:694`](../../ai-and-agents/ai-agents/vendored/langgraph/libs/langgraph/langgraph/pregel/_retry.py#L694) `arun_with_retry`. Clears the failed attempt's writes, never retries a human interrupt, tells a node's own cancellation from a sibling's, and supports idle and total timeouts.
- **Tool runner**: [`libs/prebuilt/langgraph/prebuilt/tool_node.py:964`](../../ai-and-agents/ai-agents/vendored/langgraph/libs/prebuilt/langgraph/prebuilt/tool_node.py#L964) `_execute_tool_sync`. Hides injected arguments from validation errors shown to the model, always lets interrupts through, and turns chosen error types into tool messages.
- Use it to: build a durable agent workflow; pause an agent for human approval and resume; save agent state in Postgres; retry failed agent steps
- Needs: langchain-core; psycopg (Postgres saver)
- Change: Install langgraph and langgraph-checkpoint-postgres rather than copying. Run PostgresSaver.setup() once in a deploy step.
- Watch out: setup() runs migrations without a lock, so two processes starting together can race. A node starts again from its first line after a retry or resume, so make side effects idempotent. Retry jitter is up to one added second and Retry-After is not read. Sync nodes cannot have timeouts.

### langchain-ai/open_deep_research

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/open_deep_research/) · [upstream](https://github.com/langchain-ai/open_deep_research)

LangGraph graph that asks a clarifying question, writes a research brief, lets a supervisor model hand topics to parallel researcher subgraphs, compresses each researcher's findings, then writes one report. Search is Tavily, OpenAI or Anthropic native search, plus one MCP server.

- **Supervisor step that fans out sub-agents**: [`src/open_deep_research/deep_researcher.py:178`](../../ai-and-agents/ai-agents/vendored/open_deep_research/src/open_deep_research/deep_researcher.py#L178) `supervisor_tools`. Runs research calls in parallel up to a limit and answers every call over the limit with its own error tool message, so the message history stays valid. Three separate exits: iteration cap, no tool calls, explicit completion tool.
- **Search, dedupe and summarise tool**: [`src/open_deep_research/utils.py:44`](../../ai-and-agents/ai-agents/vendored/open_deep_research/src/open_deep_research/utils.py#L44) `tavily_search`. Batches queries, removes duplicate URLs before paying for summaries, caps page length, summarises pages in parallel with a 60 second limit and falls back to raw text when a summary fails.
- **Report writer that shrinks its input**: [`src/open_deep_research/deep_researcher.py:607`](../../ai-and-agents/ai-agents/vendored/open_deep_research/src/open_deep_research/deep_researcher.py#L607) `final_report_generation`. On a context-length error it cuts findings to about 4 characters per token of the model's limit, then 10% less on each retry, and clears notes through an override reducer.
- **MCP tool wrapper for 'user must act' errors**: [`src/open_deep_research/utils.py:385`](../../ai-and-agents/ai-agents/vendored/open_deep_research/src/open_deep_research/utils.py#L385) `wrap_mcp_authenticate_tool`. Digs through nested exception groups for the MCP error and turns code -32003 into a tool message with the URL the user must open, instead of crashing the run.
- Use it to: deep research agent with parallel sub-agents; supervisor and researcher LangGraph graph; web search with per-page summaries; recover from context length exceeded
- Copy with it: `src/open_deep_research/state.py`; `src/open_deep_research/prompts.py`; `src/open_deep_research/configuration.py`
- Needs: langgraph; langchain; langchain-mcp-adapters; tavily-python; aiohttp; supabase only for src/security/auth.py
- Change: Swap get_tokens/fetch_tokens (Supabase token exchange) for your own auth or drop it. Update MODEL_TOKEN_LIMITS. Pass return_exceptions=True to gather in supervisor_tools and re-append the final instruction after trimming in compress_research.
- Watch out: supervisor_tools tests 'is_token_limit_exceeded(...) or True', so any error in one sub-agent silently ends research and drops the results of its finished siblings. compress_research appends its instruction as the last message, then remove_up_to_last_ai_message cuts it off again on a token error. The OpenAI check treats every invalid_request_error as a token limit. researcher_tools raises KeyError if the model invents a tool name. Failure to load MCP tools is swallowed and returns no tools. The tests folder upstream is LangSmith evaluations, not unit tests.

### langflow-ai/langflow

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/langflow/) · [upstream](https://github.com/langflow-ai/langflow)

Visual builder and server for AI flows. The Python code has a graph engine that tracks which nodes can run, an SSRF guard for every outbound call, and a database-backed job queue with leases, event logs and resume.

- **Lease-based job claims in plain SQL**: [`src/backend/base/langflow/services/jobs/service.py:1093`](../../ai-and-agents/ai-agents/vendored/langflow/src/backend/base/langflow/services/jobs/service.py#L1093) `claim_queued_lease`. Takes a job with one conditional UPDATE that also matches the old heartbeat, so two workers reading the same row cannot both win. Heartbeat, retry, cancel and fail use the same owner-plus-heartbeat fence, so a slow worker cannot overwrite the new owner.
- **Recovery and event replay on top of those claims**: [`src/backend/base/langflow/services/background_execution/db_backend.py:63`](../../ai-and-agents/ai-agents/vendored/langflow/src/backend/base/langflow/services/background_execution/db_backend.py#L63) `DBBackgroundQueue`. Requeues a lost job only if it was marked retry-safe and has attempts left, otherwise fails it as worker_lost. Event tailing resumes from a sequence number and drains again after the terminal status so late events are not lost.
- **httpx transport that pins validated IPs**: [`src/lfx/src/lfx/utils/ssrf_transport.py:259`](../../ai-and-agents/ai-agents/vendored/langflow/src/lfx/src/lfx/utils/ssrf_transport.py#L259) `SSRFProtectedTransport`. Connects to the IPs that passed the check while TLS still uses the hostname, which closes the DNS rebinding gap. Refuses any host outside the pin map, so a redirect elsewhere fails. Async and sync versions.
- **URL and IP policy**: [`src/lfx/src/lfx/utils/ssrf_protection.py:207`](../../ai-and-agents/ai-agents/vendored/langflow/src/lfx/src/lfx/utils/ssrf_protection.py#L207) `is_ip_blocked`. Blocks anything not globally routable, treats unparseable addresses as blocked, and unwraps IPv4 hidden inside 6to4 and NAT64 IPv6 addresses.
- Use it to: block SSRF and DNS rebinding in httpx; durable background job queue in SQL without Redis; run a graph with cycles; lease and heartbeat for workers
- Copy with it: `src/backend/base/langflow/services/database/models/jobs/model.py`
- Needs: httpx and httpcore for the SSRF guard; SQLModel/SQLAlchemy async for the jobs; Pydantic settings service
- Change: For the SSRF guard replace get_settings_service() with your own flag and allow-list, and call validate_and_resolve_url first to get the IPs to pin. For jobs, replace session_scope and async_writing (a migration pause gate) and drop the workflow-only filters.
- Watch out: Transport raises NotImplementedError when a proxy is set and relies on httpx private internals (_config, _pool). An allow-listed host skips both the check and the pinning. LANGFLOW_SSRF_PROTECTION_ENABLED can switch the guard off. The queue polls the database every 0.5 seconds per reader by default. service.py is about 2,000 lines and tied to Langflow's Job model, so expect to extract methods, not the file.

### mastra-ai/mastra

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/mastra/) · [upstream](https://github.com/mastra-ai/mastra)

TypeScript agent framework with workflows, memory and retrieval. Its small message processors run before or after each model call and are the easiest part to borrow.

- **Token limiter**: [`packages/core/src/processors/processors/token-limiter.ts:117`](../../ai-and-agents/ai-agents/vendored/mastra/packages/core/src/processors/processors/token-limiter.ts#L117) `TokenLimiterProcessor`. Keeps system messages and the newest turns that fit, and keeps a tool call together with its results in the final prompt. Counts images and files too, and stops with a clear error when nothing fits.
- **Retry rules for model errors**: [`packages/core/src/processors/stream-error-retry-processor.ts:203`](../../ai-and-agents/ai-agents/vendored/mastra/packages/core/src/processors/stream-error-retry-processor.ts#L203) `StreamErrorRetryProcessor`. Walks the chain of error causes and retries rate limits, outages and timeouts, but not sign-in or quota errors. Uses the provider's retry-after time up to a cap.
- **Remember loaded tools**: [`packages/core/src/processors/processors/tool-search-stores.ts:123`](../../ai-and-agents/ai-agents/vendored/mastra/packages/core/src/processors/processors/tool-search-stores.ts#L123) `ContextLoadedToolStore`. Works out which tools an agent has loaded from the chat history itself, so it needs no extra database table.
- Use it to: keep a prompt inside a token limit in TypeScript; retry failed model streams; load tools only when needed
- Copy with it: `packages/core/src/memory/load-message-history.ts`; `packages/core/src/utils/retry-after.ts`; `packages/core/src/error/provider-error.ts`
- Needs: tokenx; AI SDK message types
- Change: Copy the grouping and counting functions and swap MastraDBMessage and TripWire for your own types. Do not copy anything under an ee/ folder; it has a separate licence.
- Watch out: Token counts are estimates. The default 'best-fit' mode can skip one large message and still keep older ones, which leaves a gap in the chat; use 'contiguous' to avoid that. The retry processor retries once by default.

### microsoft/agent-framework

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/agent-framework/) · [upstream](https://github.com/microsoft/agent-framework)

Python and .NET agent framework. The Python core has history compaction strategies and a step-by-step workflow runner that saves a checkpoint after each step.

- **History compaction that keeps tool calls whole**: [`python/packages/core/agent_framework/_compaction.py:2373`](../../ai-and-agents/ai-agents/vendored/agent-framework/python/packages/core/agent_framework/_compaction.py#L2373) `SummarizationStrategy`. Groups reasoning, the tool call and its results as one unit, so trimming never leaves a call without its result. Old groups are marked as excluded instead of deleted, and nothing changes if the summary call fails or comes back empty.
- **Workflow loop with commit per step**: [`python/packages/core/agent_framework/_workflows/_runner.py:108`](../../ai-and-agents/ai-agents/vendored/agent-framework/python/packages/core/agent_framework/_workflows/_runner.py#L108) `run_until_convergence`. State is kept only when a whole step succeeds and is dropped otherwise. A checkpoint made by a different workflow graph is refused, and a run that never settles stops at a step limit.
- **Checkpoints on disk**: [`python/packages/core/agent_framework/_workflows/_checkpoint.py:565`](../../ai-and-agents/ai-agents/vendored/agent-framework/python/packages/core/agent_framework/_workflows/_checkpoint.py#L565) `FileCheckpointStorage`. Blocks path tricks in the checkpoint id, writes to a temp file then swaps it in, and checks that the data can be read back before saving.
- Use it to: shrink long agent history without breaking tool calls; summarise old chat turns; checkpoint and resume a multi-agent workflow
- Copy with it: `python/packages/core/agent_framework/_workflows/_checkpoint_encoding.py`
- Needs: the framework's own Message and Content types; a chat client for the summary strategy
- Change: _compaction.py is over 3,000 lines tied to the framework's message types. Take group_messages plus one strategy and map them to your own messages. The checkpoint file storage is easier to lift than the runner.
- Watch out: If saving a checkpoint fails, the runner only logs a warning and goes on, so a later resume can start from an older step. Messages from a step with no outgoing edge are dropped with a debug log.

### microsoft/autogen

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/autogen/) · [upstream](https://github.com/microsoft/autogen)

Multi-agent chat framework, now archived. The useful parts are a Docker runner for generated code and a graph that decides which agent speaks next.

- **Docker runner for generated code**: [`python/packages/autogen-ext/src/autogen_ext/code_executors/docker/_docker_code_executor.py:85`](../../ai-and-agents/ai-agents/vendored/autogen/python/packages/autogen-ext/src/autogen_ext/code_executors/docker/_docker_code_executor.py#L85) `DockerCommandLineCodeExecutor`. Runs each code block in a container with a time limit, stops at the first failure, refuses file names outside the work folder, kills the command on cancel and removes the container at exit.
- **Agent graph with joins and loops**: [`python/packages/autogen-agentchat/src/autogen_agentchat/teams/_group_chat/_graph/_digraph_group_chat.py:309`](../../ai-and-agents/ai-agents/vendored/autogen/python/packages/autogen-agentchat/src/autogen_agentchat/teams/_group_chat/_graph/_digraph_group_chat.py#L309) `GraphFlowManager`. Checks the graph before running and rejects a loop with no exit condition. Joins can wait for all or any of the inputs, and counters reset after an agent runs so loops can repeat.
- Use it to: run model-written code in Docker; route work between agents with a graph; loops and joins between agents
- Copy with it: `python/packages/autogen-ext/src/autogen_ext/code_executors/_common.py`
- Needs: docker and asyncio-atexit for the runner; autogen-core; pydantic
- Change: Add container limits before running untrusted code. For the graph, keep DiGraph and the activation counters and replace the group chat base class.
- Watch out: The container is created without memory, CPU, network, user or capability limits, and the work folder is mounted writable. An existing container with the same name is removed by force. The graph's saved state leaves out the list of already triggered groups, so counters may not reset after a restore. The README says the project gets no more bug or security fixes.
- README says otherwise: The README itself sends new users to Microsoft Agent Framework. The catalog lists CC-BY-4.0, but LICENSE-CODE puts the code under MIT.

### microsoft/semantic-kernel

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/semantic-kernel/) · [upstream](https://github.com/microsoft/semantic-kernel)

SDK for .NET and Python that registers functions as plugins and lets a model call them. The local copy is mostly samples plus the Python kernel class; connectors, agents, functions and history code are absent.

- **Tool call validation**: [`python/semantic_kernel/kernel.py:327`](../../ai-and-agents/ai-agents/vendored/semantic-kernel/python/semantic_kernel/kernel.py#L327) `invoke_function_call`. Checks the tool against the allowlist, rejects arguments the model was never shown, and sends each problem back as a tool result so the model can correct itself. Then runs your filters around the call.
- **History cut point**: [`python/semantic_kernel/contents/history_reducer/chat_history_reducer_utils.py:63`](../../ai-and-agents/ai-agents/vendored/semantic-kernel/python/semantic_kernel/contents/history_reducer/chat_history_reducer_utils.py#L63) `locate_safe_reduction_index`. Repeats two checks until neither moves the cut: neighbouring tool messages stay together, and a kept result always keeps its call, even when they are far apart. Prefers to start on a user message.
- **OpenAPI URL guard**: [`python/semantic_kernel/connectors/openapi_plugin/server_url_validator.py:28`](../../ai-and-agents/ai-agents/vendored/semantic-kernel/python/semantic_kernel/connectors/openapi_plugin/server_url_validator.py#L28) `validate_server_url`. HTTPS only by default, returns the addresses it checked so the caller can connect to exactly those, and compares allowed path prefixes both raw and percent-decoded to stop ../ escapes.
- **Pinned OpenAPI request**: [`python/semantic_kernel/connectors/openapi_plugin/openapi_runner.py:187`](../../ai-and-agents/ai-agents/vendored/semantic-kernel/python/semantic_kernel/connectors/openapi_plugin/openapi_runner.py#L187) `run_operation`. Connects to a checked address with the right Host and TLS name, tries the next address only on connection failure so no request is sent twice, and skips pinning when a proxy does the lookup.
- Use it to: run LLM tool calls with validation; turn an OpenAPI spec into agent tools safely; shorten chat history without orphaning tool results; add filters around function calls
- Copy with it: `python/semantic_kernel/utils/public_network_address_validator.py`
- Needs: pydantic; httpx; openapi-core
- Change: Install semantic-kernel for tool calling. The history cut logic is easy to port: replace the message classes with your own. Always pass a FunctionChoiceBehavior with filters, or no allowlist is applied.
- Watch out: A required parameter that is hidden from the model is always reported as missing, so give it a default. In extract_range with pair keeping on, a message with several tool calls answered in separate messages keeps only the last answer. A caller-supplied http_client is not pinned. The history helpers are marked experimental.

### modelcontextprotocol/servers

**Adapt** · `MIT / Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/examples/mcp-reference-servers/) · [core code](../../ai-and-agents/ai-agents/vendored/servers/) · [upstream](https://github.com/modelcontextprotocol/servers)

Reference MCP servers. The local copy has the full filesystem, memory and time servers.

- **Allowed-folder check**: [`src/filesystem/path-validation.ts:109`](../../ai-and-agents/ai-agents/examples/mcp-reference-servers/src/filesystem/path-validation.ts#L109) `isPathWithinAllowedDirectories`. Small and self-contained. Blocks null bytes, look-alike folder prefixes, Windows device names, hidden NTFS streams and names ending in a dot or space.
- **File edits from a model**: [`src/filesystem/lib.ts:1741`](../../ai-and-agents/ai-agents/examples/mcp-reference-servers/src/filesystem/lib.ts#L1741) `applyFileEdits`. Tries an exact match, then one that ignores indentation, keeps the file's line endings, queues edits to the same file, returns a diff and explains a failed match to the model. Has a dry-run option.
- **Lock for a shared file**: [`src/memory/index.ts:940`](../../ai-and-agents/ai-agents/examples/mcp-reference-servers/src/memory/index.ts#L940) `withFileLock`. Lock file with an owner token, a heartbeat, a timeout and clean-up of locks left by a crash, so several server processes can share one JSON file.
- **Ask the user before deleting**: [`src/filesystem/confirm-delete.ts:214`](../../ai-and-agents/ai-agents/examples/mcp-reference-servers/src/filesystem/confirm-delete.ts#L214) `confirmDelete`. Ties the user's answer to the exact file identity, expires it after ten minutes, accepts it once, and refuses to delete when the client cannot ask.
- Use it to: build an MCP server with file access; keep file paths inside allowed folders; edit files from model-written patches; lock a shared JSON file
- Copy with it: `src/filesystem/path-utils.ts`; `src/filesystem/pinned-directory.ts`; `src/filesystem/read-only-directories.ts`
- Needs: @modelcontextprotocol/server; zod; diff; minimatch
- Change: path-validation.ts copies as it is. It checks text only, so resolve symlinks first, as validatePath in lib.ts does. lib.ts is over 2,000 lines and needs its sibling files.
- Watch out: An edit changes the first match and does not warn when the text occurs several times. Used and pending delete answers live in memory, so a restart cancels open questions.
- README says otherwise: The README calls these educational examples and not production-ready.

### openai/openai-agents-python

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/openai-agents-python/) · [upstream](https://github.com/openai/openai-agents-python)

Agent SDK for the OpenAI APIs and compatible models. The strongest reusable pieces are the retry decision code and the message converter.

- **Decide if a model call may be retried**: [`src/agents/run_internal/model_retry.py:581`](../../ai-and-agents/ai-agents/vendored/openai-agents-python/src/agents/run_internal/model_retry.py#L581) `_evaluate_retry`. Never retries after an abort or once streamed output has already reached the caller. Calls that depend on server-side state are repeated only when the provider or your policy says it is safe.
- **Read the provider's retry hints**: [`src/agents/models/_openai_retry.py:35`](../../ai-and-agents/ai-agents/vendored/openai-agents-python/src/agents/models/_openai_retry.py#L35) `get_openai_retry_advice`. Honours the x-should-retry header, timeouts and the usual 408, 409, 429 and 5xx codes, and marks requests that may already have been accepted as unsafe to repeat.
- **Responses to Chat Completions converter**: [`src/agents/models/chatcmpl_converter.py:572`](../../ai-and-agents/ai-agents/vendored/openai-agents-python/src/agents/models/chatcmpl_converter.py#L572) `items_to_messages`. Joins text and tool calls into one assistant message and carries over thinking blocks, DeepSeek reasoning and Gemini signatures.
- **Strict JSON schema**: [`src/agents/strict_schema.py:121`](../../ai-and-agents/ai-agents/vendored/openai-agents-python/src/agents/strict_schema.py#L121) `ensure_strict_json_schema`. Rewrites a schema into the strict form and stops on schemas that are too deep, too large or have a union at the root.
- Use it to: retry model calls without repeating side effects; convert Responses API items to Chat Completions; make a JSON schema strict for tool calls
- Copy with it: `src/agents/models/_retry_runtime.py`; `src/agents/retry.py`
- Needs: openai; pydantic
- Change: strict_schema.py is the easiest to lift. For retries, take the decision function and header parsing and swap the SDK's settings classes for yours.
- Watch out: Nothing is retried unless you set a retry policy. The converter raises an error on audio output.

### opensandbox-group/OpenSandbox

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/OpenSandbox/) · [upstream](https://github.com/opensandbox-group/OpenSandbox)

Sandbox platform with an in-container agent (execd) that runs commands, an egress filter, a server and a Kubernetes controller. The local copy has example clients, manifests and build files only.

- **Bubblewrap command builder**: [`components/execd/pkg/isolation/bwrap.go:45`](../../ai-and-agents/ai-agents/vendored/OpenSandbox/components/execd/pkg/isolation/bwrap.go#L45) `buildArgvWithLifecycle`. Mounts the root read-only, orders overlays from shallow to deep, hides other sessions' files, mounts /proc and /dev last, and rejects paths that would cover the root or silently hide a workspace.
- **Egress policy parser**: [`components/egress/pkg/policy/policy.go:91`](../../ai-and-agents/ai-agents/vendored/OpenSandbox/components/egress/pkg/policy/policy.go#L91) `ParsePolicy`. Denies by default, including for empty input. Normalises Unicode domains, IPv4-mapped addresses and CIDRs, and rejects wildcards in the middle, zone ids and numeric top-level names that could slip past a filter.
- **Landlock rule set**: [`components/execd/pkg/runtime/hardening_linux.go:104`](../../ai-and-agents/ai-agents/vendored/OpenSandbox/components/execd/pkg/runtime/hardening_linux.go#L104) `buildLandlockRules`. Avoids granting all of /proc, which would expose the parent process, and repeats rules for each nested mount because Landlock does not follow them.
- Use it to: run untrusted agent code in bubblewrap; limit which domains a sandbox can reach; apply Landlock file rules; give agents throwaway workspaces
- Needs: Linux; bubblewrap; golang.org/x/sys; golang.org/x/net
- Change: policy.go stands alone with its domain index file. For bwrap.go bring the rest of the isolation package; use the strict profile, since the default shares /tmp.
- Watch out: The hardening layer is fail-open: if the helper or kernel support is missing, code still runs without that layer and only the capabilities endpoint says so. Network is shared when ShareNet is set. Domain rules cannot have ports yet. Network isolation needs the egress component running as well.

### Portkey-AI/gateway

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/gateway/) · [upstream](https://github.com/Portkey-AI/gateway)

HTTP gateway in front of many model providers. A nested config decides fallback, load balancing and rule-based routing.

- **Nested routing between providers**: [`src/handlers/handlerUtils.ts:476`](../../ai-and-agents/ai-agents/vendored/gateway/src/handlers/handlerUtils.ts#L476) `tryTargetsRecursively`. Handles fallback, weighted load balancing, rules and single targets in one recursive function, so strategies can be nested. Children inherit retry, cache and timeout settings, and targets marked unhealthy are skipped.
- **Rules that choose a target**: [`src/services/conditionalRouter.ts:32`](../../ai-and-agents/ai-agents/vendored/gateway/src/services/conditionalRouter.ts#L32) `ConditionalRouter`. About 150 lines with no outside packages. Matches request metadata, parameters or path with and, or, in, compare and regex rules, plus a default.
- **Retry with provider wait time**: [`src/handlers/retryHandler.ts:65`](../../ai-and-agents/ai-agents/vendored/gateway/src/handlers/retryHandler.ts#L65) `retryRequest`. Retries only the status codes you list. On a 429 it can wait as long as the provider asks, and gives up when that wait is over the total limit.
- Use it to: route model calls across providers; fall back or load balance between models; retry with provider wait times; pick a model by request rules
- Copy with it: `src/globals.ts`; `src/types/requestBody.ts`
- Needs: async-retry; hono for the gateway itself
- Change: conditionalRouter.ts lifts out almost alone. For routing, keep the switch on strategy mode and replace tryPost with your own call; most of the function above it is Portkey hook and guardrail setup.
- Watch out: With no status list set, fallback runs on any failed response, including a 400 caused by a bad request. The timeout does not cancel calls made through a custom request handler. A retry-after given as a date is not understood. If all weights are 0, load balancing picks no target.

### pydantic/pydantic-ai

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/pydantic-ai/) · [upstream](https://github.com/pydantic/pydantic-ai)

Typed Python agent framework. It has a careful URL downloader, a model fallback wrapper and a tool search layer.

- **Safe downloader for user URLs**: [`pydantic_ai_slim/pydantic_ai/_ssrf.py:824`](../../ai-and-agents/ai-agents/vendored/pydantic-ai/pydantic_ai_slim/pydantic_ai/_ssrf.py#L824) `safe_download`. Resolves the host, blocks private and cloud metadata addresses including IPv4 hidden inside IPv6, and connects to the checked address. Each redirect is checked again, credentials are dropped on a new origin, and the size cap also covers unpacked gzip.
- **Fallback between models**: [`pydantic_ai_slim/pydantic_ai/models/fallback.py:88`](../../ai-and-agents/ai-agents/vendored/pydantic-ai/pydantic_ai_slim/pydantic_ai/models/fallback.py#L88) `FallbackModel`. Tries models in order on errors you choose or on answers you reject. A paused job stays with the model that started it and is cancelled before moving on.
- **Tool search**: [`pydantic_ai_slim/pydantic_ai/toolsets/_tool_search.py:349`](../../ai-and-agents/ai-agents/vendored/pydantic-ai/pydantic_ai_slim/pydantic_ai/toolsets/_tool_search.py#L349) `ToolSearchToolset`. Hides most tools behind one search tool so the prompt stays small. Uses the provider's own search when there is one, and a keyword index otherwise.
- Use it to: download user-supplied URLs safely in Python; fall back to another model; let an agent search a large tool list
- Copy with it: `pydantic_ai_slim/pydantic_ai/_http.py`; `pydantic_ai_slim/pydantic_ai/_utils.py`; `pydantic_ai_slim/pydantic_ai/exceptions.py`
- Needs: httpx2; idna
- Change: _ssrf.py is a private module of over 1,200 lines; copy it whole, with its HTTP client helper. The other two files depend on the framework's Model and toolset classes, so copy the logic.
- Watch out: With a size cap set, a response compressed with anything but gzip is refused. Fallback reacts only to API errors by default. Keyword tool search matches exact words, so 'emails' does not find 'email'.

### run-llama/llama_index

**Adapt** · `MIT` · [local copy](../../ai-and-agents/ai-agents/vendored/llama_index/) · [upstream](https://github.com/run-llama/llama_index)

Python library for loading, chunking, indexing and querying documents with LLMs. The core package has an ingestion pipeline that hashes documents and steps, sentence-aware chunking, and a retriever that merges several searches.

- **Ingestion with change detection**: [`llama-index-core/llama_index/core/ingestion/pipeline.py:262`](../../ai-and-agents/ai-agents/vendored/llama_index/llama-index-core/llama_index/core/ingestion/pipeline.py#L262) `IngestionPipeline`. Compares each document's hash with the stored one: skips unchanged, deletes old vectors before re-adding changed ones, and can delete documents that vanished. Each step is cached by a hash of its input and settings, so a re-run does not pay for embeddings again.
- **Multi-search result fusion**: [`llama-index-core/llama_index/core/retrievers/fusion_retriever.py:33`](../../ai-and-agents/ai-agents/vendored/llama_index/llama-index-core/llama_index/core/retrievers/fusion_retriever.py#L33) `QueryFusionRetriever`. Asks an LLM for query variants, runs every retriever on every query at once, and merges by reciprocal rank, min-max score, or mean plus/minus 3 standard deviations, matching duplicates by content hash.
- Use it to: combine vector and keyword search results; incremental document ingestion for RAG; split text into chunks with overlap; skip unchanged documents when re-indexing
- Copy with it: `llama-index-core/llama_index/core/schema.py`; `llama-index-core/llama_index/core/node_parser/text/sentence.py`
- Needs: llama-index-core; a vector store and document store; an embedding model
- Change: Install llama-index-core instead of copying; the classes lean on its node and store types. The fusion maths alone (about 100 lines) is easy to lift if you replace NodeWithScore.
- Watch out: Reciprocal rank mode ignores retriever_weights. UPSERTS_AND_DELETE deletes every stored document missing from the current call, so never pass a partial batch. Changed documents are deleted from the vector store before the new embeddings exist, so a failure in between loses them. In duplicates-only mode the hash is saved before processing, so a failed document is skipped next time. Without a vector store, upsert falls back to duplicates-only with just a warning.

### vercel/ai

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/ai-agents/vendored/ai/) · [upstream](https://github.com/vercel/ai)

TypeScript toolkit for model calls, tools and chat UIs. Many helpers are small single-purpose files.

- **Complete half-finished JSON**: [`packages/ai/src/util/fix-json.ts:28`](../../ai-and-agents/ai-agents/vendored/ai/packages/ai/src/util/fix-json.ts#L28) `fixJson`. One pass, one file, no imports. Cuts streamed JSON at the last valid point and closes open strings, lists and objects, so you can show partial results.
- **Signed tool approvals**: [`packages/ai/src/generate-text/tool-approval-signature.ts:61`](../../ai-and-agents/ai-agents/vendored/ai/packages/ai/src/generate-text/tool-approval-signature.ts#L61) `signToolApproval`. Signs the approval id, tool call, tool name and a hash of the input, so a browser cannot approve one call and swap in another. validate-tool-approvals.ts checks it again before the tool runs.
- **Trim chat history**: [`packages/ai/src/generate-text/prune-messages.ts:17`](../../ai-and-agents/ai-agents/vendored/ai/packages/ai/src/generate-text/prune-messages.ts#L17) `pruneMessages`. Drops old reasoning and tool calls, all of them or only for named tools, and keeps calls, results and approvals that belong together.
- **Redirects checked on every hop**: [`packages/provider-utils/src/fetch-with-validated-redirects.ts:125`](../../ai-and-agents/ai-agents/vendored/ai/packages/provider-utils/src/fetch-with-validated-redirects.ts#L125) `fetchWithValidatedRedirects`. Checks each redirect target, refuses a drop from HTTPS to HTTP and removes headers when the origin changes.
- Use it to: show structured output while it streams; sign tool approvals so clients cannot fake them; trim tool calls from chat history; fetch files from URLs in Node
- Copy with it: `packages/ai/src/util/canonical-hash.ts`; `packages/ai/src/generate-text/validate-tool-approvals.ts`; `packages/provider-utils/src/validate-download-url.ts`
- Needs: Web Crypto for signatures; @ai-sdk/provider-utils
- Change: fix-json.ts copies as it is. The signature file needs canonical-hash.ts and a base64 helper. pruneMessages needs your message shape to match the SDK's.
- Watch out: The URL check looks only at the address text and does not resolve DNS, so a public name that points to a private IP passes unless you supply a fetch that checks on connect. Approvals are signed only if you set a secret, and the signature has no expiry. fixJson is for cut-off JSON, not for wrongly written JSON. pruneMessages counts messages, not tokens.

### ianwieds/awesome-ai-agents

**Reference only** · `CC0-1.0` · link only · [upstream](https://github.com/ianwieds/awesome-ai-agents)

A curated README of one-line links to agent frameworks, coding agents, browser agents, memory, sandboxes, gateways, evals and safety tools. There is no application code.

- **Categorised list of agent tools**: [`README.md`](https://github.com/ianwieds/awesome-ai-agents/blob/dd97d2862ac694f7ea29fcd33efac8873946f5dd/README.md) (upstream). Groups projects by the job they do, so it is a quick way to find candidates. Each entry is one line, so still read the code of anything you pick.
- **Nightly list upkeep workflow**: [`.github/workflows/maintenance.yml`](https://github.com/ianwieds/awesome-ai-agents/blob/dd97d2862ac694f7ea29fcd33efac8873946f5dd/.github/workflows/maintenance.yml) (upstream). Runs on a schedule and on push, with a concurrency group so two runs do not race to push to the same branch.
- Use it to: find an AI agent framework; compare agent sandboxes and memory tools; schedule automatic upkeep of a link list
- Change: Use it to find names, not code. If you copy the workflow, pin the external action to a commit SHA.
- Watch out: The workflow hands all work to the external action ianwieds/awesome-kit, pinned only to a tag and given contents: write. The link checking logic is not in this repo.
- README says otherwise: The README says every link was checked when added and had recent commits. The checking code is not in this repo, so that could not be confirmed.

### langgenius/dify

**Reference only** · `Dify Open Source (Modified Apache-2.0)` · link only · [upstream](https://github.com/langgenius/dify)

Full platform for AI apps, workflows and RAG. The parts read are its outbound HTTP client, which sends user-controlled requests through a filtering proxy with retries, and its Redis limiter for simultaneous requests.

- **Outbound client for user-controlled URLs**: [`api/core/helper/ssrf_proxy.py:216`](https://github.com/langgenius/dify/blob/e805f88244ebf94fc15b4e4bbabfb1b822780363/api/core/helper/ssrf_proxy.py#L216) (upstream) `make_request`. Shares a connection pool between tenants but gives each request its own cookie jar, so one tenant's Set-Cookie never reaches another. Retries 429 and 5xx with back-off, tells a proxy block from a real 403 by the Squid headers, and buffer_response caps the bytes read.
- **Concurrency slots in Redis**: [`api/core/app/features/rate_limiting/rate_limit.py:46`](https://github.com/langgenius/dify/blob/e805f88244ebf94fc15b4e4bbabfb1b822780363/api/core/app/features/rate_limiting/rate_limit.py#L46) (upstream) `RateLimit`. Counts open requests rather than requests per minute, wraps the response generator so the slot is freed on end or error, and drops slots older than 10 minutes left by crashed processes.
- Use it to: send user-supplied URLs through an SSRF proxy; limit concurrent LLM requests per app; keep a slot while a stream is open
- Needs: httpx; Redis; a Squid (or similar) forward proxy
- Change: Do not copy: the licence adds conditions to Apache-2.0, including no multi-tenant service without permission. Run Dify as its own service and call its API, or write these two patterns yourself.
- Watch out: The Python client does no IP checks: with no SSRF_PROXY_* setting it sends requests directly and offers no protection. Retries also apply to POST. The slot check reads the count and then writes, in two steps, so bursts can exceed the limit; requests that last over 10 minutes lose their slot.

### openai/openai-cookbook

**Reference only** · `MIT` · link only · [upstream](https://github.com/openai/openai-cookbook)

Collection of OpenAI notebooks, articles and small example apps. Most is teaching material; the agents_api folder has a few complete small services.

- **Read-only warehouse tool**: [`examples/agents_api/apps/data_analyst/warehouse.py:22`](https://github.com/openai/openai-cookbook/blob/98421a5ff3fb7445869589d545782618a2078789/examples/agents_api/apps/data_analyst/warehouse.py#L22) (upstream) `Warehouse`. Opens the database connection itself as read-only with a 30 second limit, checks table names against the real list, caps rows, and limits SQLite work so one recursive query cannot hang the demo.
- **Webhook that starts or resumes a VM**: [`examples/agents_api/sandboxes/aws/webhook_managed/handler.py:18`](https://github.com/openai/openai-cookbook/blob/98421a5ff3fb7445869589d545782618a2078789/examples/agents_api/sandboxes/aws/webhook_managed/handler.py#L18) (upstream) `reconcile`. Reads the current session instead of trusting the event, reuses a recorded VM, and stops the new VM if saving its id fails. The handler checks the signature on the raw body and logs only the error type.
- Use it to: let an agent query a database read-only; start a sandbox VM from an OpenAI webhook; find OpenAI API examples
- Needs: openai; psycopg; boto3
- Change: Give the warehouse a database user that has only SELECT rights. Add a lock per session before starting a VM.
- Watch out: The SQL check only looks for SELECT or WITH and no semicolon. In Postgres a SELECT can call set_config to turn read-only mode off for later statements, so the database user must be read-only too. Two webhook deliveries at once could both start a VM, because nothing locks the session.

### punkpeye/awesome-mcp-servers

**Reference only** · `MIT` · link only · [upstream](https://github.com/punkpeye/awesome-mcp-servers)

A very large README of links to MCP servers, marked by language, local or cloud scope and operating system, plus a GitHub workflow that checks each submission.

- **Submission checker that never runs PR code**: [`.github/workflows/check-glama.yml`](https://github.com/punkpeye/awesome-mcp-servers/blob/27d0c81b97dd7de56024be6db7a698ba8188715a/.github/workflows/check-glama.yml) (upstream). Uses pull_request_target but checks out only the base branch and reads the diff through the API, so a stranger's code is never run with write rights. Finds duplicate URLs, checks emoji and owner/repo names, and updates one comment through hidden markers instead of posting again. Actions are pinned to a SHA.
- **MCP server list**: [`README.md`](https://github.com/punkpeye/awesome-mcp-servers/blob/27d0c81b97dd7de56024be6db7a698ba8188715a/README.md) (upstream). Emoji legend shows language, local or cloud, and OS, so you can filter with a text search.
- Use it to: find an MCP server for a service; validate pull requests to a curated list; safely use pull_request_target in GitHub Actions
- Change: Search README.md with grep; at about 1.8 MB it will not fit in one model context. For your own list, remove the Glama badge rules from the workflow.
- Watch out: The workflow reads only the first 100 changed files and comments, and GitHub leaves out the patch text for very large diffs. It asks for a badge from glama.ai, the list owner's own site. Listed servers are not security reviewed.

### vllm-project/vllm

**Reference only** · `Apache-2.0` · link only · [upstream](https://github.com/vllm-project/vllm)

GPU inference engine and server for LLMs. The parts read turn generated tokens into streamed text with stop strings, and manage fixed-size cache blocks so requests with the same prefix share memory.

- **Streaming detokenizer with stop strings**: [`vllm/v1/engine/detokenizer.py:115`](https://github.com/vllm-project/vllm/blob/34983c8c8381b2ed5aa1a97c1541876edcc0fbfb/vllm/v1/engine/detokenizer.py#L115) (upstream) `BaseIncrementalDetokenizer`. Holds back the last characters that could be the start of a stop string so it never leaks to the client, picks the stop string that ends first, respects min_tokens, and drops tokens produced after the stop.
- **Reference-counted cache blocks**: [`vllm/v1/core/block_pool.py:109`](https://github.com/vllm-project/vllm/blob/34983c8c8381b2ed5aa1a97c1541876edcc0fbfb/vllm/v1/core/block_pool.py#L109) (upstream) `BlockPool`. Freed blocks keep their hash and stay findable until reused, so the free list doubles as an eviction queue; touching a cached block takes it out of that queue in place.
- Use it to: serve an open model with an OpenAI-style API; stream tokens with stop strings; prefix cache for LLM inference
- Needs: PyTorch and a supported accelerator; transformers and tokenizers
- Change: Run it as a server and call it over HTTP. check_stop_strings in detokenizer.py is a self-contained function if you only need stop-string trimming.
- Watch out: Block pool and scheduler change often and depend on each other, so they are not practical to lift out. The fast detokenizer resets its stream after an invalid-prefix error, which may garble a few characters. Performance claims were not checked.

---
[← AI Agents, LLM Frameworks, MCP & Local Serving](./README.md) · [All best parts](../../BEST-PARTS.md)
