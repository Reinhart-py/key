# Best Parts Index

**Do not build it from scratch.** Find your task below, open the file named there, and reuse it. Each entry was written after reading the project's code, not its README.

856 of 955 projects read: 205 reuse as is, 351 adapt, 279 reference only, 21 skip.

```bash
python scripts/find.py --code verify webhook signature     # search every best part by task
```

- **Reuse as is**: copy or import it nearly unchanged. **Adapt**: good core that needs untangling. **Reference only**: learn from it, do not copy, usually because of its licence. **Skip**: nothing worth taking.
- Line numbers and symbols are checked against the files by `scripts/collection_best.py`. The code was read, **not run**: test what you take.
- Keep each package's `LICENSE` with the code you copy.
- Machine-readable: [`BEST-PARTS.json`](./BEST-PARTS.json). How entries are written: [contract](./collection/best-parts/CONTRACT.md).

## [AI Agents, LLM Frameworks, MCP & Local Serving](./ai-and-agents/ai-agents/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Build an agent workflow that survives crashes and waits for people | **langchain-ai/langgraph** [`libs/langgraph/langgraph/pregel/_algo.py:233`](./ai-and-agents/ai-agents/vendored/langgraph/libs/langgraph/langgraph/pregel/_algo.py#L233) | Saves every round with pending parallel writes, so finished work is kept, and resumes from an interrupt. |
| Fetch a URL that a user or model supplied | **BerriAI/litellm** [`litellm/litellm_core_utils/url_utils.py:620`](./ai-and-agents/ai-agents/vendored/litellm/litellm/litellm_core_utils/url_utils.py#L620) | Checks each redirect and pins HTTP to the checked address, which closes the DNS gap that gpt-researcher admits. |
| Shorten a long agent history without breaking tool calls | **microsoft/semantic-kernel** [`python/semantic_kernel/contents/history_reducer/chat_history_reducer_utils.py:63`](./ai-and-agents/ai-agents/vendored/semantic-kernel/python/semantic_kernel/contents/history_reducer/chat_history_reducer_utils.py#L63) | Small, easy to port, and keeps every remaining tool result with its call. |
| Run untrusted agent code in isolation | **kubernetes-sigs/agent-sandbox** [`extensions/controllers/sandboxclaim_controller.go:1423`](./ai-and-agents/ai-agents/vendored/agent-sandbox/extensions/controllers/sandboxclaim_controller.go#L1423) | On Kubernetes it gives each agent its own pod and hands out warm ones with careful ownership transfer. |
| Give an agent custom tools and control which ones may run | **anthropics/claude-agent-sdk-python** [`src/claude_agent_sdk/_internal/sdk_mcp_bridge.py:343`](./ai-and-agents/ai-agents/vendored/claude-agent-sdk-python/src/claude_agent_sdk/_internal/sdk_mcp_bridge.py#L343) | Tools run in your own process and a callback can allow, deny or edit each call. |
| Turn functions or JSON Schema into tool definitions | **crewAIInc/crewAI** [`lib/crewai/src/crewai/utilities/pydantic_schema_utils.py:1009`](./ai-and-agents/ai-agents/vendored/crewAI/lib/crewai/src/crewai/utilities/pydantic_schema_utils.py#L1009) | Goes from JSON Schema to Pydantic with circular refs, and cleans schemas for three providers' strict modes. |
| Get valid JSON out of a model | **ggml-org/llama.cpp** [`common/json-schema-to-grammar.cpp:358`](./ai-and-agents/ai-agents/vendored/llama.cpp/common/json-schema-to-grammar.cpp#L358) | Restricts the model while it writes, so there is little left to repair. |
| Build a deep web research agent | **assafelovic/gpt-researcher** [`gpt_researcher/skills/deep_research.py:266`](./ai-and-agents/ai-agents/vendored/gpt-researcher/gpt_researcher/skills/deep_research.py#L266) | The only one here with a finished search, follow-up and report loop, including limits on breadth and depth. |
| Route and fall back between model providers | **Portkey-AI/gateway** [`src/handlers/handlerUtils.ts:476`](./ai-and-agents/ai-agents/vendored/gateway/src/handlers/handlerUtils.ts#L476) | Fallback, load balancing and rules can be nested in one config. |
| Ask a person before a tool runs | **humanlayer/humanlayer** [`apps/riptide-daemon/src/effects/services/claude-sessions/workflows/approvals.ts:62`](./ai-and-agents/ai-agents/vendored/humanlayer/apps/riptide-daemon/src/effects/services/claude-sessions/workflows/approvals.ts#L62) | Shows the full wait: allow list, saved request, decision, abort, and deny on error. |
| Give an agent safe file access | **modelcontextprotocol/servers** [`src/filesystem/path-validation.ts:109`](./ai-and-agents/ai-agents/examples/mcp-reference-servers/src/filesystem/path-validation.ts#L109) | Small path check that also covers Windows tricks, with matching edit and delete code beside it. |
| Show structured output while it streams | **vercel/ai** [`packages/ai/src/util/fix-json.ts:28`](./ai-and-agents/ai-agents/vendored/ai/packages/ai/src/util/fix-json.ts#L28) | One file with no imports that turns cut-off JSON into valid JSON. |

## [Browser & Computer-Use Agents](./ai-and-agents/browser-agents/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Let a Python agent use a browser | **browser-use/browser-use** [`browser_use/ax.py:260`](./ai-and-agents/browser-agents/vendored/browser-use/browser_use/ax.py#L260) | Acts by element id with clear refusals, and most of the project's code is in the local copy. |
| Limit which sites an agent can open | **browser-use/browser-use** [`browser_use/domains.py:198`](./ai-and-agents/browser-agents/vendored/browser-use/browser_use/domains.py#L198) | Careful URL matching plus a guard that covers every tab. |
| Click an element that may be covered | **browserbase/stagehand** [`packages/extension/dom/locatorScripts/scripts.ts:112`](./ai-and-agents/browser-agents/vendored/stagehand/packages/extension/dom/locatorScripts/scripts.ts#L112) | One page function with no imports that tries many points and scroll positions. |
| Give an LLM a page with iframes | **browserbase/stagehand** [`packages/extension/understudy/a11y/snapshot/capture.ts:42`](./ai-and-agents/browser-agents/vendored/stagehand/packages/extension/understudy/a11y/snapshot/capture.ts#L42) | Joins all frames into one outline with ids that map to XPaths. |
| Check that a desktop action worked | **trycua/cua** [`libs/cua-driver/rust/crates/cua-driver-core/src/expectation.rs:422`](./ai-and-agents/browser-agents/vendored/cua/libs/cua-driver/rust/crates/cua-driver-core/src/expectation.rs#L422) | Keeps unknown apart from failed and needs stable samples. |
| Control a desktop from screenshots only | **simular-ai/Agent-S** [`gui_agents/s3/agents/grounding.py:180`](./ai-and-agents/browser-agents/vendored/Agent-S/gui_agents/s3/agents/grounding.py#L180) | Separate pointing model and OCR text targeting need no accessibility tree. |

## [Chatbots & Customer Support Platforms](./ai-and-agents/chatbots/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Build a Slack bot | **slackapi/bolt-js** [`src/App.ts:897`](./ai-and-agents/chatbots/vendored/bolt-js/src/App.ts#L897) | Handles signatures, tokens and deadlines for you. |
| WhatsApp support inbox with several agents | **chatwoot/chatwoot** [`app/services/whatsapp/incoming_message_base_service.rb:4`](./ai-and-agents/voice-agents/vendored/chatwoot/app/services/whatsapp/incoming_message_base_service.rb#L4) | Covers duplicates, media and conversation reuse. |
| Bot that fills in a form by asking questions | **RasaHQ/rasa** [`rasa/core/actions/forms.py:432`](./ai-and-agents/chatbots/vendored/rasa/rasa/core/actions/forms.py#L432) | Clear next-empty-field loop with a check for each answer. |
| LLM agent that writes code to call tools | **botpress/botpress** [`packages/llmz/src/vm/drivers/quickjs.ts:37`](./ai-and-agents/chatbots/vendored/botpress/packages/llmz/src/vm/drivers/quickjs.ts#L37) | Has a real sandbox with memory and time limits. |

## [Coding Agents](./ai-and-agents/coding-agents/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Edit tool that applies find-and-replace from a model | **anomalyco/opencode** [`packages/core/src/tool/plugin/edit.ts:182`](./ai-and-agents/coding-agents/vendored/opencode/packages/core/src/tool/plugin/edit.ts#L182) | Refuses unclear matches, keeps line endings and gives the model a useful hint on a miss. |
| Apply multi-line patches written by a model | **openai/codex** [`codex-rs/apply-patch/src/seek_sequence.rs:12`](./ai-and-agents/coding-agents/vendored/codex/codex-rs/apply-patch/src/seek_sequence.rs#L12) | Short, no dependencies, and gets looser only when stricter matching fails. |
| Give an AI agent an overview of a large repository | **Aider-AI/aider** [`aider/repomap.py:42`](./ai-and-agents/coding-agents/vendored/aider/aider/repomap.py#L42) | Ranks symbols by use and fits the result to a token budget. |
| Undo changes made by a coding agent | **cline/cline** [`sdk/packages/core/src/hooks/checkpoint-hooks.ts:497`](./ai-and-agents/coding-agents/vendored/cline/sdk/packages/core/src/hooks/checkpoint-hooks.ts#L497) | Saves untracked files too, without touching the user's index or stash list. |
| Stop an agent that repeats itself | **google-gemini/gemini-cli** [`packages/core/src/services/loopDetectionService.ts:133`](./ai-and-agents/coding-agents/vendored/gemini-cli/packages/core/src/services/loopDetectionService.ts#L133) | Finds repeating tool cycles and repeated text without a model call. |
| Run agent commands on Linux without network access | **openai/codex** [`codex-rs/linux-sandbox/src/seccomp.rs:101`](./ai-and-agents/coding-agents/vendored/codex/codex-rs/linux-sandbox/src/seccomp.rs#L101) | Enforced by the kernel and covers common ways around a simple socket block. |

## [MCP Servers, SDKs & Gateways](./ai-and-agents/mcp/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Build an MCP server or client in Python | **modelcontextprotocol/python-sdk** [`src/mcp/client/client.py:232`](./ai-and-agents/mcp/vendored/python-sdk/src/mcp/client/client.py#L232) | Official and complete on both sides, with the most careful process shutdown and OAuth client of this group. |
| Build an MCP server in a compiled language | **modelcontextprotocol/go-sdk** [`mcp/streamable.go:47`](./ai-and-agents/mcp/vendored/go-sdk/mcp/streamable.go#L47) | Official Go SDK with session ownership, rebinding checks and bounded resume in one package. |
| Fetch a URL given by a user or model without SSRF | **docker/mcp-gateway** [`pkg/remoteurl/remoteurl.go:238`](./ai-and-agents/mcp/vendored/mcp-gateway/pkg/remoteurl/remoteurl.go#L238) | Checks at dial time and connects to the checked IP, uses only the Go standard library and has tests. |
| Let an agent query Postgres safely | **crystaldba/postgres-mcp** [`src/postgres_mcp/sql/safe_sql.py:111`](./ai-and-agents/mcp/vendored/postgres-mcp/src/postgres_mcp/sql/safe_sql.py#L111) | Allow list of statements and functions on the real Postgres parser, plus a read-only transaction and timeout. |
| Clean untrusted text before a model reads it | **github/github-mcp-server** [`pkg/sanitize/sanitize.go:22`](./ai-and-agents/mcp/vendored/github-mcp-server/pkg/sanitize/sanitize.go#L22) | Removes hidden characters, HTML and code fence tricks and repeats after decoding entities. |
| Offer MCP tools to an app that only speaks REST | **open-webui/mcpo** [`src/mcpo/utils/main.py:328`](./ai-and-agents/mcp/vendored/mcpo/src/mcpo/utils/main.py#L328) | Creates a typed POST route and OpenAPI docs for each tool, with reconnect. |
| Let MCP clients log in through GitHub, Google or Azure | **PrefectHQ/fastmcp** [`fastmcp_slim/fastmcp/server/auth/oauth_proxy/proxy.py:227`](./ai-and-agents/mcp/vendored/fastmcp/fastmcp_slim/fastmcp/server/auth/oauth_proxy/proxy.py#L227) | Bridges clients that register themselves and providers that need one fixed app. |
| Limit what an agent can do on a live system | **containers/kubernetes-mcp-server** [`pkg/kubernetes/accesscontrol_round_tripper.go:26`](./ai-and-agents/mcp/vendored/kubernetes-mcp-server/pkg/kubernetes/accesscontrol_round_tripper.go#L26) | Puts the deny list in the HTTP layer, so a new tool cannot forget it. |
| Put a stdio MCP server on the web | **supercorp-ai/supergateway** [`src/lib/processPool.ts:175`](./ai-and-agents/mcp/vendored/supergateway/src/lib/processPool.ts#L175) | Limits, queues and restarts the child processes, and can keep users apart. |
| Combine several MCP servers into one | **mcp-use/mcp-use** [`libraries/typescript/packages/server/src/mcp-proxy.ts:465`](./ai-and-agents/mcp/vendored/mcp-use/libraries/typescript/packages/server/src/mcp-proxy.ts#L465) | Small, needs no database, and one dead server does not stop the rest. |
| Connect to MCP servers that need OAuth | **modelcontextprotocol/typescript-sdk** [`packages/client/src/client/auth.ts:194`](./ai-and-agents/mcp/vendored/typescript-sdk/packages/client/src/client/auth.ts#L194) | Official client login with discovery, registration, refresh and login-server checks. |
| Turn a REST API into MCP tools | **makenotion/notion-mcp-server** [`src/openapi-mcp-server/openapi/parser.ts:11`](./ai-and-agents/mcp/vendored/notion-mcp-server/src/openapi-mcp-server/openapi/parser.ts#L11) | Builds the tools from an OpenAPI file and copes with circular schemas and file uploads. |
| Ask the user before a risky tool call | **supabase/mcp** [`packages/mcp-server-supabase/src/tools/confirmation.ts:312`](./ai-and-agents/mcp/vendored/supabase-mcp/packages/mcp-server-supabase/src/tools/confirmation.ts#L312) | Ties the approval to the exact arguments and handles declined, cancelled and expired. |
| Let an agent use a browser | **microsoft/playwright-mcp** [`index.js:19`](./ai-and-agents/mcp/vendored/playwright-mcp/index.js#L19) | Ready to install, and one function embeds it in your own server. |

## [Agent Memory, Evaluation & Tracing](./ai-and-agents/memory-and-evals/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Give a chat agent long-term memory | **mem0ai/mem0** [`mem0/memory/main.py:881`](./ai-and-agents/memory-and-evals/vendored/mem0/mem0/memory/main.py#L881) | The full add path is in one method, with dedupe and guards against invented ids. |
| Merge keyword and vector search results | **hindsightai/hindsight** [`hindsight-api-slim/hindsight_api/engine/search/fusion.py:49`](./ai-and-agents/memory-and-evals/vendored/hindsight/hindsight-api-slim/hindsight_api/engine/search/fusion.py#L49) | Small rank fusion functions that need no score calibration. |
| Re-index only what changed in a document | **topoteretes/cognee** [`cognee/modules/chunking/incremental_chunking.py:223`](./ai-and-agents/memory-and-evals/vendored/cognee/cognee/modules/chunking/incremental_chunking.py#L223) | Standard library only, with an exact check that no text was lost. |
| Count tokens and cost across LLM providers | **langfuse/langfuse** [`packages/shared/src/server/otel/OtelIngestionProcessor.ts:618`](./ai-and-agents/memory-and-evals/vendored/langfuse/packages/shared/src/server/otel/OtelIngestionProcessor.ts#L618) | Covers the double-counting traps in cached and reasoning tokens for many SDKs. |
| Score LLM output with a judge model | **confident-ai/deepeval** [`deepeval/metrics/g_eval/utils.py:369`](./ai-and-agents/memory-and-evals/vendored/deepeval/deepeval/metrics/g_eval/utils.py#L369) | Token probabilities give a finer score than one integer. |
| Run user-written Python safely | **comet-ml/opik** [`apps/opik-python-backend/src/opik_backend/executor_docker.py:131`](./ai-and-agents/memory-and-evals/vendored/opik/apps/opik-python-backend/src/opik_backend/executor_docker.py#L131) | One-use containers with no network, dropped capabilities and hard limits. |
| Fetch a user-supplied URL without SSRF | **vibrantlabsai/ragas** [`src/ragas/_safe_fetch.py:197`](./ai-and-agents/memory-and-evals/vendored/ragas/src/ragas/_safe_fetch.py#L197) | One Python file with two dependencies that checks redirects and the connected address. |

## [Speech Models (ASR, TTS, S2S)](./ai-and-agents/speech-models/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Transcribe audio files in Python | **SYSTRAN/faster-whisper** [`faster_whisper/transcribe.py:110`](./ai-and-agents/speech-models/vendored/faster-whisper/faster_whisper/transcribe.py#L110) | Same Whisper loop with built-in silence skipping and batching. |
| Transcript with speaker names and word times | **m-bain/whisperX** [`whisperx/diarize.py:196`](./ai-and-agents/speech-models/vendored/whisperX/whisperx/diarize.py#L196) | Joins transcription, word alignment and speaker labels. |
| Detect when a person starts and stops talking | **snakers4/silero-vad** [`src/silero_vad/utils_vad.py:421`](./ai-and-agents/speech-models/vendored/silero-vad/src/silero_vad/utils_vad.py#L421) | Small model with both file and live modes. |
| Live offline speech-to-text on a small device | **alphacep/vosk-api** [`src/recognizer.cc:368`](./ai-and-agents/speech-models/vendored/vosk-api/src/recognizer.cc#L368) | True streaming, end-of-speech signal and phrase lists. |
| Read LLM answers aloud as they arrive | **hexgrad/kokoro** [`kokoro.js/src/splitter.js:109`](./ai-and-agents/speech-models/vendored/kokoro/kokoro.js/src/splitter.js#L109) | The splitter turns streamed text into full sentences and has no dependencies. |
| Clone a voice from a short recording | **QwenLM/Qwen3-TTS** [`qwen_tts/inference/qwen3_tts_model.py:356`](./ai-and-agents/speech-models/vendored/Qwen3-TTS/qwen_tts/inference/qwen3_tts_model.py#L356) | Lets you prepare a voice once and reuse it for many lines. |
| Voice assistant the user can interrupt | **huggingface/speech-to-speech** [`src/speech_to_speech/baseHandler.py:31`](./ai-and-agents/speech-models/vendored/speech-to-speech/src/speech_to_speech/baseHandler.py#L31) | Separate stages, so you can change the speech or language model. |

## [Real-Time Voice Agents](./ai-and-agents/voice-agents/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Connect Asterisk phone calls to an AI agent | **ictinnovations/asterisk-ai-voice-agent** [`asterisk_ai_voice_agent/transport.py:136`](./ai-and-agents/voice-agents/vendored/asterisk-ai-voice-agent/asterisk_ai_voice_agent/transport.py#L136) | Small, and handles pacing and interruption for both of Asterisk's audio connections. |
| Connect Twilio phone audio to a voice AI pipeline | **pipecat-ai/pipecat** [`src/pipecat/serializers/twilio.py:58`](./ai-and-agents/voice-agents/vendored/pipecat/src/pipecat/serializers/twilio.py#L58) | Covers audio conversion, stopping queued speech, keypad digits and hang-up in one class. |
| Keep speaking when a text-to-speech provider fails | **livekit/agents** [`livekit-agents/livekit/agents/tts/fallback_adapter.py:75`](./ai-and-agents/voice-agents/vendored/agents/livekit-agents/livekit/agents/tts/fallback_adapter.py#L75) | Never repeats a half-heard sentence and tests failed providers in the background. |
| Decide when a caller has finished speaking | **pipecat-ai/pipecat** [`src/pipecat/audio/turn/smart_turn/base_smart_turn.py:52`](./ai-and-agents/voice-agents/vendored/pipecat/src/pipecat/audio/turn/smart_turn/base_smart_turn.py#L52) | Judges the audio itself with a local model and falls back to a silence limit. |
| Run outbound call campaigns within concurrency limits | **dograh-hq/dograh** [`api/services/call_concurrency/rate_limiter.py:25`](./ai-and-agents/voice-agents/vendored/dograh/api/services/call_concurrency/rate_limiter.py#L25) | Checks customer and campaign limits together in Redis and frees slots after crashes. |
| Predictive dialling that avoids calls nobody can take | **rasonyang/ai-native-callcenter** [`internal/campaign/capacity.go:211`](./ai-and-agents/voice-agents/vendored/ai-native-callcenter/internal/campaign/capacity.go#L211) | Sets the pace from recent answer rates with a safety margin and stops when overflow rises. |
| Convert and resample phone audio in Go | **rasonyang/ai-native-callcenter** [`internal/media/g711.go:127`](./ai-and-agents/voice-agents/vendored/ai-native-callcenter/internal/media/g711.go#L127) | Standard-library code for both phone codecs, with a streaming downsampler beside it. |

## [Awesome Indexes & Machine-Readable Discovery](./awesome-indexes/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Find self-hosted apps by category, licence and activity | **stack127labs/awesome-self-hosted-apps** [`data/apps.json`](./awesome-indexes/vendored/awesome-self-hosted-apps/data/apps.json) | The only structured data here, with status, stars and Docker support for 5,739 apps. |
| Load an app catalogue into a spreadsheet or database | **stack127labs/awesome-self-hosted-apps** [`data/apps.csv`](./awesome-indexes/vendored/awesome-self-hosted-apps/data/apps.csv) | One row per app, matching the JSON exactly. |
| Pick a free replacement for a paid online service | **awesome-selfhosted/awesome-selfhosted** [`README.md`](https://github.com/awesome-selfhosted/awesome-selfhosted/blob/8a34cbd2d7452d5afca83b02bcc9f1d5108f8078/README.md) (upstream) | 83 descriptions name the product they replace, and apps that depend on outside proprietary services are marked. |
| Find the best list for a language or topic | **sindresorhus/awesome** [`readme.md`](./awesome-indexes/vendored/sindresorhus-awesome/readme.md) | Covers topics well beyond self-hosting and points to 675 specialist lists. |

## [Privacy-First Web & Product Analytics](./business-operations/analytics/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Add simple visitor analytics to your own app | **umami-software/umami** [`src/lib/collection-session.ts:12`](./business-operations/analytics/vendored/umami/src/lib/collection-session.ts#L12) | MIT and compact: ids without cookies, intake endpoint, schema and reports for PostgreSQL or ClickHouse. |
| Design a ClickHouse schema for events | **umami-software/umami** [`db/clickhouse/schema.sql:113`](./business-operations/analytics/examples/umami-schema/db/clickhouse/schema.sql#L113) | Raw events plus an hourly rollup in one readable file, included locally. |
| Calculate funnels with optional steps and time limits | **PostHog/posthog** [`funnel-udf/src/steps.rs:60`](./business-operations/analytics/vendored/posthog/funnel-udf/src/steps.rs#L60) | Covers exclusions, optional steps and events at the same moment. |
| Write many events to ClickHouse | **plausible/analytics** [`lib/plausible/ingestion/write_buffer.ex:54`](https://github.com/plausible/analytics/blob/d763379c577ae33cad7c6fd57d3fa9d28d07468e/lib/plausible/ingestion/write_buffer.ex#L54) (upstream) | Short example of a buffer that flushes by size, time and shutdown. AGPL: rebuild the idea and add retries. |
| Keep each customer's data apart in generated SQL | **PostHog/posthog** [`posthog/hogql/printer/clickhouse.py:88`](./business-operations/analytics/vendored/posthog/posthog/hogql/printer/clickhouse.py#L88) | The filter is added by the SQL writer to every table. |
| Give staff dashboards over existing databases | **metabase/metabase** [`src/metabase/query_processor/middleware/cache.clj:272`](https://github.com/metabase/metabase/blob/21c111562ef33b149748c1442751e6f9b81a4a67/src/metabase/query_processor/middleware/cache.clj#L272) (upstream) | Ready service with safe SQL templates and a cache for slow reports. |

## [Appointment & Service Scheduling](./business-operations/booking/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Calculate free appointment times | **alextselegidis/easyappointments** [`application/libraries/Availability.php:61`](https://github.com/alextselegidis/easyappointments/blob/b81e68d732db079dea595b3a94cdb3ad2420c340/application/libraries/Availability.php#L61) (upstream) | Covers breaks, exceptions, time off, group seats, minimum notice and booking limits. |
| Connect to a calendar server the user types in | **alextselegidis/easyappointments** [`application/libraries/Caldav_sync.php:528`](https://github.com/alextselegidis/easyappointments/blob/b81e68d732db079dea595b3a94cdb3ad2420c340/application/libraries/Caldav_sync.php#L528) (upstream) | Blocks private addresses, DNS tricks and cross-server redirects before connecting. |

## [Document Management & Archiving (DMS)](./business-operations/document-management/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Split a scanned batch into separate documents | **paperless-ngx/paperless-ngx** [`src/documents/barcodes.py:88`](https://github.com/paperless-ngx/paperless-ngx/blob/1965f35d70899bfe21f256463d4a222ac278edde/src/documents/barcodes.py#L88) (upstream) | Reads separator, archive-number and tag barcodes and avoids endless re-splitting. No equivalent was found in the sismics/docs code read. |
| File documents automatically from past examples | **paperless-ngx/paperless-ngx** [`src/documents/classifier.py:115`](https://github.com/paperless-ngx/paperless-ngx/blob/1965f35d70899bfe21f256463d4a222ac278edde/src/documents/classifier.py#L115) (upstream) | Learns from your own archive on your server and leaves uncertain documents alone. |
| Send a document through approval steps | **sismics/docs** [`docs-web/src/main/java/com/sismics/docs/rest/resource/RouteResource.java:135`](https://github.com/sismics/docs/blob/3e2a968b698e2addc1cd56dc0f52e33d861cb4c4/docs-web/src/main/java/com/sismics/docs/rest/resource/RouteResource.java#L135) (upstream) | Has assigned steps, approve or reject outcomes, and access that moves with the step. |
| Search file contents while respecting permissions | **sismics/docs** [`docs-core/src/main/java/com/sismics/docs/core/util/indexing/LuceneIndexingHandler.java:238`](https://github.com/sismics/docs/blob/3e2a968b698e2addc1cd56dc0f52e33d861cb4c4/docs-core/src/main/java/com/sismics/docs/core/util/indexing/LuceneIndexingHandler.java#L238) (upstream) | Keeps access rules in SQL, so sharing changes work without reindexing. |

## [Customer Helpdesk, Ticketing & SLA](./business-operations/helpdesk/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Work out SLA deadlines in business hours | **Open-HelpDesk/open-helpdesk** [`packages/rules/src/business-hours.ts:150`](https://github.com/Open-HelpDesk/open-helpdesk/blob/5818c7b182ad990546a34a7842c712e3b9c62140/packages/rules/src/business-hours.ts#L150) (upstream) | One file with no library needs; handles clock changes, breaks and holidays. AGPL: rewrite it. |
| Pause an SLA while waiting for the customer | **frappe/helpdesk** [`helpdesk/helpdesk/doctype/hd_service_level_agreement/hd_service_level_agreement.py:216`](https://github.com/frappe/helpdesk/blob/728ebc3dcfc490b83a913e030d313a498e288f2f/helpdesk/helpdesk/doctype/hd_service_level_agreement/hd_service_level_agreement.py#L216) (upstream) | Counts held time in working hours and handles reopened tickets. |
| Match an email reply to the right ticket | **zammad/zammad** [`app/models/channel/filter/follow_up_check.rb:5`](https://github.com/zammad/zammad/blob/fb5f344cd1705aab3059a6372c163ed6943666a9/app/models/channel/filter/follow_up_check.rb#L5) (upstream) | Checks ticket number, then mail headers with a subject check. |
| Accept inbound email from Brevo or Mailjet | **Open-HelpDesk/open-helpdesk** [`packages/mail/src/inbound-adapters.ts:118`](https://github.com/Open-HelpDesk/open-helpdesk/blob/5818c7b182ad990546a34a7842c712e3b9c62140/packages/mail/src/inbound-adapters.ts#L118) (upstream) | Turns both formats into one shape and never fails on bad input. |
| Copy ticket code into a closed product | **helpyio/helpy** [`lib/email_processor.rb:1`](./business-operations/helpdesk/vendored/helpy/lib/email_processor.rb#L1) | The only MIT project here. Fix the reply matching before use. |
| Run a full support desk with chat and WhatsApp | **abhinavxd/libredesk** [`internal/sla/sla.go:948`](https://github.com/abhinavxd/libredesk/blob/eccb00340f494d6cb3990b15d2259645ff8a32e1/internal/sla/sla.go#L948) (upstream) | One Go program with email, live chat, WhatsApp, rules and SLAs. |

## [Learning Management Systems (LMS)](./business-operations/lms/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Calculate grades with drop-lowest rules and weights | **instructure/canvas-lms** [`lib/grade_calculator.rb:863`](https://github.com/instructure/canvas-lms/blob/1c9f0bb8013ed69c4f2efe11fd483025469b7e6c/lib/grade_calculator.rb#L863) (upstream) | The only one read here that finds the best set to drop when assignments have different points. |
| Build a quiz engine that can regrade old attempts | **moodle/moodle** [`public/question/engine/questionattempt.php:1434`](https://github.com/moodle/moodle/blob/a8cfae9d7aa3eab9c4771e5f667eef0f60c92b2c/public/question/engine/questionattempt.php#L1434) (upstream) | Stores every step and replays it, so a corrected question can be applied to past attempts. |
| Lock lessons until conditions are met | **moodle/moodle** [`public/availability/classes/tree.php:245`](https://github.com/moodle/moodle/blob/a8cfae9d7aa3eab9c4771e5f667eef0f60c92b2c/public/availability/classes/tree.php#L245) (upstream) | Nested AND, OR and NOT rules that also explain what is missing and can filter a whole class. |
| Work out visibility in a course tree with shared content | **openedx/edx-platform** [`openedx/core/lib/graph_traversals.py:116`](https://github.com/openedx/openedx-platform/blob/1ab564dec51f5453f94b4f53e10c42a5be103e70/openedx/core/lib/graph_traversals.py#L116) (upstream) | Handles items with several parents, which simple tree code gets wrong. |
| Give each student their own due date in bulk | **instructure/canvas-lms** [`lib/submission_lifecycle_manager.rb:481`](https://github.com/instructure/canvas-lms/blob/1c9f0bb8013ed69c4f2efe11fd483025469b7e6c/lib/submission_lifecycle_manager.rb#L481) (upstream) | Writes only changed rows in batches and retries deadlocks. |
| Book one-to-one sessions with teachers | **frappe/lms** [`lms/lms/doctype/lms_certificate_request/lms_certificate_request.py:264`](https://github.com/frappe/lms/blob/54c52a4d7387faaf1fb6e233e9de2539fa3cfbe5/lms/lms/doctype/lms_certificate_request/lms_certificate_request.py#L264) (upstream) | Rechecks the slot under a lock, so two learners cannot take the same time. |
| Stop two customers booking the same slot | **frappe/lms** [`lms/lms/doctype/lms_certificate_request/lms_certificate_request.py:264`](https://github.com/frappe/lms/blob/54c52a4d7387faaf1fb6e233e9de2539fa3cfbe5/lms/lms/doctype/lms_certificate_request/lms_certificate_request.py#L264) (upstream) | Locks the evaluator and rechecks after inserting. Easy!Appointments has no such guard in the code read. |

## [Marketing Automation, Newsletters & Social Scheduling](./business-operations/marketing-and-social/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Publish scheduled posts without double posting | **gitroomhq/postiz-app** [`apps/orchestrator/src/workflows/post-workflows/post.workflow.v1.1.3.ts:121`](https://github.com/gitroomhq/postiz-app/blob/326cae9e8efc97794a8d75a42301b92425e0de50/apps/orchestrator/src/workflows/post-workflows/post.workflow.v1.1.3.ts#L121) (upstream) | It tells apart a publish that never started from one with an unknown result. Study it or run it as a service (AGPL). |
| Post to or read from X (Twitter) in TypeScript | **xdevplatform/twitter-api-typescript-sdk** [`src/request.ts:152`](./business-operations/marketing-and-social/vendored/twitter-api-typescript-sdk/src/request.ts#L152) | Small code you may copy: login, paging and streams. |
| Upload to YouTube, send Gmail or edit Sheets from Node | **googleapis/google-api-nodejs-client** [`samples/youtube/upload.js:29`](./business-operations/marketing-and-social/vendored/google-api-nodejs-client/samples/youtube/upload.js#L29) | Official client with a short example per API. |
| Manage Google Ads from code | **googleads/google-ads-python** [`examples/error_handling/handle_rate_exceeded_error.py:54`](./business-operations/marketing-and-social/vendored/google-ads-python/examples/error_handling/handle_rate_exceeded_error.py#L54) | Official client; shows which quota errors to retry and hides private data in logs. |
| Send newsletters and handle bounces | **Notifuse/notifuse** [`internal/domain/bounce_classification.go:99`](https://github.com/Notifuse/notifuse/blob/136d056b7d26221b7a58c4db6b422f6d8893871d/internal/domain/bounce_classification.go#L99) (upstream) | Sorts bounces from seven sources with one function and has a safe multi-worker queue. Run it as a service. |
| Run drip campaigns at each contact's local time | **mautic/mautic** [`app/bundles/CampaignBundle/Executioner/Scheduler/Mode/Interval.php:106`](https://github.com/mautic/mautic/blob/b2c72d0477aa8486931c786a0eca3ff04b2ecdbe/app/bundles/CampaignBundle/Executioner/Scheduler/Mode/Interval.php#L106) (upstream) | Covers timezone, hour window and weekdays per contact. |
| Call webhook URLs given by users | **postmill-ai/postmill-app** [`libraries/nestjs-libraries/src/dtos/webhooks/safe.fetch.ts:108`](https://github.com/postmill-ai/postmill-app/blob/00652c2b38404d7bbf201c2ac85c2fb65245335f/libraries/nestjs-libraries/src/dtos/webhooks/safe.fetch.ts#L108) (upstream) | Checks each redirect and connects only to the checked address. AGPL: rebuild the idea. |
| Find duplicate contacts | **civicrm/civicrm-core** [`CRM/Dedupe/FinderQueryOptimizer.php:618`](https://github.com/civicrm/civicrm-core/blob/364ef2fe0a69904f4f89a9f38ab1f0dafd3e1bd9/CRM/Dedupe/FinderQueryOptimizer.php#L618) (upstream) | Scores matches by weighted rules in SQL and stops early. |

## [PDF Generation, Invoices & E-Signature](./business-operations/pdf-and-esignature/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Fill a designed template (invoice, label, certificate) with data | **pdfme/pdfme** [`packages/generator/src/generate.ts:84`](./business-operations/pdf-and-esignature/examples/pdfme/packages/generator/src/generate.ts#L84) | Users can design the layout as JSON and growing tables move to new pages by themselves. |
| Draw a PDF from code in Node | **foliojs/pdfkit** [`lib/line_wrapper.js:21`](./business-operations/pdf-and-esignature/vendored/pdfkit/lib/line_wrapper.js#L21) | Streams output and handles line breaking, tables, embedded fonts and password protection. |
| Turn PDFs and Office files into clean text for AI search | **docling-project/docling** [`docling/document_converter.py:564`](./business-operations/pdf-and-esignature/vendored/docling/docling/document_converter.py#L564) | Reads layout and tables and gives one document format for many inputs. |
| Split extracted text into chunks for retrieval | **Unstructured-IO/unstructured** [`unstructured/chunking/title.py:183`](./business-operations/pdf-and-esignature/vendored/unstructured/unstructured/chunking/title.py#L183) | Starts chunks at headings, joins tiny sections and splits big tables on whole rows. |
| Detect what an uploaded file really is | **apache/tika** [`tika-core/src/main/java/org/apache/tika/mime/MimeTypes.java:65`](./business-operations/pdf-and-esignature/vendored/tika/tika-core/src/main/java/org/apache/tika/mime/MimeTypes.java#L65) | Looks at the bytes as well as the name, and has a guard against zip bombs. |
| Add document signing to a product | **documenso/documenso** [`packages/lib/jobs/definitions/internal/seal-document.handler.ts:285`](https://github.com/documenso/documenso/blob/1af80278910157ec04783552cfeafd2ce017fbad/packages/lib/jobs/definitions/internal/seal-document.handler.ts#L285) (upstream) | Of the signing apps read, it has the clearest seal step: certificate pages, signature and log saved together, plus timestamp and cloud key options. Run it as a service (AGPL). |
| Check if a signed PDF was changed or can be trusted | **LibrePDF/OpenPDF** [`openpdf-core/src/main/java/org/openpdf/text/pdf/PdfPKCS7.java:805`](https://github.com/LibrePDF/OpenPDF/blob/a059db3eb8079890194a2cde8c052e03160bf8f8/openpdf-core/src/main/java/org/openpdf/text/pdf/PdfPKCS7.java#L805) (upstream) | Checks both the signature and the certificate chain, and can be used as a library. |

## [Project & Agile Task Management](./business-operations/project-management/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Move dependent tasks when a date changes | **opf/openproject** [`app/services/work_packages/schedule_dependency.rb:59`](https://github.com/opf/openproject/blob/ba46bbfdb957c33b592a2d25c89e7f7069e0d058/app/services/work_packages/schedule_dependency.rb#L59) (upstream) | Works out the right order through predecessors, parents and children. |
| Send webhooks to customers | **makeplane/plane** [`apps/api/plane/bgtasks/webhook_task.py:255`](https://github.com/makeplane/plane/blob/6f1405541db8882ba343e8cf428ad1f56568735c/apps/api/plane/bgtasks/webhook_task.py#L255) (upstream) | Signing, target check, time limit, log and auto turn-off in one task. Add a retry for HTTP errors. |
| Offer saved filters with AND, OR and NOT | **makeplane/plane** [`apps/api/plane/utils/filters/filter_backend.py:20`](https://github.com/makeplane/plane/blob/6f1405541db8882ba343e8cf428ad1f56568735c/apps/api/plane/utils/filters/filter_backend.py#L20) (upstream) | Limits fields and depth before building the query. |

## [Customer Relationship Management (CRM)](./commerce/crm/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Let an AI agent read CRM data safely | **marmelab/atomic-crm** [`supabase/functions/mcp/validateSql.ts:148`](./commerce/crm/examples/atomic-crm/supabase/functions/mcp/validateSql.ts#L148) | The only one read that parses the SQL and also runs it under the user's row security. |
| Merge duplicate contacts | **marmelab/atomic-crm** [`supabase/functions/merge_contacts/index.ts:80`](./commerce/crm/examples/atomic-crm/supabase/functions/merge_contacts/index.ts#L80) | MIT, short, and runs in one transaction. |
| Send webhooks to addresses users type in | **krayin/laravel-crm** [`packages/Webkul/Automation/src/Services/WebhookService.php:180`](./commerce/crm/vendored/laravel-crm/packages/Webkul/Automation/src/Services/WebhookService.php#L180) | MIT and guards against internal addresses, redirects and DNS changes. |
| Import contacts or leads from a file | **krayin/laravel-crm** [`packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php:23`](./commerce/crm/vendored/laravel-crm/packages/Webkul/DataTransfer/src/Helpers/Importers/AbstractImporter.php#L23) | Validates first and runs in queued batches with errors per row. |
| Turn incoming email into tickets or notes | **freescout-help-desk/freescout** [`app/Console/Commands/FetchEmails.php:519`](https://github.com/freescout-help-desk/freescout/blob/30dddf7de90a037b56297c5190c243c8e58ef512/app/Console/Commands/FetchEmails.php#L519) (upstream) | Covers the most mail quirks of those read. Reference only. |
| Run multi-step automations | **erxes/erxes** [`apps/api/src/modules/automations/engine.ts:309`](https://github.com/erxes/erxes/blob/c1d29caeb0ad4bcb85089762d36ac96dcedb7716/apps/api/src/modules/automations/engine.ts#L309) (upstream) | Best crash and retry design of those read. Reference only. |

## [Headless Commerce & Storefronts](./commerce/ecommerce/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Split a discount or fee across order lines to the cent | **Sylius/Sylius** [`src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributor.php:20`](https://github.com/Sylius/Sylius/blob/f7e0884f1bb149ea4e3a84097ec377acbb4bad22/src/Sylius/Component/Core/Distributor/ProportionalIntegerDistributor.php#L20) (upstream) | Small, integer-only, permissive licence, and the parts always add up. |
| Hold stock during checkout without overselling | **saleor/saleor** [`saleor/warehouse/reservations.py:91`](./saas-and-billing/saas/vendored/saleor/saleor/warehouse/reservations.py#L91) | Permissive licence, expiring holds, ordered row locks and several warehouses. |
| Turn a Stripe payment into exactly one order | **bagisto/bagisto** [`packages/Webkul/Stripe/src/Http/Controllers/StripeController.php:179`](./saas-and-billing/saas/vendored/bagisto/packages/Webkul/Stripe/src/Http/Controllers/StripeController.php#L179) | Handles the redirect and webhook race, the amount check and early refunds in one file. |
| Deliver outgoing webhooks reliably | **shopware/shopware** [`src/Core/Framework/Webhook/Outbox/StreamLockService.php:40`](./commerce/ecommerce/vendored/shopware/src/Core/Framework/Webhook/Outbox/StreamLockService.php#L40) | Durable MySQL outbox with leases, fair order and recovery from dead workers. |
| Track authorised, charged and refunded amounts | **saleor/saleor** [`saleor/payment/transaction_item_calculations.py:352`](./saas-and-billing/saas/vendored/saleor/saleor/payment/transaction_item_calculations.py#L352) | Rebuilds every total from provider events, so late or failed events are accounted for. |
| Generate sequential order or invoice numbers | **shopware/shopware** [`src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/IncrementSqlStorage.php:30`](./commerce/ecommerce/vendored/shopware/src/Core/System/NumberRange/ValueGenerator/Pattern/IncrementStorage/IncrementSqlStorage.php#L30) | One atomic upsert, so no duplicates under load; gaps are possible. |
| Compute booking marketplace fees and cancellation refunds | **Cocolabs-SAS/cocorico** [`src/Cocorico/CoreBundle/Model/Manager/BookingManager.php:814`](./commerce/ecommerce/vendored/cocorico/src/Cocorico/CoreBundle/Model/Manager/BookingManager.php#L814) | The only one of these projects read with fees for both sides and cancellation policies. |
| Import and validate a large product CSV | **bagisto/bagisto** [`packages/Webkul/DataTransfer/src/Helpers/Importers/Concerns/ValidatesInChunks.php:67`](./saas-and-billing/saas/vendored/bagisto/packages/Webkul/DataTransfer/src/Helpers/Importers/Concerns/ValidatesInChunks.php#L67) | Resumable chunks, parallel jobs and duplicate checks across chunks. |
| Split an order into shipments across stock locations | **solidusio/solidus** [`core/app/models/spree/stock/simple_coordinator.rb:22`](./commerce/ecommerce/vendored/solidus/core/app/models/spree/stock/simple_coordinator.rb#L22) | Every step can be replaced and it reports exactly what is short. |
| Combine promotions and discounts | **solidusio/solidus** [`promotions/app/models/solidus_promotions/order_adjuster/discount_order.rb:5`](./commerce/ecommerce/vendored/solidus/promotions/app/models/solidus_promotions/order_adjuster/discount_order.rb#L5) | Lanes make clear which discounts stack and which compete. |
| Validate EU and UK VAT numbers | **yolk/valvat** [`lib/valvat/lookup/vies.rb:11`](./commerce/ecommerce/vendored/valvat/lib/valvat/lookup/vies.rb#L11) | Complete in the local copy, with syntax, checksum and official lookups. |
| Instant cart updates in a React storefront | **vercel/commerce** [`components/cart/cart-context.tsx:207`](./commerce/ecommerce/examples/nextjs-commerce/components/cart/cart-context.tsx#L207) | Small, complete locally and uses React's own useOptimistic. |
| Re-rank search or category results from shopper clicks | **metarank/metarank** [`src/main/scala/ai/metarank/flow/TrainBuffer.scala:151`](./commerce/ecommerce/vendored/metarank/src/main/scala/ai/metarank/flow/TrainBuffer.scala#L151) | The only project here that builds leak-free training data and trains a ranking model. |
| Shopify customer login and edge caching | **Shopify/hydrogen** [`packages/hydrogen/src/customer-account/session.ts:477`](./commerce/ecommerce/vendored/hydrogen/packages/hydrogen/src/customer-account/session.ts#L477) | Covers the login edge cases that a quick OAuth flow misses. |

## [Enterprise Resource Planning (ERP) & Accounting Engines](./commerce/erp/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Post journal entries safely | **aureuserp/aureuserp** [`plugins/webkul/accounts/src/Services/JournalPoster.php:35`](./commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/JournalPoster.php#L35) | MIT, repeat-safe and checks balance. |
| Match payments to invoices | **aureuserp/aureuserp** [`plugins/webkul/accounts/src/Services/Reconciler.php:18`](./commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/Reconciler.php#L18) | The only permissive one read with partial and multi-currency matching. |
| Handle exact money in several currencies | **ledger/ledger** [`src/amount.cc:127`](./saas-and-billing/ledgers-and-accounting/vendored/ledger-ledger/src/amount.cc#L127) | BSD licence and exact fractions, not floats. |
| Value stock with FIFO | **ledgersmb/LedgerSMB** [`sql/modules/COGS.sql:144`](https://github.com/ledgersmb/LedgerSMB/blob/0dddea077bcf922e32e845400953b6391e0b26ae/sql/modules/COGS.sql#L144) (upstream) | Short and explains back orders and returns. Reference only. |

## [HRMS & India Payroll (PF, ESI, TDS, Leave)](./commerce/hr-and-payroll/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Run Indian payroll deductions | **devag7/jantahr** [`packages/backend/src/modules/payroll/engine/statutory.ts:48`](https://github.com/devag7/jantahr/blob/f4127c173a4b95bc03bca114a61f38b937adce65/packages/backend/src/modules/payroll/engine/statutory.ts#L48) (upstream) | Small, separate functions with dated rules. Reference only. |
| Spread income tax over the year | **frappe/hrms** [`hrms/payroll/doctype/salary_slip/salary_slip.py:2057`](https://github.com/frappe/hrms/blob/454b953616d6a5e15693e1d3acc3dad192999eae/hrms/payroll/doctype/salary_slip/salary_slip.py#L2057) (upstream) | Handles past tax, bonuses and unpaid days. Reference only. |
| Let admins change tax rules | **horilla-opensource/horilla** [`payroll/methods/tax_calc.py:45`](https://github.com/horilla/horilla-hr/blob/6f5811b7f0395f6279b8156e0d365b73b09711b9/payroll/methods/tax_calc.py#L45) (upstream) | Slabs, rebate and cess are data, and preview uses the same function. Reference only. |

## [Inventory Control & Warehouse Management (WMS)](./commerce/inventory-and-wms/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Change and split stock safely | **inventree/InvenTree** [`src/backend/InvenTree/stock/models.py:3012`](./commerce/inventory-and-wms/vendored/InvenTree/src/backend/InvenTree/stock/models.py#L3012) | MIT, with row locks and a history entry for each change. |
| Hold stock during checkout | **Inventoros/Inventoros** [`app/Domains/Stock/Services/StockReservationService.php:46`](https://github.com/Inventoros/Inventoros/blob/9559ed25874e8bdece55f6ac4abc99a913318c66/app/Domains/Stock/Services/StockReservationService.php#L46) (upstream) | Has expiry, repeat-safe holds and a fixed lock order. Reference only. |
| Suggest where to pick an order | **fjykTec/ModernWMS** [`backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs:573`](./commerce/inventory-and-wms/vendored/ModernWMS/backend/ModernWMS.WMS/Services/Dispatchlist/DispatchlistService.cs#L573) | Apache-2.0 and subtracts every kind of committed stock. |
| Plan production and supply | **frePPLe/frepple** [`src/solver/solverdemand.cpp:15`](./commerce/inventory-and-wms/vendored/frepple/src/solver/solverdemand.cpp#L15) | MIT and a real solver with limits and rollback. |
| Score product data completeness | **akeneo/pim-community-dev** [`src/Akeneo/Pim/Enrichment/Component/Product/Completeness/Model/CompletenessProductMask.php:42`](https://github.com/akeneo/pim-community-dev/blob/755f959efaf4844cf00c4b22b68b32e9f3238a61/src/Akeneo/Pim/Enrichment/Component/Product/Completeness/Model/CompletenessProductMask.php#L42) (upstream) | Simple idea that handles channels and languages. Reference only. |

## [Payment Gateways & Webhook Verification](./commerce/payment-gateways/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Verify Stripe webhooks | **stripe/stripe-python** [`stripe/_webhook.py:122`](./data-and-backend/integrations/vendored/stripe-python/stripe/_webhook.py#L122) | The real verifier: secret rotation, age limit, constant-time comparison and a clear reason on failure. The sample servers only call it. |
| Verify Razorpay webhooks and checkout callbacks | **razorpay/razorpay-node** [`lib/utils/razorpay-utils.js:71`](./commerce/payment-gateways/vendored/razorpay-node/lib/utils/razorpay-utils.js#L71) | Handles order, subscription and payment-link signatures plus webhooks in one dependency-free file, and refuses empty secrets. |
| Process payment events once and in a safe order | **velixio/paymux** [`internal/core/state/state.go:101`](./commerce/payment-gateways/vendored/paymux/internal/core/state/state.go#L101) | The only project here with real payment state logic: late success, duplicates, mismatched amounts and success after cancel. Pair it with internal/inbound/inbound.go. |
| Take a one-time card payment on a hosted page | **stripe-samples/checkout-one-time-payments** [`server/node/server.js:100`](./commerce/payment-gateways/examples/stripe-samples/checkout-one-time-payments/server/node/server.js#L100) | Smallest full flow, in eight server stacks, with raw-body capture done right. |
| Embed a payment form in a React or Next.js page | **stripe-samples/accept-a-payment** [`payment-element/server/nextjs/components/CheckoutForm.tsx:10`](./commerce/payment-gateways/examples/stripe-samples/accept-a-payment/payment-element/server/nextjs/components/CheckoutForm.tsx#L10) | Ready component with loading and error states around Stripe's Payment Element. |
| Sell subscriptions with plan changes in your own UI | **stripe-samples/subscription-use-cases** [`fixed-price-subscriptions/server/nextjs/app/api/create-subscription/route.ts:5`](./commerce/payment-gateways/examples/stripe-samples/subscription-use-cases/fixed-price-subscriptions/server/nextjs/app/api/create-subscription/route.ts#L5) | Covers create, preview, change and cancel with current API fields, and also has metered billing. |
| Support several payment gateways behind one API | **velixio/paymux** [`pkg/connector/httpclient.go:72`](./commerce/payment-gateways/vendored/paymux/pkg/connector/httpclient.go#L72) | Has a common connector interface, a safe provider HTTP client and rule-based routing (internal/routing, upstream) already separated from the engine. |
| Issue cards and show their details safely | **stripe-samples/issuing** [`issuing-elements/client/html/index.js:19`](./commerce/payment-gateways/vendored/issuing/issuing-elements/client/html/index.js#L19) | Shows the nonce and ephemeral-key exchange needed to display a card number without handling it. |
| Receive and verify Stripe webhooks in Next.js | **stripe/stripe-node** [`examples/webhook-signing/nextjs/app/api/webhooks/route.ts:7`](./commerce/payment-gateways/examples/stripe-node-samples/examples/webhook-signing/nextjs/app/api/webhooks/route.ts#L7) | Always verifies the raw body and fails if the secret is not set. The Next.js webhooks in stripe-samples/link and stripe-samples/identity accept unsigned events. |
| Verify an HMAC-signed payment webhook outside Stripe | **Adyen/adyen-node-api-library** [`src/utils/hmacValidator.ts:26`](./commerce/payment-gateways/vendored/adyen-node-api-library/src/utils/hmacValidator.ts#L26) | Constant-time comparison and strict key checks; Square's helper compares with ===. |
| Retry payment API calls without charging twice | **stripe/stripe-node** [`src/RequestSender.ts:63`](./commerce/payment-gateways/vendored/stripe-node/src/RequestSender.ts#L63) | Covers connection errors as well as server errors and adds idempotency keys to v1 POSTs. |
| Fail over to another processor after a decline | **juspay/hyperswitch** [`crates/router/src/core/payments/retry.rs:44`](./commerce/payment-gateways/vendored/hyperswitch/crates/router/src/core/payments/retry.rs#L44) | The only project here that decides per decline reason whether another processor is worth trying. |
| Build a card payment form in React | **stripe/react-stripe-js** [`src/components/Elements.tsx:77`](./commerce/payment-gateways/vendored/react-stripe-js/src/components/Elements.tsx#L77) | Maintained package that handles StrictMode, server rendering and cleanup. |
| Load a payment provider's script in the browser | **paypal/paypal-js** [`packages/paypal-js/src/v6/load-script-with-retry.ts:103`](./commerce/payment-gateways/vendored/paypal-js/packages/paypal-js/src/v6/load-script-with-retry.ts#L103) | Has delayed retries, a timeout and recovery of slow scripts, which the Stripe loader lacks. |
| Let an AI agent pay bills without paying twice | **stripe-samples/agents** [`invoice-payer/src/agent.ts:19`](./commerce/payment-gateways/examples/stripe-samples/agents/invoice-payer/src/agent.ts#L19) | Saves its state before acting and sends failures to a person instead of retrying. |

## [Point of Sale (POS) & India GST Billing](./commerce/pos-and-billing/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Record a payment without charging twice | **posnic/pos** [`api/src/services/invoice-sync.js:275`](https://github.com/Posnic/POS/blob/021afdf0c4d66a3a4486c071b87c4360d6b57486/api/src/services/invoice-sync.js#L275) (upstream) | Request ids and resume after a crash. Reference only. |
| Handle returns and store credit | **CRIZA-LABS/crizavoise** [`lib/database/return_service.dart:22`](https://github.com/CRIZA-LABS/crizavoise/blob/ac388830d125ea19069288b096a796a5386fc2f4/lib/database/return_service.dart#L22) (upstream) | Covers all three settlement choices with clear limits. Reference only. |
| Show invoice paid and overdue status | **CRIZA-LABS/crizavoise** [`lib/domain/invoice_calculator.dart:3`](https://github.com/CRIZA-LABS/crizavoise/blob/ac388830d125ea19069288b096a796a5386fc2f4/lib/domain/invoice_calculator.dart#L3) (upstream) | Tiny functions without database code. Reference only. |

## [REST & GraphQL API Design](./data-and-backend/apis/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Rate limit an API across several servers | **apache/apisix** [`apisix/plugins/limit-count/sliding-window/store/redis.lua:98`](./data-and-backend/apis/vendored/apisix/apisix/plugins/limit-count/sliding-window/store/redis.lua#L98) | Checks and increments in one Redis script, so parallel requests cannot all slip through, and works on Redis Cluster. |
| Issue and rotate OAuth2 tokens in Go | **ory/hydra** [`fosite/handler/oauth2/flow_refresh.go:21`](./data-and-backend/apis/vendored/hydra/fosite/handler/oauth2/flow_refresh.go#L21) | Rotates refresh tokens in one transaction and revokes the whole family when an old one is reused. |
| Put a login in front of an internal app | **oauth2-proxy/oauth2-proxy** [`oauthproxy.go:900`](./data-and-backend/apis/vendored/oauth2-proxy/oauthproxy.go#L900) | Complete code flow with PKCE, state and nonce checks, safe redirects and stored sessions. |
| Deliver database changes to webhooks with retries | **hasura/graphql-engine** [`server/src-lib/Hasura/Backends/Postgres/DDL/EventTrigger.hs:92`](https://github.com/hasura/graphql-engine/blob/15af404206c3243d4cd88feec1783775ed8425e5/server/src-lib/Hasura/Backends/Postgres/DDL/EventTrigger.hs#L92) (upstream) | One SQL statement claims a batch across servers and recovers work left by a crashed one. |
| Secure and cache a Node GraphQL server | **apollographql/apollo-server** [`packages/server/src/preventCsrf.ts:46`](./data-and-backend/apis/vendored/apollo-server/packages/server/src/preventCsrf.ts#L46) | CSRF gate is on the request path before execution, and the response cache separates private from public data. |
| Serve GraphQL subscriptions over WebSocket in Go | **99designs/gqlgen** [`graphql/handler/transport/websocket.go:111`](./data-and-backend/apis/vendored/gqlgen/graphql/handler/transport/websocket.go#L111) | Handles both subscription protocols, timeouts, pings and panics in one file. |
| Generate TypeScript types from GraphQL queries | **dotansimha/graphql-code-generator** [`packages/graphql-codegen-core/src/codegen.ts:32`](./data-and-backend/apis/vendored/graphql-code-generator/packages/graphql-codegen-core/src/codegen.ts#L32) | Validated plugin pipeline, with exact result types from the visitor package. |
| Generate API clients from an OpenAPI file | **OpenAPITools/openapi-generator** [`modules/openapi-generator/src/main/java/org/openapitools/codegen/OpenAPINormalizer.java:49`](https://github.com/OpenAPITools/openapi-generator/blob/bd6ab8a7ef229d4f08a193738ce0496e04bc40f7/modules/openapi-generator/src/main/java/org/openapitools/codegen/OpenAPINormalizer.java#L49) (upstream) | Repairs awkward specs before generation. Run the CLI rather than copying classes. |

## [Architecture Patterns](./data-and-backend/architecture-patterns/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Start a multi-tenant SaaS with teams and single sign-on | **boxyhq/saas-starter-kit** [`lib/nextAuth.ts:261`](./data-and-backend/architecture-patterns/vendored/saas-starter-kit/lib/nextAuth.ts#L261) | The only one here that already has teams, invites, roles, SAML, SCIM and Stripe together. |
| Start a .NET API with clean layers | **ardalis/CleanArchitecture** [`src/Clean.Architecture.Web/Extensions/ResultExtensions.cs:10`](./data-and-backend/architecture-patterns/vendored/ardalis-CleanArchitecture/src/Clean.Architecture.Web/Extensions/ResultExtensions.cs#L10) | Small, typed results become proper HTTP answers, and tests run on a real database container. |
| Publish events reliably with an outbox | **kgrzybek/modular-monolith-with-ddd** [`src/BuildingBlocks/Infrastructure/DomainEventsDispatching/DomainEventsDispatcher.cs:12`](./data-and-backend/architecture-patterns/vendored/modular-monolith-with-ddd/src/BuildingBlocks/Infrastructure/DomainEventsDispatching/DomainEventsDispatcher.cs#L12) | Writes events in the same save as the data, inside your own app. |
| Run long jobs that survive crashes | **temporalio/temporal** [`service/history/queues/executable.go:278`](./data-and-backend/architecture-patterns/vendored/temporal/service/history/queues/executable.go#L278) | A full durable workflow server with retries and a dead letter queue. Run it, do not copy it. |
| Add timeouts, retries and circuit breakers in Go | **dapr/dapr** [`pkg/resiliency/policy.go:199`](./data-and-backend/architecture-patterns/vendored/dapr/pkg/resiliency/policy.go#L199) | One runner combines all three around any function. |
| Structure a NestJS service with domain-driven design | **Sairyss/domain-driven-hexagon** [`src/libs/ddd/aggregate-root.base.ts:7`](./data-and-backend/architecture-patterns/vendored/domain-driven-hexagon/src/libs/ddd/aggregate-root.base.ts#L7) | Compact base classes for aggregates, repositories and request transactions. |
| Model business rules that are easy to test | **ddd-by-examples/library** [`src/main/java/io/pillopl/library/lending/patron/model/PlacingOnHoldPolicy.java:13`](./data-and-backend/architecture-patterns/vendored/library/src/main/java/io/pillopl/library/lending/patron/model/PlacingOnHoldPolicy.java#L13) | Each rule is a small pure function that returns allowed or a reason. |

## [REST & Web Backend Frameworks](./data-and-backend/backend/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Build a typed JSON API in Python | **fastapi/fastapi** [`fastapi/dependencies/utils.py:742`](./data-and-backend/backend/vendored/fastapi/fastapi/dependencies/utils.py#L742) | Validation, docs and dependency handling come from type hints. |
| Build a full web app with login, admin and database in Python | **django/django** [`django/contrib/auth/hashers.py:39`](./data-and-backend/backend/vendored/django/django/contrib/auth/hashers.py#L39) | Accounts, migrations, admin and CSRF protection are built in. |
| Build a JSON API in Node | **fastify/fastify** [`lib/plugin-override.js:28`](./data-and-backend/backend/vendored/fastify/lib/plugin-override.js#L28) | Schema validation, body limits and isolated plugins are part of the core. |
| Run an API on edge or serverless hosts | **honojs/hono** [`src/utils/jwt/jwt.ts:216`](./data-and-backend/backend/vendored/hono/src/utils/jwt/jwt.ts#L216) | Uses only web standards, so the same code runs on Workers, Deno, Bun and Node. |
| Make POST requests safe to retry | **gofiber/fiber** [`middleware/idempotency/idempotency.go:169`](./data-and-backend/backend/vendored/fiber/middleware/idempotency/idempotency.go#L169) | Handles locking, replay and key reuse with a different body, with many tests to learn from. |
| Stream live updates to a browser | **nestjs/nest** [`packages/core/router/sse-stream.ts:106`](./data-and-backend/backend/vendored/nest/packages/core/router/sse-stream.ts#L106) | Handles headers, proxies, HTTP/2 and slow clients in one class. |
| Page through a large table in an API | **encode/django-rest-framework** [`rest_framework/pagination.py:518`](./data-and-backend/backend/vendored/django-rest-framework/rest_framework/pagination.py#L518) | Cursor paging that copes with equal values and both directions. |
| Build a Java backend | **spring-projects/spring-boot** [`core/spring-boot/src/main/java/org/springframework/boot/context/properties/bind/Binder.java:291`](./data-and-backend/backend/vendored/spring-boot/core/spring-boot/src/main/java/org/springframework/boot/context/properties/bind/Binder.java#L291) | Typed config, embedded server and clear startup errors with little setup. |

## [Data Pipelines & ETL](./data-and-backend/data-pipelines/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Load nested JSON from an API into SQL tables | **dlt-hub/dlt** [`dlt/common/normalizers/json/relational.py:59`](./data-and-backend/data-pipelines/vendored/dlt/dlt/common/normalizers/json/relational.py#L59) | Splits nested lists into linked child tables with stable row ids, and has pagination, incremental cursors and merge SQL in the same package. |
| Keep history of changing rows (SCD type 2) | **dbt-labs/dbt** [`crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/helpers.sql:50`](https://github.com/dbt-labs/dbt/blob/296d1136b9b1232dc5ba5db851103dc2433e5b74/crates/dbt-loader/src/dbt_macro_assets/dbt-adapters/macros/materializations/snapshots/helpers.sql#L50) (upstream) | Null-safe change checks and a choice of what to do with deleted rows, in SQL you can read. |
| Write a multi-server task scheduler on SQL | **apache/airflow** [`airflow-core/src/airflow/jobs/scheduler_job_runner.py:1477`](./data-and-backend/data-pipelines/vendored/airflow/airflow-core/src/airflow/jobs/scheduler_job_runner.py#L1477) | Row locks, state re-check and starvation handling for priorities and limits. |
| Limit concurrency across workers with a database | **PrefectHQ/prefect** [`src/prefect/server/models/concurrency_limits_v2.py:254`](./data-and-backend/data-pipelines/vendored/prefect/src/prefect/server/models/concurrency_limits_v2.py#L254) | Takes slots with one conditional UPDATE and supports decay for rate limits. |
| Track which daily or hourly partitions are done | **dagster-io/dagster** [`python_modules/dagster/dagster/_core/definitions/partitions/subset/time_window.py:74`](./data-and-backend/data-pipelines/vendored/dagster/python_modules/dagster/dagster/_core/definitions/partitions/subset/time_window.py#L74) | Stores merged time ranges and supports union, intersection and difference. |
| Detect odd values in pipeline metrics | **bruin-data/bruin** [`pkg/anomaly/detector.go:291`](./data-and-backend/data-pipelines/vendored/bruin/pkg/anomaly/detector.go#L291) | Twelve or so methods behind one function, each scoring a point only from earlier points. |
| Persist fast-changing state so it survives a crash | **apache/nifi** [`nifi-commons/nifi-write-ahead-log/src/main/java/org/apache/nifi/wali/SequentialAccessWriteAheadLog.java:66`](./data-and-backend/data-pipelines/vendored/nifi/nifi-commons/nifi-write-ahead-log/src/main/java/org/apache/nifi/wali/SequentialAccessWriteAheadLog.java#L66) | Append-only journal plus snapshots, with whole-transaction recovery. |

## [Databases, ORMs & Backend-as-a-Service](./data-and-backend/databases/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Run schema migrations from a Go service | **golang-migrate/migrate** [`migrate.go:723`](./data-and-backend/databases/vendored/migrate/migrate.go#L723) | Marks a failed version so it is not skipped, and its database drivers lock so two instances do not migrate together. |
| Let users filter, sort and page a list safely | **pocketbase/pocketbase** [`tools/search/filter.go:51`](./data-and-backend/databases/vendored/pocketbase/tools/search/filter.go#L51) | Turns a filter string into bound parameters and allowed fields only. |
| Get typed code from SQL queries | **sqlc-dev/sqlc** [`internal/compiler/output_columns.go:55`](./data-and-backend/databases/vendored/sqlc/internal/compiler/output_columns.go#L55) | Checks queries against the schema at build time and works out result types. |
| Handle more Postgres clients than connections | **pgbouncer/pgbouncer** [`src/objects.c:1213`](./data-and-backend/databases/vendored/pgbouncer/src/objects.c#L1213) | Shares few server connections among many clients and returns only clean ones to the pool. |
| Back up a database with point-in-time restore | **pgbackrest/pgbackrest** [`src/db/db.c:536`](./data-and-backend/databases/vendored/pgbackrest/src/db/db.c#L536) | Checks timeline, standby position and log archiving before it trusts a Postgres backup. |
| Copy or sync a SQLite file that is in use | **sqlite/sqlite** [`tool/sqlite3_rsync.c:2819`](./data-and-backend/databases/vendored/sqlite/tool/sqlite3_rsync.c#L2819) | Sends only changed pages and applies them in one transaction. |
| Send database changes to other services | **debezium/debezium** [`debezium-connect-plugins/src/main/java/io/debezium/transforms/outbox/EventRouterDelegate.java:96`](./data-and-backend/databases/vendored/debezium/debezium-connect-plugins/src/main/java/io/debezium/transforms/outbox/EventRouterDelegate.java#L96) | Publishes events written in the same transaction as the data, so neither is lost alone. |
| Cache data in memory | **valkey-io/valkey** [`src/evict.c:115`](./data-and-backend/databases/vendored/valkey/src/evict.c#L115) | BSD-licensed server with expiry and eviction built in. |
| Run database migrations from a TypeScript app with several instances | **kysely-org/kysely** [`src/migration/migrator.ts:65`](./data-and-backend/databases/vendored/kysely/src/migration/migrator.ts#L65) | Takes a database lock and refuses missing or out-of-order migrations. The Drizzle and TypeORM migrators read here take no lock. |
| Compare two schemas and order the changes | **prisma/prisma** [`packages/1-framework/1-core/framework-components/src/control/schema-diff.ts:168`](./data-and-backend/databases/vendored/prisma/packages/1-framework/1-core/framework-components/src/control/schema-diff.ts#L168) | Works on any tree of nodes and pairs with a separate dependency sort, so it can be used without the ORM. |
| Build SQL strings safely in TypeScript | **drizzle-team/drizzle-orm** [`drizzle-orm/src/sql/sql.ts:139`](./data-and-backend/databases/vendored/drizzle-orm/drizzle-orm/src/sql/sql.ts#L139) | Values become numbered parameters, even through nested fragments, instead of being quoted into the text. |
| Keep Postgres available when the primary fails | **patroni/patroni** [`patroni/ha.py:1530`](./data-and-backend/databases/vendored/patroni/patroni/ha.py#L1530) | The only project in this group that handles leader election and failover for ordinary Postgres. |
| Add a tenant or soft-delete filter to every query | **sqlalchemy/sqlalchemy** [`examples/extending_query/filter_public.py:32`](./data-and-backend/databases/vendored/sqlalchemy/examples/extending_query/filter_public.py#L32) | A short example that applies the filter in one place, including joins. It covers ORM selects only, not raw SQL or Core statements. |
| Let an AI agent query Postgres | **pgadmin-org/pgadmin4** [`web/pgadmin/llm/tools/database.py:224`](./data-and-backend/databases/vendored/pgadmin4/web/pgadmin/llm/tools/database.py#L224) | Runs the model's SQL in a read-only transaction as a prepared statement, so the server rejects a smuggled second statement, then rolls back. Add your own statement timeout. |
| Self-host a full backend with auth, storage and functions | **supabase/supabase** [`docker/volumes/functions/main/index.ts:305`](./data-and-backend/databases/configs/supabase-docker/docker/volumes/functions/main/index.ts#L305) | The complete Docker setup is in the local copy, with set-up and update scripts, on plain Postgres. |
| Keep a browser client signed in and connected | **firebase/firebase-js-sdk** [`packages/firestore/src/remote/backoff.ts:21`](./data-and-backend/databases/vendored/firebase-js-sdk/packages/firestore/src/remote/backoff.ts#L21) | Small, separate classes for reconnect backoff, token refresh and storage choice. |

## [API Specifications & Developer Documentation](./data-and-backend/documentation/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Show API docs from an OpenAPI file | **swagger-api/swagger-ui** [`src/core/system.js:33`](./data-and-backend/apis/vendored/swagger-ui/src/core/system.js#L33) | Widely understood layout, many login flows, and a plugin system for replacing any part. |
| Start a docs site from Markdown | **squidfunk/mkdocs-material** [`material/plugins/privacy/plugin.py:71`](./data-and-backend/documentation/vendored/mkdocs-material/material/plugins/privacy/plugin.py#L71) | Ready theme with search and navigation on top of MkDocs, and it can host outside fonts and scripts itself. |
| Add search to a docs site without a search server | **docsifyjs/docsify** [`src/plugins/search/search.js:235`](./data-and-backend/documentation/vendored/docsify/src/plugins/search/search.js#L235) | Readable browser code that indexes by heading and scores titles above body text. |
| Show source links in AI answers | **onyx-dot-app/onyx** [`backend/onyx/chat/citation_processor.py:187`](./data-and-backend/documentation/vendored/onyx/backend/onyx/chat/citation_processor.py#L187) | Works while the answer is still streaming and drops source numbers that do not exist. |
| Split documents and rank results for RAG | **arc53/DocsGPT** [`docsgpt/parser/chunking_strategies.py:184`](./data-and-backend/documentation/vendored/DocsGPT/docsgpt/parser/chunking_strategies.py#L184) | Keeps chunks under the token limit even after joining, and has rank fusion in the same project. |
| Fetch a URL that a user typed in | **arc53/DocsGPT** [`docsgpt/security/safe_url.py:700`](./data-and-backend/documentation/vendored/DocsGPT/docsgpt/security/safe_url.py#L700) | Checks every resolved address and connects to that same address, so a DNS change cannot get around it. |
| Record architecture decisions | **adr/madr** [`template/adr-template.md`](./data-and-backend/documentation/vendored/madr/template/adr-template.md) | Templates may be copied freely and cover options, reasons and how to confirm the decision. |
| Filter pages by inherited permissions | **BookStackApp/BookStack** [`app/Permissions/PermissionApplicator.php:97`](./data-and-backend/documentation/vendored/BookStack/app/Permissions/PermissionApplicator.php#L97) | Applies the check inside the SQL query, so lists, counts and search agree. |
| Release many packages from one repo | **changesets/changesets** [`packages/assemble-release-plan/src/index.ts:123`](./data-and-backend/documentation/vendored/changesets/packages/assemble-release-plan/src/index.ts#L123) | Its solver handles dependents, fixed groups and prereleases, and people choose the bump in a small file. |
| Docs navigation from files | **fuma-nama/fumadocs** [`packages/core/src/source/page-tree/builder.ts:89`](./data-and-backend/documentation/vendored/fumadocs/packages/core/src/source/page-tree/builder.ts#L89) | It is separate from any page design and stops a page appearing twice. |
| Bundle and lint OpenAPI files | **Redocly/redocly-cli** [`packages/core/src/bundle/bundle-visitor.ts:142`](./data-and-backend/documentation/vendored/redocly-cli/packages/core/src/bundle/bundle-visitor.ts#L142) | Handles name clashes, circular references and discriminators, on the same walker its lint rules use. |
| Markdown editor | **Milkdown/milkdown** [`packages/transformer/src/source/preserve.ts:82`](./data-and-backend/documentation/vendored/milkdown/packages/transformer/src/source/preserve.ts#L82) | Keeps untouched text as the author wrote it and has streaming and live editing plugins. |
| Check broken links and anchors | **facebook/docusaurus** [`packages/docusaurus/src/server/brokenLinks.ts:70`](./data-and-backend/documentation/vendored/facebook-docusaurus/packages/docusaurus/src/server/brokenLinks.ts#L70) | The only one read that checks both pages and #anchors and groups links repeated by the layout. |
| Last updated dates from git | **withastro/starlight** [`packages/starlight/src/utils/git.ts:58`](./data-and-backend/documentation/vendored/starlight/packages/starlight/src/utils/git.ts#L58) | One git call covers every page. |

## [SaaS Integrations & Connectors](./data-and-backend/integrations/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Fetch a user-supplied URL safely | **ComposioHQ/composio** [`ts/packages/core/src/utils/ssrfGuard.node.ts:360`](./data-and-backend/integrations/vendored/composio/ts/packages/core/src/utils/ssrfGuard.node.ts#L360) | Widest address checks of those read, and it pins the checked IP and re-checks redirects. MIT licence. |
| Verify incoming webhooks | **slackapi/python-slack-sdk** [`slack_sdk/signature/__init__.py:20`](./data-and-backend/integrations/vendored/python-slack-sdk/slack_sdk/signature/__init__.py#L20) | Small, strict and with a time window; easy to adapt to other HMAC senders in Python. |
| Keep OAuth tokens fresh | **slackapi/python-slack-sdk** [`slack_sdk/oauth/token_rotation/rotator.py:9`](./data-and-backend/integrations/vendored/python-slack-sdk/slack_sdk/oauth/token_rotation/rotator.py#L9) | Clear refresh-before-expiry code that may be reused; add a lock when several workers run. |
| Upload large files to cloud storage | **aws/aws-sdk-js-v3** [`lib/lib-storage/src/Upload.ts:46`](./data-and-backend/integrations/vendored/aws-sdk-js-v3/lib/lib-storage/src/Upload.ts#L46) | Parallel parts, clean-up after failure and a part count check. |
| Retry HTTP calls in Python | **goshippo/shippo-python-sdk** [`src/shippo/utils/retries.py:293`](./data-and-backend/integrations/vendored/shippo-python-sdk/src/shippo/utils/retries.py#L293) | One self-contained file that reads seconds, dates and milliseconds and has an overall time limit. |
| Add OAuth to an MCP server | **ArcadeAI/arcade-mcp** [`libs/arcade-mcp-server/arcade_mcp_server/resource_server/validators/jwks.py:59`](./data-and-backend/integrations/vendored/arcade-mcp/libs/arcade-mcp-server/arcade_mcp_server/resource_server/validators/jwks.py#L59) | Strict token checks plus middleware that sends the correct challenge headers. |
| Install a Shopify app with OAuth | **Shopify/shopify-api-js** [`packages/shopify-api/lib/auth/oauth/oauth.ts:128`](./data-and-backend/integrations/vendored/shopify-api-js/packages/shopify-api/lib/auth/oauth/oauth.ts#L128) | Covers signed state, HMAC, bots and shop host checks together. |
| Combine exchange rates from several sources | **lineofflight/frankfurter** [`lib/consensus.rb:5`](./data-and-backend/integrations/vendored/frankfurter/lib/consensus.rb#L5) | The only project here that removes bad quotes before blending and handles stale days. |

## [Realtime & Platform Infrastructure](./data-and-backend/realtime-and-platform/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Run background jobs in Node.js | **taskforcesh/bullmq** [`src/commands/moveToFinished-14.lua:64`](./data-and-backend/realtime-and-platform/vendored/bullmq/src/commands/moveToFinished-14.lua#L64) | State changes are atomic, workers hold renewable locks and stalled jobs are recovered. |
| Add rate limits | **supabase/realtime** [`lib/realtime/token_bucket.ex:72`](./data-and-backend/realtime-and-platform/vendored/realtime/lib/realtime/token_bucket.ex#L72) | Small token bucket with no dependencies that is easy to port. It counts on one server only. |
| Send live updates and check who may listen | **supabase/realtime** [`lib/realtime/tenants/authorization.ex:80`](./data-and-backend/realtime-and-platform/vendored/realtime/lib/realtime/tenants/authorization.ex#L80) | Reuses Postgres row security to decide access instead of a second set of rules. |
| Store collaborative documents | **partykit/partykit** [`packages/y-partykit/src/storage.ts:415`](./data-and-backend/realtime-and-platform/vendored/partykit/packages/y-partykit/src/storage.ts#L415) | Saves Yjs updates as they arrive and merges them later, within Durable Object size limits. |
| Retry and spread calls between services in Go | **grpc/grpc-go** [`internal/backoff/backoff.go:86`](./data-and-backend/realtime-and-platform/vendored/grpc-go/internal/backoff/backoff.go#L86) | Short loop with jitter, a cap, reset and context support. |
| Run a scheduled job on only one server | **Unleash/unleash** [`src/lib/features/scheduler/job-store.ts:77`](https://github.com/Unleash/unleash/blob/5b3c5bd8831933cb144ec67714296e51221b5461/src/lib/features/scheduler/job-store.ts#L77) (upstream) | Shows a simple table design with a lease and an attempt limit. AGPL, so write your own version. |
| Translate an app | **i18next/i18next** [`src/Interpolator.js:139`](./data-and-backend/realtime-and-platform/vendored/i18next/src/Interpolator.js#L139) | Covers variables, plurals, language fallback and loading, and can be installed as a package. |

## [Search Engines & Vector Databases](./data-and-backend/search-and-vector/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Add vector search to an app that already uses Postgres | **pgvector/pgvector** [`src/hnswscan.c:197`](./data-and-backend/search-and-vector/vendored/pgvector/src/hnswscan.c#L197) | Runs inside normal SQL, so filters, joins and transactions work, and a scan can continue when a filter removes too many rows. |
| Merge keyword and vector results | **weaviate/weaviate** [`usecases/traverser/hybrid/hybrid_fusion.go:93`](./data-and-backend/search-and-vector/vendored/weaviate/usecases/traverser/hybrid/hybrid_fusion.go#L93) | Score-based and rank-based fusion sit side by side, with weights and an explanation for each hit. |
| Search vectors with a strict filter | **qdrant/qdrant** [`lib/segment/src/index/hnsw_index/hnsw/read_view/dispatch.rs:33`](./data-and-backend/search-and-vector/vendored/qdrant/lib/segment/src/index/hnsw_index/hnsw/read_view/dispatch.rs#L33) | Clear rule for when to scan and when to use the graph, based on how many points pass the filter. |
| Add keyword matching to a vector store in Python | **chroma-core/chroma** [`chromadb/utils/embedding_functions/chroma_bm25_embedding_function.py:54`](./data-and-backend/search-and-vector/vendored/chroma/chromadb/utils/embedding_functions/chroma_bm25_embedding_function.py#L54) | Makes sparse BM25 term weights without a vocabulary file. Your index must still apply IDF. |
| Decide how many results to show without a fixed score limit | **weaviate/weaviate** [`entities/autocut/autocut.go:14`](./data-and-backend/search-and-vector/vendored/weaviate/entities/autocut/autocut.go#L14) | Finds where scores fall away, in one short file with no imports. |
| Retry calls to a search server without piling on | **milvus-io/milvus** [`pkg/util/retry/retry.go:38`](./data-and-backend/search-and-vector/vendored/milvus/pkg/util/retry/retry.go#L38) | Go loop that respects deadlines and keeps the real error. Add jitter, since it has none. |

## [Reliable Webhooks & Event Delivery](./data-and-backend/webhooks/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Verify webhooks you receive | **standard-webhooks/standard-webhooks** [`libraries/javascript/src/index.ts:172`](./data-and-backend/webhooks/examples/standard-webhooks/libraries/javascript/src/index.ts#L172) | Checks raw bytes, time and signature, supports secret rotation, and has versions for several languages. |
| Send webhooks to customers from your own Go service | **hookdeck/outpost** [`internal/scheduler/scheduler.go:254`](./data-and-backend/webhooks/vendored/outpost/internal/scheduler/scheduler.go#L254) | Has separate parts for retries, dead letters, signing and failure alerts under a permissive licence. |
| Stop customer URLs from reaching your internal network | **hookdeck/outpost** [`internal/netguard/guard.go:78`](./data-and-backend/webhooks/vendored/outpost/internal/netguard/guard.go#L78) | Checks the address at connect time, needs only the Go standard library and uses the IANA tables. |
| Process each webhook only once | **hookdeck/outpost** [`internal/idempotence/idempotence.go:116`](./data-and-backend/webhooks/vendored/outpost/internal/idempotence/idempotence.go#L116) | Redis claim per key that also handles two workers running at the same time. |
| Handle endpoints that keep failing | **svix/svix-webhooks** [`server/svix-server/src/worker.rs:131`](./data-and-backend/webhooks/vendored/svix-webhooks/server/svix-server/src/worker.rs#L131) | Simple rule: disable only after failures with no success for a set period. |
| Test webhooks on your own computer | **hookdeck/hookdeck-cli** [`pkg/listen/proxy/proxy.go:142`](https://github.com/hookdeck/hookdeck-cli/blob/e14e0c5ee987ea53400830ff26c0d6d60330dc57/pkg/listen/proxy/proxy.go#L142) (upstream) | Installable tool that forwards events to localhost and reconnects by itself. Needs a Hookdeck account. |

## [Workflow Automation & Orchestration](./devops-and-automation/automation/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Job queue in Python on Redis | **rq/rq** [`rq/scripts.py:213`](./devops-and-automation/automation/vendored/rq/rq/scripts.py#L213) | Smallest code to understand and embed, with atomic scripts and a recovery path for jobs lost between pop and start. |
| Job queue in Go | **hibiken/asynq** [`internal/rdb/rdb.go:337`](./devops-and-automation/automation/vendored/asynq/internal/rdb/rdb.go#L337) | Permissive licence and all state changes are in one file of Redis scripts, with leases and recovery of dead workers. |
| Job queue in Node.js without Redis | **timgit/pg-boss** [`src/plans.ts:2747`](./devops-and-automation/automation/vendored/pg-boss/src/plans.ts#L2747) | The whole queue is SQL in one file, including SKIP LOCKED fetch, so it needs only Postgres. |
| Durable workflows that survive a crash | **dbos-inc/dbos-transact-py** [`dbos/_core.py:2932`](./devops-and-automation/automation/vendored/dbos-transact-py/dbos/_core.py#L2932) | A library plus Postgres; no separate server to run. |
| Scheduled jobs inside one Go process | **go-co-op/gocron** [`job.go:1315`](./devops-and-automation/automation/vendored/gocron/job.go#L1315) | Covers cron, interval, daily and monthly times with overlap limits and hooks for locks across servers. |
| Control a browser from code | **puppeteer/puppeteer** [`packages/puppeteer-core/src/api/locators/locators.ts:134`](./devops-and-automation/automation/vendored/puppeteer/packages/puppeteer-core/src/api/locators/locators.ts#L134) | Waits for a stable, enabled element before acting and cleans up browser processes. |
| Visual automation builder | **node-red/node-red** [`packages/node_modules/@node-red/runtime/lib/flows/Flow.js:598`](./devops-and-automation/automation/vendored/node-red/packages/node_modules/@node-red/runtime/lib/flows/Flow.js#L598) | Permissive, can be embedded in an Express app, with error routing and partial deploys. |
| Compute the next tasks of a DAG | **kestra-io/kestra** [`core/src/main/java/io/kestra/core/runners/FlowableUtils.java:285`](./devops-and-automation/automation/vendored/kestra/core/src/main/java/io/kestra/core/runners/FlowableUtils.java#L285) | Next tasks are computed from saved state in mostly static functions, so the logic can be ported and tested alone. |

## [Code Quality & Review](./devops-and-automation/code-quality/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Apply automatic fixes to text or code | **eslint/eslint** [`lib/linter/source-code-fixer.js:61`](./devops-and-automation/code-quality/vendored/eslint/lib/linter/source-code-fixer.js#L61) | Small file in the local copy that is easy to lift into any JavaScript tool. |
| Generate nicely formatted code | **prettier/prettier** [`src/document/printer/printer.js:179`](./devops-and-automation/code-quality/vendored/prettier/src/document/printer/printer.js#L179) | Layout engine that is separate from any language and can be used from the npm package. |
| Review pull requests with AI | **The-PR-Agent/pr-agent** [`pr_agent/algo/pr_processing.py:883`](./devops-and-automation/code-quality/vendored/pr-agent/pr_agent/algo/pr_processing.py#L883) | MIT licence, supports several git hosts, and handles diffs too large for one call. |
| Turn on a strict checker without fixing every old problem first | **vimeo/psalm** [`src/Psalm/ErrorBaseline.php:40`](./devops-and-automation/code-quality/vendored/psalm/src/Psalm/ErrorBaseline.php#L40) | Baseline stores the code text, so moved lines stay known, and it only shrinks when updated. |
| Skip files that have not changed | **prettier/prettier** [`src/cli/format-results-cache.js:35`](./devops-and-automation/code-quality/vendored/prettier/src/cli/format-results-cache.js#L35) | Short local file that can compare by file date or by content. |
| Fail a build when quality or coverage drops | **SonarSource/sonarqube** [`server/sonar-server-common/src/main/java/org/sonar/server/qualitygate/QualityGateEvaluatorImpl.java:56`](https://github.com/SonarSource/sonarqube/blob/bfa4ec1cff6bff20a64b4dda1973647b2cdf9a12/server/sonar-server-common/src/main/java/org/sonar/server/qualitygate/QualityGateEvaluatorImpl.java#L56) (upstream) | Clear pass or fail rules that ignore percentages on very small changes. |
| Check the licences of code you use | **aboutcode-org/scancode-toolkit** [`src/licensedcode/index.py:966`](https://github.com/aboutcode-org/scancode-toolkit/blob/3c4fddd0e14f9a21a0400683bfa8ae2a9b96da03/src/licensedcode/index.py#L966) (upstream) | The only licence scanner here; run it as a command line tool. |

## [Deployment, Containers, CI/CD & Reverse Proxies](./devops-and-automation/deployment/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Replace a container on one server without downtime | **dokku/dokku** [`plugins/scheduler-docker-local/bin/scheduler-deploy-process-container:83`](https://github.com/dokku/dokku/blob/b3a8c350c88fe35878919e2e9076095e09515de1/plugins/scheduler-docker-local/bin/scheduler-deploy-process-container#L83) (upstream) | Starts the new container beside the old one, checks it, and only then retires the old one; any failure leaves the old one serving. |
| Canary release on Kubernetes | **argoproj/argo-rollouts** [`utils/replicaset/canary.go:124`](./devops-and-automation/deployment/vendored/argo-rollouts/utils/replicaset/canary.go#L124) | Works out how many old and new pods to run at each traffic percentage while respecting surge and unavailable limits. |
| Apply a set of Kubernetes manifests in the right order | **argoproj/argo-cd** [`gitops-engine/pkg/sync/sync_context.go:493`](./devops-and-automation/deployment/vendored/argo-cd/gitops-engine/pkg/sync/sync_context.go#L493) | Runs hooks and resources in ordered waves and tracks the result of each one. |
| Start services in dependency order | **docker/compose** [`internal/depgraph/depgraph.go:88`](./devops-and-automation/deployment/vendored/compose/internal/depgraph/depgraph.go#L88) | Runs independent services in parallel, waits for dependencies and reverses the order for shutdown. |
| Run background and cron jobs across several servers | **drone/drone** [`job/scheduler.go:51`](./devops-and-automation/deployment/vendored/drone/job/scheduler.go#L51) | Keeps jobs in your database with a cluster-wide limit, retries, deadlines and cancel. |
| Hide secrets in build logs | **buildkite/agent** [`internal/replacer/replacer.go:20`](./devops-and-automation/deployment/vendored/agent/internal/replacer/replacer.go#L20) | Masks secrets in a stream even when one is split across two writes. |
| Make a command line tool or agent update itself | **cloudflare/cloudflared** [`cmd/cloudflared/updater/workers_update.go:83`](./devops-and-automation/deployment/vendored/cloudflared/cmd/cloudflared/updater/workers_update.go#L83) | Checks the download, swaps the file with rollback and handles a running Windows exe. Add a signature check. |
| Issue HTTPS certificates for customers' own domains | **caddyserver/caddy** [`modules/caddytls/ondemand.go:77`](./devops-and-automation/deployment/vendored/caddy/modules/caddytls/ondemand.go#L77) | Asks your app whether a domain is allowed before requesting a certificate, which stops abuse. |
| Run commands on remote servers from a Node or PHP app | **Dokploy/dokploy** [`packages/server/src/utils/process/sshPool.ts:80`](./devops-and-automation/deployment/vendored/dokploy/packages/server/src/utils/process/sshPool.ts#L80) | About 130 lines, shares connections and never runs a command twice. Add a host key check. |
| Queue jobs for remote workers with leases | **woodpecker-ci/woodpecker** [`server/queue/fifo.go:45`](./devops-and-automation/deployment/vendored/woodpecker/server/queue/fifo.go#L45) | Leases, dependencies, label matching and restart recovery in one small package. |
| Add CI and release workflows to a GitHub repository | **actions/starter-workflows** [`ci/docker-publish.yml`](./devops-and-automation/deployment/workflows/github-starter-workflows/ci/docker-publish.yml) | Ready files with small permissions and signed images. |
| Put safe proxy behaviour in front of a Go service | **traefik/traefik** [`pkg/middlewares/retry/retry.go:53`](./devops-and-automation/deployment/vendored/traefik/pkg/middlewares/retry/retry.go#L53) | Standard Go handlers for retries, forwarded headers and shared rate limits, with the edge cases handled. |
| Generate nginx site config from user input | **NginxProxyManager/nginx-proxy-manager** [`backend/internal/nginx.js:31`](./devops-and-automation/deployment/vendored/nginx-proxy-manager/backend/internal/nginx.js#L31) | Tests each change, blocks injected config and removes a bad file so other sites keep working. |
| Run only one active copy of a service | **kubernetes/kubernetes** [`staging/src/k8s.io/client-go/tools/leaderelection/leaderelection.go:82`](./devops-and-automation/deployment/vendored/kubernetes/staging/src/k8s.io/client-go/tools/leaderelection/leaderelection.go#L82) | Well-defined timing rules and release on shutdown, available as a Go library. |
| Fetch URLs that users supply | **Infisical/infisical** [`backend/src/lib/validator/safe-request.ts:47`](./identity-and-security/security/vendored/infisical/backend/src/lib/validator/safe-request.ts#L47) | Connects only to the addresses it checked and covers awkward clients as well as plain HTTP. |

## [Monitoring, Incidents & Backups](./devops-and-automation/monitoring/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Decide when an alert starts, continues and ends | **prometheus/prometheus** [`rules/alerting.go:399`](./devops-and-automation/monitoring/vendored/prometheus/rules/alerting.go#L399) | Full state machine for alerts from metric queries, under a licence that allows copying. |
| Send alerts once and retry failed deliveries | **prometheus/alertmanager** [`notify/dedup_stage.go:50`](./devops-and-automation/monitoring/vendored/alertmanager/notify/dedup_stage.go#L50) | Separates the decision to notify again from delivery and retries, so each part can be reused. |
| Monitor websites and show uptime | **louislam/uptime-kuma** [`server/uptime-calculator.js:10`](./devops-and-automation/monitoring/vendored/uptime-kuma/server/uptime-calculator.js#L10) | Ready to run, and its uptime maths handles maintenance periods and restarts. |
| Collect and group application errors | **glitchtip/glitchtip-backend** [`apps/event_ingest/process_event.py:650`](./devops-and-automation/monitoring/vendored/glitchtip-backend/apps/event_ingest/process_event.py#L650) | MIT licence and accepts Sentry SDK events, with issue creation that is safe under load. |
| Keep passwords and card numbers out of logs and error reports | **glitchtip/glitchtip-backend** [`apps/event_ingest/pii_scrubber.py:266`](./devops-and-automation/monitoring/vendored/glitchtip-backend/apps/event_ingest/pii_scrubber.py#L266) | One file with no outside packages that you can copy. |
| Collect traces, metrics and logs and forward them | **open-telemetry/opentelemetry-collector** [`exporter/exporterhelper/internal/queue/persistent_queue.go:63`](./devops-and-automation/monitoring/vendored/opentelemetry-collector/exporter/exporterhelper/internal/queue/persistent_queue.go#L63) | Works with many vendors and keeps unsent data on disk. |
| Back up data and delete old backups by rule | **restic/restic** [`internal/data/snapshot_policy.go:189`](./devops-and-automation/monitoring/vendored/restic/internal/data/snapshot_policy.go#L189) | The only backup tool in this category, with clear keep-daily, weekly and monthly rules. |
| Run an on-call rota | **grafana-cold-storage/oncall** [`engine/apps/schedules/models/on_call_schedule.py:818`](https://github.com/grafana-cold-storage/oncall/blob/af0fbd40558c9a63bcf438589894c440fc434a54/engine/apps/schedules/models/on_call_schedule.py#L818) (upstream) | The only project here that works out who is on call, with overrides and priorities. |

## [Unit, Integration, E2E & Load Testing](./devops-and-automation/testing/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Load test an HTTP API at a steady or changing rate | **tsenart/vegeta** [`lib/attack.go:446`](./devops-and-automation/testing/vendored/vegeta/lib/attack.go#L446) | Small Go library with a clear split between timing, sending and results. |
| Find page elements as a user would and wait for the UI to settle | **testing-library/dom-testing-library** [`src/wait-for.js:18`](./devops-and-automation/testing/vendored/dom-testing-library/src/wait-for.js#L18) | Permissive, small, and works with any framework. |
| Mock or record an HTTP API for tests | **wiremock/wiremock** [`wiremock-core/src/main/java/com/github/tomakehurst/wiremock/stubbing/StoreBackedStubMappings.java:94`](./devops-and-automation/testing/vendored/wiremock/wiremock-core/src/main/java/com/github/tomakehurst/wiremock/stubbing/StoreBackedStubMappings.java#L94) | Covers stubs, step-by-step scenarios, recording and webhooks. |
| Find API bugs from an OpenAPI file | **schemathesis/schemathesis** [`src/schemathesis/specs/openapi/negative/mutations.py:392`](https://github.com/schemathesis/schemathesis/blob/6092a98289923f86643326519a4e11fd2fc1b956/src/schemathesis/specs/openapi/negative/mutations.py#L392) (upstream) | Creates invalid requests from the schema on purpose and handles logins, rate limits and outages. |
| Use a real database or service in tests | **testcontainers/testcontainers-java** [`core/src/main/java/org/testcontainers/containers/GenericContainer.java:341`](./devops-and-automation/testing/vendored/testcontainers-java/core/src/main/java/org/testcontainers/containers/GenericContainer.java#L341) | Handles readiness, clear failure messages and clean-up. |
| Check page speed and quality in CI | **GoogleChrome/lighthouse** [`core/runner.js:373`](./devops-and-automation/testing/vendored/lighthouse/core/runner.js#L373) | Permissive, and separates collecting page data from scoring it. |
| Run tests or jobs in a pool of worker processes | **mochajs/mocha** [`lib/nodejs/parallel-buffered-runner.js:87`](./devops-and-automation/testing/vendored/mocha/lib/nodejs/parallel-buffered-runner.js#L87) | Shows how to buffer results from Node workers and stop early. |
| Fuzz code in pull requests | **google/oss-fuzz** [`infra/cifuzz/fuzz_target.py:333`](./devops-and-automation/testing/vendored/oss-fuzz/infra/cifuzz/fuzz_target.py#L333) | Reports only repeatable crashes that the change introduced. |
| Mock HTTP calls in unit and UI tests | **mswjs/msw** [`src/node/async-handlers-controller.ts:14`](./devops-and-automation/testing/vendored/msw/src/node/async-handlers-controller.ts#L14) | The same handlers work in Node and the browser, and concurrent tests can keep their own mocks. |
| Fake server from an OpenAPI file | **stoplightio/prism** [`packages/http/src/mocker/index.ts:56`](./devops-and-automation/testing/vendored/prism/packages/http/src/mocker/index.ts#L56) | Validates requests and answers with the responses the spec defines. |
| Browser end-to-end tests | **microsoft/playwright** [`packages/injected/src/selectorGenerator.ts:78`](./devops-and-automation/automation/vendored/playwright/packages/injected/src/selectorGenerator.ts#L78) | Drives several browser engines and generates short, stable selectors by scoring role, text and test id candidates. |
| Screenshot comparison in CI | **reg-viz/reg-suit** [`packages/reg-keygen-git-hash-plugin/src/commit-explorer.ts:5`](./devops-and-automation/testing/vendored/reg-suit/packages/reg-keygen-git-hash-plugin/src/commit-explorer.ts#L5) | Works out the baseline commit from git and stores images outside the repository. |
| Find edge cases and race conditions | **dubzzz/fast-check** [`packages/fast-check/src/arbitrary/_internals/implementations/SchedulerImplem.ts:38`](./devops-and-automation/testing/vendored/fast-check/packages/fast-check/src/arbitrary/_internals/implementations/SchedulerImplem.ts#L38) | Generates inputs and async orderings, then shrinks a failure to a small case. |
| Unit test runner for a new TypeScript project | **vitest-dev/vitest** [`packages/mocker/src/node/hoistMocks.ts:113`](./devops-and-automation/testing/vendored/vitest/packages/mocker/src/node/hoistMocks.ts#L113) | Built on Vite, with ES module mocks and polling assertions. |

## [Desktop Applications](./frontend-and-mobile/desktop-apps/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Embed a terminal in a desktop app | **alacritty/alacritty** [`alacritty_terminal/src/event_loop.rs:46`](./frontend-and-mobile/desktop-apps/vendored/alacritty/alacritty_terminal/src/event_loop.rs#L46) | UI-free Rust library that keeps reading the shell while the UI draws. |
| Start a shell inside a Windows pseudo console from C# | **microsoft/terminal** [`samples/ConPTY/GUIConsole/GUIConsole.ConPTY/Processes/ProcessFactory.cs:21`](./frontend-and-mobile/desktop-apps/vendored/terminal/samples/ConPTY/GUIConsole/GUIConsole.ConPTY/Processes/ProcessFactory.cs#L21) | Small MIT sample that shows how to attach a process to ConPTY. |
| Reload a config file when it changes | **alacritty/alacritty** [`alacritty/src/config/monitor.rs:26`](./frontend-and-mobile/desktop-apps/vendored/alacritty/alacritty/src/config/monitor.rs#L26) | Handles editors that save by rename and groups bursts of events. |
| Copy, move and delete files with undo on Windows | **files-community/Files** [`src/Files.App/Utils/Storage/History/StorageHistoryOperations.cs:10`](./frontend-and-mobile/desktop-apps/vendored/Files/src/Files.App/Utils/Storage/History/StorageHistoryOperations.cs#L10) | Permissive code that reverses real file operations. |
| Snap windows or panels to zones | **microsoft/PowerToys** [`src/modules/fancyzones/FancyZonesLib/Layout.cpp:186`](./frontend-and-mobile/desktop-apps/vendored/PowerToys/src/modules/fancyzones/FancyZonesLib/Layout.cpp#L186) | Finds which zone or zones are under the pointer. |
| Split and run SQL scripts, including SQL written by AI | **dbeaver/dbeaver** [`plugins/org.jkiss.dbeaver.model.sql/src/org/jkiss/dbeaver/model/sql/parser/SQLScriptParser.java:92`](./frontend-and-mobile/desktop-apps/vendored/dbeaver/plugins/org.jkiss.dbeaver.model.sql/src/org/jkiss/dbeaver/model/sql/parser/SQLScriptParser.java#L92) | Splits scripts into statements using the rules of each database. |
| Save app settings to a JSON file without losing data | **mozilla-firefox/firefox** [`toolkit/modules/JSONFile.sys.mjs:95`](https://github.com/mozilla-firefox/firefox/blob/d3afe0fae96bc8cba019db843c74cc3178fdeb05/toolkit/modules/JSONFile.sys.mjs#L95) (upstream) | Temp-file writes, grouped saves, corrupt-file handling and backup restore in one 525-line module. |

## [Mobile Apps, PWA, File Uploads & Object Storage](./frontend-and-mobile/mobile-apps/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Make a web app work offline and send failed requests later | **GoogleChrome/workbox** [`packages/workbox-background-sync/src/Queue.ts:78`](./frontend-and-mobile/mobile-apps/vendored/workbox/packages/workbox-background-sync/src/Queue.ts#L78) | MIT and installable per package; the queue covers browsers with and without Background Sync. |
| Upload large files or whole folders from a browser | **dropzone/dropzone** [`packages/dropzone/src/dropzone.ts:1335`](./frontend-and-mobile/mobile-apps/vendored/dropzone/packages/dropzone/src/dropzone.ts#L1335) | MIT, no runtime dependencies, and already has chunks, parallel sending, retries and folder reading. |
| Send files between devices on the same network | **localsend/localsend** [`packages/core/src/discovery/mod.rs:349`](./frontend-and-mobile/mobile-apps/vendored/localsend/packages/core/src/discovery/mod.rs#L349) | Apache-2.0 Rust core with discovery, pinned certificates and streamed saving as separate modules. |
| Search a list and tolerate typing mistakes | **organicmaps/organicmaps** [`libs/base/levenshtein_dfa.cpp:280`](./frontend-and-mobile/mobile-apps/vendored/organicmaps/libs/base/levenshtein_dfa.cpp#L280) | Handles wrong, missing and swapped letters at low cost per word, under Apache-2.0. |
| Keep Android location updates working when Google location fails | **organicmaps/organicmaps** [`android/sdk/src/main/java/app/organicmaps/sdk/location/LocationHelper.java:37`](./frontend-and-mobile/mobile-apps/vendored/organicmaps/android/sdk/src/main/java/app/organicmaps/sdk/location/LocationHelper.java#L37) | Only project here with time limits and automatic change of location source. |
| Add swipe typing to a keyboard | **florisboard/florisboard** [`app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/StatisticalGlideTypingClassifier.kt:45`](./frontend-and-mobile/mobile-apps/vendored/florisboard/app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/StatisticalGlideTypingClassifier.kt#L45) | Complete recogniser in one Kotlin file under Apache-2.0, with the gesture detector beside it. |
| Accept signed S3 requests in your own server | **seaweedfs/seaweedfs** [`weed/s3api/auth_signature_v4.go:259`](./data-and-backend/databases/vendored/seaweedfs/weed/s3api/auth_signature_v4.go#L259) | Apache-2.0 and strict about unsigned headers, link age and bucket mismatch; the streaming reader is next to it. |
| Show a very long list in a mobile app | **facebook/react-native** [`packages/virtualized-lists/Lists/VirtualizeUtils.js:96`](./frontend-and-mobile/mobile-apps/vendored/react-native/packages/virtualized-lists/Lists/VirtualizeUtils.js#L96) | MIT list code that limits work per batch and handles rows of unknown height. |

## [UI Component Systems, Charts & Data Tables](./frontend-and-mobile/ui-components/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Very large or live time series | **leeoniya/uPlot** [`src/paths/linear.js:47`](./frontend-and-mobile/ui-components/vendored/uPlot/src/paths/linear.js#L47) | It reduces each pixel column to entry, low, high and exit, so spikes stay visible. |
| Everyday charts from data tables | **observablehq/plot** [`src/plot.js:22`](./frontend-and-mobile/ui-components/vendored/plot/src/plot.js#L22) | Marks and transforms combine into a chart with little code. |
| Accessible dialogs, menus and focus | **adobe/react-spectrum** [`packages/react-aria/src/focus/FocusScope.tsx:104`](./frontend-and-mobile/ui-components/vendored/react-spectrum/packages/react-aria/src/focus/FocusScope.tsx#L104) | Behaviour comes as hooks without styles, including nested focus traps and focus return. |
| Drag and drop lists or boards | **clauderic/dnd-kit** [`packages/helpers/src/move.ts:320`](./frontend-and-mobile/ui-components/vendored/dnd-kit/packages/helpers/src/move.ts#L320) | One helper updates a list or a set of columns, and keyboard sorting is included. |
| Editable data grid in React | **Comcast/react-data-grid** [`src/hooks/useViewportRows.ts:13`](./frontend-and-mobile/ui-components/vendored/react-data-grid/src/hooks/useViewportRows.ts#L13) | MIT source is small enough to read, with row windowing and in-cell editing. |
| Command palette | **dip/cmdk** [`cmdk/src/index.tsx:169`](./frontend-and-mobile/ui-components/vendored/cmdk/cmdk/src/index.tsx#L169) | Filtering, ranking and keyboard control are done; you supply items and styles. |
| PDF viewer with text search | **mozilla/pdf.js** [`web/pdf_find_controller.js:95`](./frontend-and-mobile/ui-components/vendored/pdf.js/web/pdf_find_controller.js#L95) | Search handles accents and line breaks, and the render queue draws visible pages first. |
| Styled components without a JavaScript framework | **saadeghi/daisyui** [`packages/daisyui/functions/pluginOptionsHandler.js:3`](./frontend-and-mobile/ui-components/vendored/daisyui/packages/daisyui/functions/pluginOptionsHandler.js#L3) | Tailwind class names with themes and an optional prefix, mostly plain CSS. |
| Table with sorting, filters and row selection in your own design | **TanStack/table** [`packages/table-core/src/features/row-selection/rowSelectionFeature.utils.ts:740`](./frontend-and-mobile/ui-components/vendored/table/packages/table-core/src/features/row-selection/rowSelectionFeature.utils.ts#L740) | Logic only, so any markup works, and it includes range selection and a worker for large data. |
| Copy and paste between a web grid and Excel or Sheets | **glideapps/glide-data-grid** [`packages/core/src/data-editor/copy-paste.ts:239`](./frontend-and-mobile/ui-components/vendored/glide-data-grid/packages/core/src/data-editor/copy-paste.ts#L239) | The clipboard code is one file that handles both HTML and plain text. |
| Form with validation and repeating rows | **react-hook-form/react-hook-form** [`src/useFieldArray.ts:52`](./frontend-and-mobile/ui-components/vendored/react-hook-form/src/useFieldArray.ts#L52) | Row ids, errors and touched flags move together, and late async results are dropped. |
| Rich text editor with mentions or slash commands | **ueberdosis/tiptap** [`packages/suggestion/src/suggestion.ts:43`](./frontend-and-mobile/ui-components/vendored/tiptap/packages/suggestion/src/suggestion.ts#L43) | Trigger matching, async lookup and dismissal are already separate pieces. |
| Dashboard with charts and a date range | **tremorlabs/tremor** [`src/components/BarChart/BarChart.tsx:559`](./frontend-and-mobile/admin-dashboards/vendored/tremor/src/components/BarChart/BarChart.tsx#L559) | Its whole source is in the local copy and is made for copying. |
| Chat window with streaming replies | **shadcn-ui/ui** [`packages/react/src/message-scroller/use-message-scroller-controller.ts:57`](./frontend-and-mobile/ui-components/vendored/ui/packages/react/src/message-scroller/use-message-scroller-controller.ts#L57) | Covers following, scrolling away and loading older messages, and needs only React. |
| Survey with branching and calculated answers | **surveyjs/survey-library** [`packages/survey-core/src/expressions/expressionExecutor.ts:152`](./frontend-and-mobile/ui-components/vendored/survey-library/packages/survey-core/src/expressions/expressionExecutor.ts#L152) | Core has no dependencies and checks expressions before running them. |

## [Authentication, SSO & Fine-Grained Authorization](./identity-and-security/authentication/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Rotate refresh tokens and detect stolen ones | **supabase/auth** [`internal/tokens/service.go:194`](./identity-and-security/authentication/vendored/auth/internal/tokens/service.go#L194) | Separates a lost response and parallel tabs from real theft, handles row locks, and saves the revocation even on error. |
| Add passkey login to a Java backend | **webauthn4j/webauthn4j** [`webauthn4j-core/src/main/java/com/webauthn4j/WebAuthnManager.java:60`](./identity-and-security/authentication/vendored/webauthn4j/webauthn4j-core/src/main/java/com/webauthn4j/WebAuthnManager.java#L60) | The only project in this list that is an importable WebAuthn verification library. |
| Email or SMS one-time codes that resist guessing | **ory/kratos** [`persistence/sql/persister_code.go:43`](./identity-and-security/authentication/vendored/kratos/persistence/sql/persister_code.go#L43) | Counts the attempt before checking and marks the code used atomically. |
| Roles and permissions inside one Go app | **casbin/casbin** [`enforcer.go:825`](./identity-and-security/authentication/vendored/casbin/enforcer.go#L825) | Runs in process with no extra service and covers roles, tenants, deny rules and attributes. |
| Share documents with users and nested groups | **openfga/openfga** [`internal/check/check.go:141`](./identity-and-security/authentication/vendored/openfga/internal/check/check.go#L141) | Skips unreachable paths early and has clear cache and consistency rules, plus plain SQL migrations. |
| List only the records a user may see | **open-policy-agent/opa** [`internal/compile/compile.go:53`](./identity-and-security/authentication/vendored/opa/internal/compile/compile.go#L53) | Turns policy conditions directly into SQL for four databases. |
| Move users over with their old password hashes | **ory/kratos** [`hash/hash_comparator.go:141`](./identity-and-security/authentication/vendored/kratos/hash/hash_comparator.go#L141) | Checks many legacy formats and comes with cost limits for imported hashes. |
| Slow down and block password guessing | **keycloak/keycloak** [`services/src/main/java/org/keycloak/services/managers/DefaultBruteForceProtector.java:54`](./data-and-backend/apis/vendored/keycloak/services/src/main/java/org/keycloak/services/managers/DefaultBruteForceProtector.java#L54) | Growing waits, fast-attempt detection and a separate limit for one-time codes, with a lock before reading the count. |
| Verify JWTs issued by another service or identity provider | **panva/jose** [`src/jwks/remote.ts:432`](./identity-and-security/authentication/vendored/jose/src/jwks/remote.ts#L432) | Fetches and rotates keys safely, supports EdDSA, needs no dependencies and makes requested claims mandatory. |
| Add login to a TypeScript web app | **better-auth/better-auth** [`packages/better-auth/src/oauth2/link-account.ts:203`](./identity-and-security/authentication/vendored/better-auth/packages/better-auth/src/oauth2/link-account.ts#L203) | Includes two-factor, login rate limits and careful account linking in one library. |
| Add passkeys | **MasterKale/SimpleWebAuthn** [`packages/server/src/authentication/verifyAuthenticationResponse.ts:26`](./identity-and-security/authentication/vendored/SimpleWebAuthn/packages/server/src/authentication/verifyAuthenticationResponse.ts#L26) | Covers both server and browser, all common attestation formats and known device quirks. |
| Add authenticator app codes (TOTP) | **yeojz/otplib** [`packages/totp/src/index.ts:355`](./identity-and-security/authentication/vendored/otplib/packages/totp/src/index.ts#L355) | The replay guard is built in through afterTimeStep, and the crypto part can be swapped for the browser. |
| Connect to an OpenID Connect or OAuth provider yourself | **panva/openid-client** [`src/index.ts:3520`](./identity-and-security/authentication/vendored/openid-client/src/index.ts#L3520) | Discovery, PKCE, nonce, DPoP and device polling are done, with checks for issuer mismatch. |
| Offer SAML single sign-on to business customers | **ory/polis** [`npm/src/controller/oauth.ts:74`](./identity-and-security/authentication/vendored/polis/npm/src/controller/oauth.ts#L74) | Your app only speaks OAuth while it handles SAML per tenant, and SCIM comes with it. |
| Build your own OAuth server | **oauthlib/oauthlib** [`oauthlib/oauth2/rfc6749/grant_types/authorization_code.py:98`](./identity-and-security/authentication/vendored/oauthlib/oauthlib/oauth2/rfc6749/grant_types/authorization_code.py#L98) | Runs the protocol checks and leaves storage to you, with no framework tied in. |
| Database sessions with no auth library | **lucia-auth/lucia** [`code/auth_session.ts:110`](./identity-and-security/authentication/vendored/lucia/code/auth_session.ts#L110) | One short file that hashes the secret, compares safely and extends expiry with few writes. |

## [Application & Supply-Chain Security](./identity-and-security/security/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Rate limit an Express API or login route | **express-rate-limit/express-rate-limit** [`source/ip-key-generator.ts:27`](./identity-and-security/security/vendored/express-rate-limit/source/ip-key-generator.ts#L27) | Complete MIT code with careful IPv6 handling and setup checks. |
| Find secrets in a repo or redact them from text | **gitleaks/gitleaks** [`config/gitleaks.toml`](./identity-and-security/security/configs/gitleaks-default/config/gitleaks.toml) | A large ready rule set that also works as input for your own scanner. |
| Encrypt files, exports or backups | **FiloSottile/age** [`age.go:155`](./identity-and-security/security/vendored/age/age.go#L155) | Small API, no settings to choose, and damaged or cut files are detected. |
| Hash user passwords | **jedisct1/libsodium** [`src/libsodium/crypto_pwhash/crypto_pwhash.c:193`](./identity-and-security/security/vendored/libsodium/src/libsodium/crypto_pwhash/crypto_pwhash.c#L193) | Argon2id by default, with a check for when to rehash. |
| Scan images and dependencies for known CVEs | **aquasecurity/trivy** [`pkg/report/sarif.go:45`](./identity-and-security/security/vendored/trivy/pkg/report/sarif.go#L45) | Covers images, packages and config, with reports CI tools can read. |
| Get secrets into Kubernetes | **external-secrets/external-secrets** [`pkg/controllers/externalsecret/externalsecret_controller.go:179`](./identity-and-security/security/vendored/external-secrets/pkg/controllers/externalsecret/externalsecret_controller.go#L179) | Keeps secrets in your vault or cloud store and refreshes them. |
| Issue and renew internal TLS certificates | **smallstep/certificates** [`ca/renew.go:20`](./identity-and-security/security/vendored/certificates/ca/renew.go#L20) | Private authority plus background renewal without a restart. |
| Scan your own running web app in CI | **zaproxy/zaproxy** [`docker/zap-baseline.py:232`](./identity-and-security/security/vendored/zaproxy/docker/zap-baseline.py#L232) | Passive scan with a simple pass or fail rules file. |

## [Discord Bots & Slash Commands](./messaging/discord/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Call the Discord REST API safely from JavaScript | **discordjs/discord.js** [`packages/rest/src/lib/handlers/SequentialHandler.ts:26`](./messaging/discord/vendored/discord.js/packages/rest/src/lib/handlers/SequentialHandler.ts#L26) | Handles bucket hashes, global limits and hidden sub-limits. |
| Verify Discord interactions sent over HTTP | **bwmarrin/discordgo** [`interactions.go:625`](./messaging/discord/vendored/discordgo/interactions.go#L625) | One small function that also restores the request body. |
| Buttons that keep working after a restart | **Rapptz/discord.py** [`examples/views/persistent.py:40`](./messaging/discord/examples/discord-py-examples/examples/views/persistent.py#L40) | Stores the needed id in the button itself and checks the clicker. |
| Start a new bot with command and event folders | **discordjs/discord.js** [`packages/create-discord-bot/template/TypeScript/src/util/loaders.ts:21`](./messaging/discord/vendored/discord.js/packages/create-discord-bot/template/TypeScript/src/util/loaders.ts#L21) | A complete small template that is present locally. |

## [Transactional Email, Templates & Local Testing](./messaging/email/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Send transactional email through an API | **resend/resend-node** [`src/resend.ts:204`](./data-and-backend/integrations/vendored/resend-node/src/resend.ts#L204) | Complete local client that returns errors as values and supports idempotency keys |
| Verify email provider webhooks | **resend/resend-python** [`resend/webhooks/_webhooks.py:27`](./messaging/email/vendored/resend-python/resend/webhooks/_webhooks.py#L27) | Standard library only, and it checks timestamp age and key rotation, which the Mailgun and SendGrid checks do not |
| Build HTML emails that survive Gmail and Outlook | **resend/react-email** [`packages/react-email/src/components/tailwind/tailwind.tsx:115`](./messaging/email/vendored/react-email/packages/react-email/src/components/tailwind/tailwind.tsx#L115) | Handles CSS inlining and Gmail limits, and has ready templates locally |
| Send over SMTP with pooling and rate limits | **nodemailer/nodemailer** [`src/smtp-pool/index.ts:98`](./messaging/email/vendored/nodemailer/src/smtp-pool/index.ts#L98) | Pooling, requeue with backoff and cancel in one transport |
| Deliver mail yourself, with tracking | **postalserver/postal** [`app/senders/smtp_sender.rb:3`](./messaging/email/vendored/postal/app/senders/smtp_sender.rb#L3) | Only permissive project here with direct MX delivery, soft and hard failure rules and tracking |
| Design a bulk campaign sender that can resume | **knadh/listmonk** [`internal/manager/pipe.go:95`](https://github.com/knadh/listmonk/blob/41ada938d582373bf9234847a8d04cfea19bfb36/internal/manager/pipe.go#L95) (upstream) | Safe checkpoint, error pause and send window in one short file; AGPL, so reference only |
| Test email in development | **axllent/mailpit** [`internal/smtpd/chaos/chaos.go:33`](https://github.com/axllent/mailpit/blob/1f1ccd007e399c83911634a56ba42edf9ae2bbf5/internal/smtpd/chaos/chaos.go#L33) (upstream) | Catches mail and can fake SMTP failures so you can test retries |

## [Facebook Graph API & Page Integrations](./messaging/facebook/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Send Facebook leads to a CRM or sheet | **saizul/meta-lead-ads-sync** [`src/processor.ts:44`](./messaging/facebook/examples/meta-lead-ads-sync/src/processor.ts#L44) | The only one read here with claims, per-destination retry and crash recovery. |
| Verify a Meta webhook signature | **saizul/meta-lead-ads-sync** [`src/signature.ts:21`](./messaging/facebook/examples/meta-lead-ads-sync/src/signature.ts#L21) | Strict format, constant-time and no dependencies; the same header is used by WhatsApp. |
| Read lead data from the Graph API with retries | **saizul/meta-lead-ads-sync** [`src/graph.ts:48`](./messaging/facebook/examples/meta-lead-ads-sync/src/graph.ts#L48) | Separates temporary Graph codes from permanent ones. |
| Parse signed_request or exchange tokens in Python | **mobolic/facebook-sdk** [`facebook/__init__.py:478`](./messaging/facebook/examples/facebook-sdk-python/facebook/__init__.py#L478) | One file covers signed requests, paging and token exchange. |
| Send CRM events to the Conversions API | **fbsamples/lead-ads-webhook-sample** [`omni/prjOmniCapi/workers/SignalSender.cs:14`](./messaging/facebook/examples/lead-ads-webhook-sample/omni/prjOmniCapi/workers/SignalSender.cs#L14) | The only Conversions API sender in this group. |

## [Instagram Platform & Messaging](./messaging/instagram/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Log in Instagram business accounts and keep tokens fresh | **amirsarhang/instagram-php-sdk** [`src/Auth/OAuth.php:27`](./messaging/instagram/examples/instagram-php-sdk/src/Auth/OAuth.php#L27) | Covers the whole code, short token, long token and refresh chain with unit tests. The Python SDK leaves OAuth out on purpose. |
| Publish images, reels, stories and carousels | **Inoue-AI/Inoue-AI-Instagram-SDK** [`instagram/apis/publishing.py:29`](./messaging/instagram/vendored/Inoue-AI-Instagram-SDK/instagram/apis/publishing.py#L29) | The only one here that creates containers, polls them and publishes. |
| Tell expired token, rate limit and permission errors apart | **Inoue-AI/Inoue-AI-Instagram-SDK** [`instagram/exceptions.py:107`](./messaging/instagram/vendored/Inoue-AI-Instagram-SDK/instagram/exceptions.py#L107) | Maps Meta error codes to separate exception classes ready for retry rules. |

## [Meta Platform & Graph Webhooks](./messaging/meta/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Send server-side conversion events to Meta | **facebook/facebook-nodejs-business-sdk** [`src/objects/serverside/event-request.js:24`](https://github.com/meta/facebook-nodejs-business-sdk/blob/83321d06ba8c38f7f2a16df5dbaa38cca846c551/src/objects/serverside/event-request.js#L24) (upstream) | The only one here with event normalising, customer data hashing and the events endpoint built in. |
| Call the Graph API from a backend service | **huandu/facebook** [`session.go:551`](./messaging/meta/examples/facebook-go-sdk/session.go#L551) | No dependencies, removes tokens from network errors, reads all usage headers and supports cancellation. |
| Verify a Facebook signed_request | **huandu/facebook** [`app.go:59`](./messaging/meta/examples/facebook-go-sdk/app.go#L59) | Correct HMAC input, algorithm check and constant-time compare. The Node SDK files read here have no such check. |

## [SMS & Voice Telephony](./messaging/sms-telephony/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Verify Twilio webhooks | **twilio/twilio-python** [`twilio/request_validator.py:92`](./messaging/sms-telephony/vendored/twilio-python/twilio/request_validator.py#L92) | The code is local and covers ports, form data and JSON bodies |
| Send push to many mobile devices | **firebase/firebase-admin-node** [`src/messaging/messaging.ts:162`](./messaging/sms-telephony/vendored/firebase-admin-node/src/messaging/messaging.ts#L162) | 500 messages per call with a result for each, and clear codes for dead tokens |
| Send browser push notifications | **web-push-libs/web-push** [`src/web-push-lib.js:16`](https://github.com/web-push-libs/web-push/blob/5cecd530ab2a0fc1ac45210232392c8c6877b01f/src/web-push-lib.js#L16) (upstream) | Does encryption and VAPID; install it as a package |
| Digest and throttle notifications | **novuhq/novu** [`libs/application-generic/src/services/throttle/redis-throttle.service.ts:7`](./messaging/sms-telephony/vendored/novu/libs/application-generic/src/services/throttle/redis-throttle.service.ts#L7) | Atomic per-user throttle that is safe for retried jobs, next to a digest design |
| Run your own SMS gateway to carriers | **jookies/jasmin** [`jasmin/managers/listeners.py:29`](./messaging/sms-telephony/vendored/jasmin/jasmin/managers/listeners.py#L29) | Only SMPP gateway here, with carrier throttling, retries and receipts |

## [Telegram Bots & Mini Apps](./messaging/telegram/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Run a Telegram webhook on any JavaScript server | **grammyjs/grammY** [`src/convenience/webhook.ts:106`](./messaging/telegram/vendored/grammY/src/convenience/webhook.ts#L106) | Has the widest set of server adapters read here and a constant-time secret check. |
| Multi-step conversations in Node | **telegraf/telegraf** [`src/scenes/context.ts:33`](./messaging/telegram/vendored/telegraf/src/scenes/context.ts#L33) | Scenes, expiry and wizard steps are part of the core, and concurrent updates share one session. |
| Verify Telegram Mini App login | **aiogram/aiogram** [`aiogram/utils/web_app.py:111`](./messaging/telegram/vendored/aiogram/aiogram/utils/web_app.py#L111) | Short, constant-time and typed; easy to port. |
| Python bot with Redis state | **aiogram/aiogram** [`aiogram/fsm/storage/redis.py:27`](./messaging/telegram/vendored/aiogram/aiogram/fsm/storage/redis.py#L27) | State, data expiry and a per-user lock in one file, under MIT. |

## [WhatsApp Business & Cloud API](./messaging/whatsapp/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Receive WhatsApp webhooks in JavaScript or TypeScript | **Secreto31126/whatsapp-api-js** [`src/index.ts:84`](./messaging/whatsapp/vendored/whatsapp-api-js/src/index.ts#L84) | Signature checking is on by default and it runs on Node, Deno, Bun and edge servers. |
| Build a WhatsApp bot in Python | **david-lev/pywa** [`pywa/server.py:298`](./messaging/whatsapp/vendored/pywa/pywa/server.py#L298) | Checks signatures, skips duplicate updates and routes to typed handlers. |
| Encrypt and decrypt WhatsApp Flows | **david-lev/pywa** [`pywa/utils.py:447`](./messaging/whatsapp/vendored/pywa/pywa/utils.py#L447) | The only project read here with the full key exchange, reply encryption and media checks. |
| Generate types or test data for the Cloud API | **meta/openapi** [`business-messaging-api_v23.0.yaml`](./messaging/whatsapp/examples/meta-openapi/business-messaging-api_v23.0.yaml) | Meta's own description with named examples for messages and webhooks. |
| Send limited-time offers and carousels | **fbsamples/whatsapp-business-jaspers-market** [`services/message-payloads.js:45`](./messaging/whatsapp/examples/jaspers-market/services/message-payloads.js#L45) | Small builders with the exact template components. |
| Connect as WhatsApp Web without the Cloud API | **WhiskeySockets/Baileys** [`packages/baileys/src/Utils/use-sqlite-auth-state.ts:429`](./messaging/whatsapp/vendored/Baileys/packages/baileys/src/Utils/use-sqlite-auth-state.ts#L429) | No browser needed, and session storage is transactional. |
| Keep a browser login alive across servers | **pedroslopez/whatsapp-web.js** [`src/authStrategies/RemoteAuth.js:27`](./data-and-backend/integrations/vendored/whatsapp-web.js/src/authStrategies/RemoteAuth.js#L27) | Backs up only the needed profile folders to any store. |

## [Subscription & Usage-Based Billing](./saas-and-billing/billing/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Prorate plan, seat and quantity changes | **polarsource/polar** [`server/polar/subscription/update.py:473`](./saas-and-billing/billing/vendored/polar/server/polar/subscription/update.py#L473) | Permissive licence, covers products, seats and units, and treats discounts correctly on both sides of the change. |
| Generate recurring invoices without double billing | **killbill/killbill** [`invoice/src/main/java/org/killbill/billing/invoice/tree/SubscriptionItemTree.java:39`](./saas-and-billing/billing/vendored/killbill/invoice/src/main/java/org/killbill/billing/invoice/tree/SubscriptionItemTree.java#L39) | The most defensive permissive code here: re-running it yields only the difference, and overlaps raise an error. |
| Prepaid credits and usage allowances | **openmeterio/openmeter** [`openmeter/credit/engine/run.go:122`](./saas-and-billing/billing/vendored/openmeter/openmeter/credit/engine/run.go#L122) | Handles priority, expiry, recurrence, resets and overage in an engine that takes usage from a callback. |
| Ingest usage events and store them for metering | **openmeterio/openmeter** [`openmeter/sink/sink.go:260`](./saas-and-billing/billing/vendored/openmeter/openmeter/sink/sink.go#L260) | Permissive, with batching, deduplication and a deliberate write order. |
| Send webhooks to customers | **polarsource/polar** [`server/polar/webhook/tasks.py:116`](./saas-and-billing/billing/vendored/polar/server/polar/webhook/tasks.py#L116) | Database-backed, ordered, signed with Standard Webhooks and aware of Retry-After. |
| Calculate invoice tax | **SolidInvoice/SolidInvoice** [`src/TaxBundle/Calculator/LineTaxCalculator.php:51`](./saas-and-billing/billing/vendored/SolidInvoice/src/TaxBundle/Calculator/LineTaxCalculator.php#L51) | Exact decimals, compound and inclusive tax, rate snapshots and unit tests. |
| Bill hosting services and suspend non-payers | **Paymenter/Paymenter** [`app/Console/Commands/CronJob.php:23`](./saas-and-billing/billing/vendored/Paymenter/app/Console/Commands/CronJob.php#L23) | The only project here with the full invoice, charge, suspend and terminate cycle for hosting. |
| Accept Bitcoin or Lightning | **btcpayserver/btcpayserver** [`BTCPayServer/HostedServices/InvoiceWatcher.cs:79`](./saas-and-billing/billing/vendored/btcpayserver/BTCPayServer/HostedServices/InvoiceWatcher.cs#L79) | The only one here that handles confirmations, replaced transactions, late and partial crypto payments. |

## [Ledgers & Accounting](./saas-and-billing/ledgers-and-accounting/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Add wallets and balances to an app | **blnkfinance/blnk** [`transaction_idempotency.go:158`](./saas-and-billing/ledgers-and-accounting/vendored/blnk/transaction_idempotency.go#L158) | Complete ledger server on Postgres and Redis with holds, safe retries and readable data. |
| Move money at very high volume with strict limits | **tigerbeetle/tigerbeetle** [`src/clients/python/samples/two-phase/main.py:76`](./saas-and-billing/ledgers-and-accounting/vendored/tigerbeetle/src/clients/python/samples/two-phase/main.py#L76) | A database built only for transfers, with limits, holds and grouped transfers built in and clients for six languages. |
| Split marketplace payments with fees and payouts | **formancehq/ledger** [`pkg/scenario/marketplace.go:131`](./saas-and-billing/ledgers-and-accounting/vendored/formancehq-ledger/pkg/scenario/marketplace.go#L131) | Fee and payout rules are short scripts, and the example covers deposit, purchase, reversal and payout. |
| Work out which purchase a sale came from (cost basis) | **beancount/beancount** [`beancount/parser/booking_method.py:203`](https://github.com/beancount/beancount/blob/fef7eae209b391fb7b9cb11650bae6abbf6c7aa6/beancount/parser/booking_method.py#L203) (upstream) | Shortest clear version of first-in, last-in and highest-cost matching. |
| Match imported bank lines and suggest a category | **Gnucash/gnucash** [`libgnucash/engine/Account.cpp:5506`](https://github.com/Gnucash/gnucash/blob/6301106e3ab787122df64b5b96a0207923d297b0/libgnucash/engine/Account.cpp#L5506) (upstream) | Learns from past choices with simple word counts and stays silent when unsure. |

## [Multi-Tenant SaaS Starters & Reference Apps](./saas-and-billing/saas/BEST-PARTS.md)

| To build | Start from | Why |
| :-- | :-- | :-- |
| Start a Next.js SaaS with sign-in and working Stripe billing | **openstarterkit/nextjs-saas-starter-kit** [`src/app/api/webhooks/stripe/route.ts:160`](./saas-and-billing/saas/examples/nextjs-saas-starter-kit/src/app/api/webhooks/stripe/route.ts#L160) | Of the plain Next.js starters read here, the only one that stores subscriptions. It waits for slow payments, handles refunds and turns it all into one access answer. |
| Process payment webhooks safely when they repeat or arrive late | **wasp-lang/open-saas** [`template/app/src/payment/subscription.ts:40`](./saas-and-billing/saas/vendored/open-saas/template/app/src/payment/subscription.ts#L40) | Fetches the current state from the payment company on every event, so order does not matter, and records each one-off event id once. |
| Keep each customer's data separate with teams, roles and invitations | **apptension/saas-boilerplate** [`packages/backend/apps/multitenancy/middleware.py:113`](./saas-and-billing/saas/vendored/apptension-saas-boilerplate/packages/backend/apps/multitenancy/middleware.py#L113) | Checks accepted membership on every request and has roles, permissions and signed invitations in code you own (Django). |
| Run background jobs without a separate queue server | **payloadcms/payload** [`packages/payload/src/queues/operations/runJobs/index.ts:85`](./saas-and-billing/saas/vendored/payload/packages/payload/src/queues/operations/runJobs/index.ts#L85) | Uses your existing database, recovers jobs from crashed workers and limits jobs that must not overlap. |
| Build an admin panel with tables, filters and forms | **refinedev/refine** [`packages/core/src/hooks/data/useUpdate.ts:169`](./saas-and-billing/saas/vendored/refine/packages/core/src/hooks/data/useUpdate.ts#L169) | Covers lists, edits, undo and caching for any API once you write one data provider. |
| Show bookable times across time zones | **calcom/cal.com** [`packages/features/schedules/lib/date-ranges.ts:226`](./saas-and-billing/saas/vendored/cal.com/packages/features/schedules/lib/date-ranges.ts#L226) | Handles clock changes, date overrides, days off and common free time, with tests to copy. |
| Start a Python API with a React front end | **fastapi/full-stack-fastapi-template** [`backend/app/api/deps.py:30`](./saas-and-billing/saas/vendored/full-stack-fastapi-template/backend/app/api/deps.py#L30) | Small and readable, with sign-in, settings and a typed client generated from the API. |
| Send webhooks to your customers | **vercel/next-forge** [`packages/webhooks/lib/svix.ts:8`](./saas-and-billing/saas/vendored/next-forge/packages/webhooks/lib/svix.ts#L8) | A few lines give each organisation delivery, retries and a portal through Svix. |
