# Best Parts: Real-Time Voice Agents

What to reuse from each project, found by reading its code. 18 projects: 3 reuse as is, 4 adapt, 10 reference only, 1 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Connect Asterisk phone calls to an AI agent | **ictinnovations/asterisk-ai-voice-agent** [`asterisk_ai_voice_agent/transport.py:136`](../../ai-and-agents/voice-agents/vendored/asterisk-ai-voice-agent/asterisk_ai_voice_agent/transport.py#L136) | Small, and handles pacing and interruption for both of Asterisk's audio connections. | Use pipecat-ai/pipecat when calls come from Twilio or another cloud provider. |
| Connect Twilio phone audio to a voice AI pipeline | **pipecat-ai/pipecat** [`src/pipecat/serializers/twilio.py:58`](../../ai-and-agents/voice-agents/vendored/pipecat/src/pipecat/serializers/twilio.py#L58) | Covers audio conversion, stopping queued speech, keypad digits and hang-up in one class. | Use livekit/agents if you already run a LiveKit server. |
| Keep speaking when a text-to-speech provider fails | **livekit/agents** [`livekit-agents/livekit/agents/tts/fallback_adapter.py:75`](../../ai-and-agents/voice-agents/vendored/agents/livekit-agents/livekit/agents/tts/fallback_adapter.py#L75) | Never repeats a half-heard sentence and tests failed providers in the background. | For language model failures use the FallbackLLM class in bolna-ai/bolna. |
| Decide when a caller has finished speaking | **pipecat-ai/pipecat** [`src/pipecat/audio/turn/smart_turn/base_smart_turn.py:52`](../../ai-and-agents/voice-agents/vendored/pipecat/src/pipecat/audio/turn/smart_turn/base_smart_turn.py#L52) | Judges the audio itself with a local model and falls back to a silence limit. | Use DynamicEndpointing in livekit/agents to adapt the wait to each caller without a model. |
| Run outbound call campaigns within concurrency limits | **dograh-hq/dograh** [`api/services/call_concurrency/rate_limiter.py:25`](../../ai-and-agents/voice-agents/vendored/dograh/api/services/call_concurrency/rate_limiter.py#L25) | Checks customer and campaign limits together in Redis and frees slots after crashes. | Use rasonyang/ai-native-callcenter if one dialler process is enough and you want no Redis. |
| Predictive dialling that avoids calls nobody can take | **rasonyang/ai-native-callcenter** [`internal/campaign/capacity.go:211`](../../ai-and-agents/voice-agents/vendored/ai-native-callcenter/internal/campaign/capacity.go#L211) | Sets the pace from recent answer rates with a safety margin and stops when overflow rises. | Read the queue rules in signalwire/freeswitch when you mainly route inbound callers to people. |
| Convert and resample phone audio in Go | **rasonyang/ai-native-callcenter** [`internal/media/g711.go:127`](../../ai-and-agents/voice-agents/vendored/ai-native-callcenter/internal/media/g711.go#L127) | Standard-library code for both phone codecs, with a streaming downsampler beside it. | Run sipwise/rtpengine as a service when you must relay or convert whole call streams. |

## Every project

### ictinnovations/asterisk-ai-voice-agent

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/voice-agents/vendored/asterisk-ai-voice-agent/) · [upstream](https://github.com/ictinnovations/asterisk-ai-voice-agent)

Small Python service that takes calls from Asterisk over AudioSocket or chan_websocket, transcribes the caller, streams an LLM reply and speaks it sentence by sentence, stopping when the caller talks.

- **Two Asterisk media transports behind one interface**: [`asterisk_ai_voice_agent/transport.py:136`](../../ai-and-agents/voice-agents/vendored/asterisk-ai-voice-agent/asterisk_ai_voice_agent/transport.py#L136) `WebSocketTransport`. Handles who controls playback timing. AudioSocket is paced one 20 ms frame at a time against a deadline; chan_websocket is sent up to 2 seconds ahead and flushed on interruption. Both return only when the caller has heard the audio.
- **Speech for one turn without gaps**: [`asterisk_ai_voice_agent/agent.py:159`](../../ai-and-agents/voice-agents/vendored/asterisk-ai-voice-agent/asterisk_ai_voice_agent/agent.py#L159) `_TurnSpeaker`. Synthesises the next sentence while the current one plays, holds a bounded lead, and tracks which sentences reached the caller so the chat history records what was heard.
- **Sentence splitter for streamed text**: [`asterisk_ai_voice_agent/agent.py:101`](../../ai-and-agents/voice-agents/vendored/asterisk-ai-voice-agent/asterisk_ai_voice_agent/agent.py#L101) `next_chunk`. Skips abbreviations, initials, decimals and list numbers, knows Urdu and Hindi full stops, and cuts at a comma only once a sentence passes 120 characters.
- **AudioSocket frame codec**: [`asterisk_ai_voice_agent/audiosocket.py:43`](../../ai-and-agents/voice-agents/vendored/asterisk-ai-voice-agent/asterisk_ai_voice_agent/audiosocket.py#L43) `Frame`. Reads and writes the 3-byte header format in about 70 lines with only the standard library.
- Use it to: connect Asterisk to an AI voice agent; AudioSocket server in Python; Asterisk chan_websocket client; split LLM text into sentences for speech
- Copy with it: `asterisk_ai_voice_agent/llm.py`; `asterisk_ai_voice_agent/stt.py`; `asterisk_ai_voice_agent/tts.py`; `asterisk_ai_voice_agent/tools.py`; `config.example.yaml`; `personas.example.yaml`
- Needs: Asterisk 18+ with AudioSocket, or 20.18+/22.8+ for chan_websocket; websockets; httpx; anthropic; openai; piper-tts; webrtcvad-wheels; numpy; pyyaml
- Change: transport.py plus audiosocket.py lift out alone. Set your personas and keys, raise max_concurrent_calls (default 2), and set the chan_websocket control format to json. Keep the servers on localhost or add authentication.
- Watch out: The register endpoint has no authentication and reads the request in one read, so a split body fails. Registered call IDs that never connect are never removed. Extra calls wait silently for a free slot instead of being refused. The final transcript is posted without the webhook auth header that tool calls use. Tool calls make the caller wait up to 15 seconds with no filler. Tests exist upstream but not locally.
- README says otherwise: The catalog mentions companion FreeSWITCH ESL support; the README only links a separate repository for it, and there is no FreeSWITCH code in the files here.

### livekit/agents

**Reuse as is** · `Apache-2.0` · [local copy](../../ai-and-agents/voice-agents/examples/livekit-agents-examples/) · [core code](../../ai-and-agents/voice-agents/vendored/agents/) · [upstream](https://github.com/livekit/agents)

Python framework that runs one agent job per call and joins speech-to-text, LLM and text-to-speech with turn-taking. The parts read cover adaptive end-of-turn delay, TTS failover, phone-menu loop detection and a process supervisor.

- **TTS failover with background recovery**: [`livekit-agents/livekit/agents/tts/fallback_adapter.py:75`](../../ai-and-agents/voice-agents/vendored/agents/livekit-agents/livekit/agents/tts/fallback_adapter.py#L75) `FallbackAdapter`. Tries voices in order and resamples when rates differ. If a voice fails after audio was heard it stops instead of repeating the sentence with another voice. Failed providers are re-checked in the background with doubling, jittered delays, and an optional sticky mode keeps the voice that last worked.
- **End-of-turn delay that learns the caller's pauses**: [`livekit-agents/livekit/agents/voice/endpointing.py:49`](../../ai-and-agents/voice-agents/vendored/agents/livekit-agents/livekit/agents/voice/endpointing.py#L49) `DynamicEndpointing`. Keeps a smoothed average of mid-turn pauses, clamped between a minimum and maximum. Ignores pauses that span an agent turn, backchannels, and pauses longer than the maximum, and learns from a caller who cuts in right after the agent starts.
- **Supervisor for one process per job**: [`livekit-agents/livekit/agents/ipc/supervised_proc.py:95`](../../ai-and-agents/voice-agents/vendored/agents/livekit-agents/livekit/agents/ipc/supervised_proc.py#L95) `SupervisedProc`. Pings the child and kills it when it stops answering, watches memory, asks for a stack dump before killing, and settles its shutdown futures when the channel closes so closing never waits for an answer that cannot come.
- **Loop detector for phone menus**: [`livekit-agents/livekit/agents/voice/ivr/ivr_activity.py:93`](../../ai-and-agents/voice-agents/vendored/agents/livekit-agents/livekit/agents/voice/ivr/ivr_activity.py#L93) `TfidfLoopDetector`. Compares each new transcript with the last 20 using TF-IDF in plain numpy and reports a loop after 3 similar lines in a row, so an agent notices that a menu is repeating.
- Use it to: real-time voice agent in Python; fail over between text-to-speech providers; decide when a caller has finished speaking; navigate a phone menu with an AI agent; supervise worker processes per call
- Copy with it: `livekit-agents/livekit/agents/utils/aio`; `livekit-agents/livekit/agents/ipc/channel.py`; `livekit-agents/livekit/agents/ipc/proto.py`
- Needs: livekit-agents package; livekit rtc SDK; numpy; a LiveKit server for real calls; provider plugins for STT, LLM and TTS
- Change: Install the package rather than copying; the pieces depend on its event and audio types. TfidfLoopDetector is the exception: it needs only re and numpy and lifts out alone. DynamicEndpointing needs the ExpFilter helper as well.
- Watch out: When every TTS is marked down the adapter retries all of them in order, which can add a long silence. The main session files are very large (agent_activity.py is about 295 KB), so patching a fork is costly. IVR silence handling is a fixed 5 second debounce by default. On Windows the supervisor uses terminate and sends no stack-dump signal in the kill step.

### pipecat-ai/pipecat

**Reuse as is** · `BSD-2-Clause` · [local copy](../../ai-and-agents/voice-agents/examples/pipecat-quickstart/) · [core code](../../ai-and-agents/voice-agents/vendored/pipecat/) · [upstream](https://github.com/pipecat-ai/pipecat)

Python pipeline framework where audio, text and control move as frames through processors. The parts read translate Twilio's media WebSocket to frames, run a local audio model to judge whether the speaker finished, and switch between services on errors.

- **Twilio Media Streams adapter**: [`src/pipecat/serializers/twilio.py:58`](../../ai-and-agents/voice-agents/vendored/pipecat/src/pipecat/serializers/twilio.py#L58) `TwilioFrameSerializer`. Converts mu-law to and from the pipeline's sample rate, sends Twilio's clear event on interruption so queued speech stops, reads keypad digits, and hangs up once through the REST API, treating code 20404 as already ended. Rejects half-filled credentials and region without edge at start-up.
- **End-of-turn check on audio**: [`src/pipecat/audio/turn/smart_turn/base_smart_turn.py:52`](../../ai-and-agents/voice-agents/vendored/pipecat/src/pipecat/audio/turn/smart_turn/base_smart_turn.py#L52) `BaseSmartTurn`. Keeps a little audio from before speech began, trims the idle buffer, converts to float once per turn, runs the model on its own single thread so the event loop is not blocked, and falls back to a silence limit.
- **Provider failover inside a live pipeline**: [`src/pipecat/pipeline/service_switcher.py:180`](../../ai-and-agents/voice-agents/vendored/pipecat/src/pipecat/pipeline/service_switcher.py#L180) `ServiceSwitcherStrategyFailover`. Moves to the next usable service only when the active one reports it can no longer work, so a small error does not cause a switch. Going back to the first service is left to your code through an event.
- Use it to: connect Twilio Media Streams to an AI agent; detect end of turn from audio; switch AI provider when one fails; voice pipeline in Python
- Copy with it: `src/pipecat/serializers/base_serializer.py`; `src/pipecat/audio/turn/base_turn_analyzer.py`; `src/pipecat/audio/turn/smart_turn/local_smart_turn_v3.py`; `src/pipecat/pipeline/parallel_pipeline.py`
- Needs: pipecat-ai package; numpy; aiohttp for Twilio hang-up; an ONNX runtime for the bundled turn model
- Change: Install pipecat-ai and import these classes. To use the Twilio logic elsewhere, copy the serialize and deserialize message shapes and supply your own resampler and frame types.
- Watch out: Hang-up is attempted once and only logged on failure, so a failed REST call can leave a paid call open. The Twilio serializer does not verify who opened the WebSocket. Twilio mark events are not handled in this file, so it does not tell you when audio finished playing. The bundled turn model is an 8.7 MB file.

### bolna-ai/bolna

**Adapt** · `MIT` · [local copy](../../ai-and-agents/voice-agents/vendored/bolna/) · [upstream](https://github.com/bolna-ai/bolna)

Python phone-agent platform. The local copy has the LLM clients, voices and small managers: turn state and interruption timing, LLM failover, and a voicemail check that asks a model about early transcripts.

- **Turn and interruption state**: [`bolna/agent_manager/interruption_manager.py:8`](../../ai-and-agents/voice-agents/vendored/bolna/bolna/agent_manager/interruption_manager.py#L8) `InterruptionManager`. Tags each reply with a sequence ID and answers send, wait or block for every audio chunk, so audio from a cancelled reply is dropped while a pause only delays it. Records interruptions, talk time and caller-to-agent latency using the provider's own speech end time.
- **LLM failover for a live call**: [`bolna/llms/fallback_llm.py:78`](../../ai-and-agents/voice-agents/vendored/bolna/bolna/llms/fallback_llm.py#L78) `FallbackLLM`. Re-runs a turn only if nothing was output yet. A passing fault that failed within 1.5 seconds gets one retry on the same model, otherwise the next model serves the rest of the call. Model-specific settings are not carried over to the fallback.
- **Voicemail check on transcripts**: [`bolna/agent_manager/voicemail_handler.py:19`](../../ai-and-agents/voice-agents/vendored/bolna/bolna/agent_manager/voicemail_handler.py#L19) `VoicemailHandler`. Runs in the background, one check at a time, only in the first 30 seconds, and limits checks on partial transcripts by time and word count so it does not call the LLM on every word.
- Use it to: handle barge-in on phone calls; measure voice agent response latency; fall back to another LLM mid-call; detect voicemail with an LLM
- Copy with it: `bolna/constants.py`; `bolna/enums.py`; `bolna/prompts.py`
- Needs: openai; httpx; google-genai; a telephony provider such as Twilio or Plivo
- Change: InterruptionManager needs only a logger; swap configure_logger and copy it. FallbackLLM expects clients with generate_stream, fail_fast, invalidate_response_chain and close, plus next_built from the upstream helpers folder. VoicemailHandler reaches into the TaskManager object, so pass callbacks instead.
- Watch out: The class that connects these parts, task_manager.py, is about 628 KB upstream and is not in the local copy. An interruption threshold of 0 words turns interruption off rather than making it instant. Phrases in accidental_interruption_phrases trigger an interruption despite the name. Voicemail detection hangs up; the code read leaves no message.

### dograh-hq/dograh

**Adapt** · `BSD-2-Clause` · [local copy](../../ai-and-agents/voice-agents/vendored/dograh/) · [upstream](https://github.com/dograh-hq/dograh)

Python API and Next.js builder around pipecat. The campaign code claims contacts from a queue, takes a call slot and a rate token in Redis, dials through a provider, and pauses when pipelines fail too often.

- **Redis call slots and rate limit**: [`api/services/call_concurrency/rate_limiter.py:25`](../../ai-and-agents/voice-agents/vendored/dograh/api/services/call_concurrency/rate_limiter.py#L25) `RateLimiter`. One Lua script checks the customer limit and the campaign limit together and takes both or neither. Slots from crashed workers expire after 20 minutes, and a fleet-wide count is kept for autoscaling without scanning keys.
- **Batch dialler that never double-dials**: [`api/services/campaign/campaign_call_dispatcher.py:51`](../../ai-and-agents/voice-agents/vendored/dograh/api/services/campaign/campaign_call_dispatcher.py#L51) `CampaignCallDispatcher`. Claims only as many contacts as there are free slots, and returns claims only for setups that have really stopped. A setup that might still reach the provider keeps its claim for later recovery, and waiting for capacity does not use up a contact attempt.
- **Failure-rate breaker per campaign**: [`api/services/campaign/circuit_breaker.py:79`](../../ai-and-agents/voice-agents/vendored/dograh/api/services/campaign/circuit_breaker.py#L79) `CircuitBreaker`. Sliding window in Redis keyed by run ID, so a repeated result cannot count twice. Provider errors 401, 402 and 403 pause the campaign at once, and the last 20 failures are kept to explain the pause.
- Use it to: outbound calling campaign with concurrency limits; limit simultaneous calls per customer with Redis; pause a campaign when calls keep failing; self-hosted voice agent platform
- Copy with it: `api/services/call_concurrency/service.py`
- Needs: redis; PostgreSQL; pipecat-ai; loguru; a telephony provider
- Change: RateLimiter needs only a Redis URL and lifts out nearly as is. The dispatcher and breaker call the project's db_client and quota code, so keep their order of steps and replace those calls.
- Watch out: Slots go stale after a fixed 20 minutes, so a longer call stops counting against the limit. The breaker allows calls when Redis fails, while the rate limiter refuses them. Times come from each app server's clock, not Redis, so clock drift between servers skews the windows.

### jambonz/jambonz-api-server

**Adapt** · `MIT` · [local copy](../../ai-and-agents/voice-agents/vendored/jambonz-api-server/) · [upstream](https://github.com/jambonz/jambonz-api-server)

Express and MySQL admin API for the jambonz phone platform: accounts, carriers, numbers, applications and speech keys, plus a WebSocket that stores recordings. It does not process calls itself.

- **Guard against private destinations**: [`lib/utils/egress-guard.js:105`](../../ai-and-agents/voice-agents/vendored/jambonz-api-server/lib/utils/egress-guard.js#L105) `checkHostOrUrl`. Blocks private, loopback, link-local, carrier-NAT and reserved ranges for IPv4 and IPv6 plus known metadata names, checks every address a name resolves to, and accepts URLs, host:port, bare hosts and SIP addresses. Unresolvable names are refused.
- **Upload an endless stream to S3**: [`lib/record/s3-multipart-upload-stream.js:9`](../../ai-and-agents/voice-agents/vendored/jambonz-api-server/lib/record/s3-multipart-upload-stream.js#L9) `S3MultipartUploadStream`. A normal writable stream that starts the upload on first data, sends 5 MB parts, waits for each so memory stays small, and completes at the end, so length need not be known.
- Use it to: block webhooks to private network addresses; stream call recordings to S3; REST API to manage SIP carriers and phone numbers; bearer auth with JWT or API key
- Copy with it: `lib/record/utils.js`; `lib/record/encoder.js`; `lib/record/upload.js`
- Needs: Node.js 24.22.1+; @aws-sdk/client-s3 for uploads; MySQL and Redis for the full server
- Change: egress-guard.js uses only Node built-ins; set JAMBONES_BLOCK_PRIVATE_EGRESS=1 or change isEnabled, because it is off by default. Re-check the address when you connect. For the S3 stream, add an abort step on failure.
- Watch out: The guard runs when a value is saved, so a name that later resolves elsewhere passes; the file says so itself. The S3 stream never aborts a failed upload, leaving paid parts behind, and an empty recording fails because no upload was started. upload.js closes the socket when no uploader exists but then still builds the pipeline. Login tokens are accepted if the Redis logout check errors, and API keys are looked up as plain text.
- README says otherwise: The catalog describes SIP, WebRTC and call verbs. This repository only manages settings; the code read contains no call or media handling.

### rasonyang/ai-native-callcenter

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/voice-agents/vendored/ai-native-callcenter/) · [upstream](https://github.com/rasonyang/ai-native-callcenter)

Go call centre on FreeSWITCH with AI and human agents. The dialler works out how many calls it can ring from each campaign's answer rate; a separate media package converts and resamples phone audio.

- **Answer-rate pacing with overflow control**: [`internal/campaign/capacity.go:211`](../../ai-and-agents/voice-agents/vendored/ai-native-callcenter/internal/campaign/capacity.go#L211) `CapacityStats`. Plans with the upper end of a Wilson interval over the last 200 rung calls and assumes everyone answers until there are 50 samples. Too many answered calls without a bot tighten or stop over-dialling, and it stays stopped until the rate is clearly lower.
- **One check for every dialling limit**: [`internal/dialer/admit.go:332`](../../ai-and-agents/voice-agents/vendored/ai-native-callcenter/internal/dialer/admit.go#L332) `limit`. Checks campaign concurrency, total ringing, lines per number, provider quota, and expected answers against free bots minus a reserve for inbound calls, and names the limit that blocked the call.
- **Streaming downsampler**: [`internal/media/resample.go:61`](../../ai-and-agents/voice-agents/vendored/ai-native-callcenter/internal/media/resample.go#L61) `Downsampler`. Low-pass filters before dropping samples, and carries filter history and phase between chunks so odd-sized provider chunks join without clicks. Reuses its buffer to avoid allocations.
- **G.711 mu-law and A-law codec**: [`internal/media/g711.go:127`](../../ai-and-agents/voice-agents/vendored/ai-native-callcenter/internal/media/g711.go#L127) `Transcode`. Table lookups for both laws, direct conversion between them, the correct silence byte for each, and safe handling of the lowest 16-bit sample.
- Use it to: predictive dialler pacing; convert phone audio G.711 to PCM in Go; resample audio for speech models in Go; call centre agent status states
- Copy with it: `internal/media/format.go`; `internal/media/pool.go`; `internal/campaign/outcome.go`
- Needs: Go; github.com/google/uuid for capacity.go; FreeSWITCH and PostgreSQL for the whole product
- Change: Copy internal/media as it is. For pacing, take capacity.go with your own outcome names, then rewrite limit against your counters. You must also feed ring results only after the ring timeout, as its comments explain, or the rate is biased.
- Watch out: CapacityStats is not safe for concurrent use; the dialler's single loop owns it. Only whole-number rate changes are supported. The dialler assumes one running copy because its in-flight counts are in memory. The local copy has media, config and simulators but not the dialler or call code. The code has no legal dialling-rule guarantee you can rely on without your own review.

### 3cx/agentic-call-control

**Reference only** · `No licence file` · link only · [upstream](https://github.com/3cx/agentic-call-control)

TypeScript examples that bridge calls from the 3CX call control SDK to OpenAI, Gemini, xAI or Qwen realtime models, with tools for transfer, voicemail and hang-up.

- **Realtime bridge with announced call actions**: [`examples/openai-realtime/src/providers/openai-realtime.ts:41`](https://github.com/3cx/agentic-call-control/blob/0085d89cd6e8e8f901dfb59e2b6e4f219e25defb/examples/openai-realtime/src/providers/openai-realtime.ts#L41) (upstream) `createOpenAiRealtimeBridge`. Runs all tool calls, then has the model say the transfer line, and acts only after working out how much audio is still playing. Ignores interruptions while a tool call is streaming, and holds back a little audio before starting playback.
- **Tool schema converter per provider**: [`packages/mcp/src/tool-schema.ts:198`](https://github.com/3cx/agentic-call-control/blob/0085d89cd6e8e8f901dfb59e2b6e4f219e25defb/packages/mcp/src/tool-schema.ts#L198) (upstream) `normalizeToolDefinitions`. Keeps only the schema fields each provider accepts, expands local references first, makes names safe with a map back to the original, and throws if two tools end up with the same name.
- Use it to: connect a 3CX phone system to a realtime AI model; transfer a call after the AI announces it; convert MCP tool schemas for OpenAI, Gemini and Qwen
- Needs: @3cx/call-control-sdk; ws; @modelcontextprotocol/sdk; a 3CX system with call control access
- Change: No licence file was found, so ask 3CX before copying. Use it as a guide to the SDK and write your own bridge.
- Watch out: When the model's WebSocket closes, the code only logs it: no reconnect and no hang-up or fallback for the caller. Four near-identical examples must be fixed separately. No tests were seen in the file list.
- README says otherwise: The catalog calls this the official API and SDK. It holds only examples and two helper packages; the SDK is a separate package.

### asterisk/asterisk

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/asterisk/asterisk)

C phone system. The parts read are the answering machine detector and the WebSocket audio channel that lets an outside program send and receive call audio.

- **Answering machine detection**: [`apps/app_amd.c:181`](https://github.com/asterisk/asterisk/blob/476ebebf870db7174ca4cc9e1c66abb19323c7b9/apps/app_amd.c#L181) (upstream) `isAnsweringMachine`. Plain timing rules on silence and word counts with a reason for each result: long opening silence, long greeting or too many words mean machine; a short greeting then silence means human. Also limited by real time when audio stalls.
- **WebSocket audio channel**: [`channels/chan_websocket.c:474`](https://github.com/asterisk/asterisk/blob/476ebebf870db7174ca4cc9e1c66abb19323c7b9/channels/chan_websocket.c#L474) (upstream) `dequeue_frame`. Asterisk paces playback itself, tells you to stop at 900 queued frames and when to resume, and returns marks in order with the audio so you know what has been played. Markers do not use up an audio slot.
- Use it to: detect an answering machine; stream call audio over WebSocket; open-source PBX
- Needs: Asterisk
- Change: GPL code: run Asterisk separately and connect through its WebSocket channel, AudioSocket or REST interface. The detection rules are simple enough to write again in your own words.
- Watch out: Detection defaults are guesses to tune: 2 words at most, 1.5 second greeting, 5 seconds in total, so a person with a long greeting is marked as a machine. Early exits in the detector leave the channel format changed or unset only in failure cases; read before relying on it.

### fusionpbx/fusionpbx

**Reference only** · `No licence file` · link only · [upstream](https://github.com/fusionpbx/fusionpbx)

PHP web interface that manages FreeSWITCH. Its event socket class sends commands to the switch and reads replies and events.

- **FreeSWITCH event socket client in PHP**: [`resources/classes/event_socket.php:51`](https://github.com/fusionpbx/fusionpbx/blob/36e495c3c5bd23c3fb20e4ca0b1f4384c9f24af8/resources/classes/event_socket.php#L51) (upstream) `event_socket`. Parses headers and length-prefixed bodies. The newer bounded read never waits past its deadline, and adding a filter waits for its own confirmation while skipping unrelated events that arrive in between.
- Use it to: control FreeSWITCH from PHP; web admin for a multi-tenant phone system
- Needs: PHP; FreeSWITCH event socket
- Change: No licence file was found, so treat it as reading material and run it as a separate product if its terms suit you.
- Watch out: The older read_event loops without an overall limit when no data comes, so request can hang. Bodies are read with fgets in 1,024-byte steps. While add_filter waits, unrelated events are thrown away. Commands are sent as given, so callers must clean any user text.

### kamailio/kamailio

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/kamailio/kamailio)

C SIP proxy. The dispatcher module spreads calls over groups of servers and tracks their health; the pike module counts requests per IP address in a tree.

- **Health states with separate thresholds**: [`src/modules/dispatcher/dispatch.c:4693`](https://github.com/kamailio/kamailio/blob/5a4dd3eecb440243f6bda50b5520383b671a2179/src/modules/dispatcher/dispatch.c#L4693) (upstream) `ds_update_state`. A server goes down only after several missed replies and comes back only after several good ones, keeps probing while down, and fires an event only when it truly changes between up and down.
- **Choice of 17 balancing methods**: [`src/modules/dispatcher/dispatch.c:3339`](https://github.com/kamailio/kamailio/blob/5a4dd3eecb440243f6bda50b5520383b671a2179/src/modules/dispatcher/dispatch.c#L3339) (upstream) `ds_manage_routes`. Hashes on call ID, user or any value, plus round robin, weights, live call count and latency. Only a call-starting INVITE counts toward load.
- Use it to: load balance SIP servers; mark a backend up or down after failed checks; limit floods by IP address
- Needs: Kamailio
- Change: GPL code: run Kamailio in front of your SIP servers and set it up with its dispatcher module. The two-threshold health idea is easy to write yourself.
- Watch out: A set shares one lock and in-memory counters. In pike's split_node a child tests the current leaf counter but subtracts from the previous one, which looks like a slip, though it was not tested.

### loreste/siprec

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/loreste/siprec)

Go server that receives recorded calls over SIPREC. The parser takes the metadata XML out of a multipart SIP body, checks it, and builds a multipart answer.

- **SIPREC metadata reader and checker**: [`pkg/siprec/parser.go:342`](https://github.com/loreste/siprec/blob/c9c3dff5245fe074bbf98e8feff1b627893c1207/pkg/siprec/parser.go#L342) (upstream) `ValidateSiprecMessageWithOptions`. Separates errors from warnings so imperfect recorders can still connect. Checks states, reasons that fit each state, duplicate participants and references to missing ones, and can allow a message with no participants.
- **Multipart answer**: [`pkg/siprec/parser.go:183`](https://github.com/loreste/siprec/blob/c9c3dff5245fe074bbf98e8feff1b627893c1207/pkg/siprec/parser.go#L183) (upstream) `CreateMultipartResponse`. Sends the session description and metadata as two parts with the content headers and line endings SIP expects, using a random boundary.
- Use it to: SIPREC call recording server; parse SIPREC recording metadata
- Needs: Go; github.com/google/uuid; a phone system or border controller that sends SIPREC
- Change: GPL code: run it as its own service. If you write your own, use it as a checklist of what to validate.
- Watch out: The SIP server file is about 237 KB and one RTP function runs for roughly a thousand lines, which makes changes hard. The state and reason lists are the project's own strict table, so a valid recorder using other words may be refused.

### signalwire/freeswitch

**Reference only** · `MPL-1.1` · link only · [upstream](https://github.com/signalwire/freeswitch)

C telephone switch. Its call centre module keeps agents, tiers and waiting callers in a database and matches them with a choice of ring strategies.

- **Matching waiting callers to agents**: [`src/mod/applications/mod_callcenter/mod_callcenter.c:2275`](https://github.com/signalwire/freeswitch/blob/9287df922479550445538256d0e2428740b586f0/src/mod/applications/mod_callcenter/mod_callcenter.c#L2275) (upstream) `agents_callback`. Moves to the next agent tier only after its wait time, or at once if no one is logged in. Checks wrap-up, ready time and break status, then reserves the agent and the caller with conditional updates and re-reads them so two servers cannot take the same caller.
- **Ring strategies**: [`src/mod/applications/mod_callcenter/mod_callcenter.c:2471`](https://github.com/signalwire/freeswitch/blob/9287df922479550445538256d0e2428740b586f0/src/mod/applications/mod_callcenter/mod_callcenter.c#L2471) (upstream) `members_callback`. Shows the exact ordering for longest idle, least talk time, fewest calls, round robin, top down, ring all and progressive ringing, and adjusts callers already waiting when the strategy changes.
- Use it to: call queue with agent tiers; ring strategies for a call centre; software phone switch
- Needs: FreeSWITCH; a database, SQLite by default
- Change: Run FreeSWITCH as a service and control it through the event socket. The MPL licence covers its files, so read the queue rules and write your own instead of copying.
- Watch out: Top-down order is stored on the caller's channel, and the code comments warn it does not work across several servers. An agent on another server is skipped, not rung.

### sipwise/rtpengine

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/sipwise/rtpengine)

C media relay controlled by a SIP proxy over a small command protocol. The parts read are the command entry point and the cache that makes repeated commands harmless.

- **Duplicate-safe command cache**: [`daemon/cookie_cache.c:53`](https://github.com/sipwise/rtpengine/blob/cf749c44724b3e7f0006d69709052cc85d74e6a9/daemon/cookie_cache.c#L53) (upstream) `cookie_cache_lookup`. A resent command gets the saved reply, and if the first copy is still running the second waits for it instead of running twice. Two tables swap every 30 seconds, so old entries go without a sweep.
- **Command entry point**: [`daemon/control_ng.c:938`](https://github.com/sipwise/rtpengine/blob/cf749c44724b3e7f0006d69709052cc85d74e6a9/daemon/control_ng.c#L938) (upstream) `control_ng_process`. Checks the request ID before use, answers repeats from the cache, and accepts the same commands in bencode or JSON through one parser interface.
- Use it to: relay call audio between WebRTC and SIP; make UDP commands safe to resend
- Needs: rtpengine daemon; a SIP proxy such as Kamailio
- Change: GPL code: run it as a separate service and send it commands. Rebuild the duplicate cache in your own language from the description.
- Watch out: The request ID is the only key in the cache lookup, not the sender's address, so clients must use unique IDs. The functions read contain no authentication, so keep the control port private.

### TEN-framework/ten-framework

**Reference only** · `Apache-2.0 + extra conditions` · link only · [upstream](https://github.com/TEN-framework/ten-framework)

Framework of connected extensions for real-time agents. The turn detection extension sends the running transcript to a small model that answers finished, unfinished or wait, and holds the turn until it is complete.

- **Text turn detector with a wait answer**: [`ai_agents/agents/ten_packages/extension/ten_turn_detection/turn_detector.py:26`](https://github.com/TEN-framework/ten-framework/blob/44c24670c7ae51754b1e6ae4bf37d5b7fd9fcecf/ai_agents/agents/ten_packages/extension/ten_turn_detection/turn_detector.py#L26) (upstream) `TurnDetector`. Asks for a single token so the answer is quick, removes punctuation first so the transcriber's guess does not decide, cancels an older check when new speech arrives, and keeps listening on any timeout or error.
- **Turn buffer with a forced reply timer**: [`ai_agents/agents/ten_packages/extension/ten_turn_detection/extension.py:19`](https://github.com/TEN-framework/ten-framework/blob/44c24670c7ae51754b1e6ae4bf37d5b7fd9fcecf/ai_agents/agents/ten_packages/extension/ten_turn_detection/extension.py#L19) (upstream) `TENTurnDetectorExtension`. Joins final transcripts until the turn ends, interrupts the agent once at the start of a turn, drops the text when the caller asked to wait, and replies anyway after a set delay if the model never says finished.
- Use it to: decide if a caller finished speaking from text; end-of-turn detection with a small language model; handle wait or hold on in voice chat
- Needs: ten_runtime; openai; httpx with HTTP/2; a hosted turn detection model
- Change: Do not copy: the licence adds conditions to Apache 2.0, including no use that competes with Agora and no hosting on end-user devices. Follow the three-answer design in your own code, or run the framework within those terms.
- Watch out: Input and output token counts are swapped when passed to the usage hook. The model call waits up to 5 seconds. Any answer that is not unfinished or wait counts as finished, so a chatty general model would end every turn.

### vocodedev/vocode-core

**Reference only** · `MIT` · [local copy](../../ai-and-agents/voice-agents/vendored/vocode-core/) · [upstream](https://github.com/vocodedev/vocode-core)

Python voice conversation loop made of queue workers for transcripts, agent replies, synthesis and output. Every queued item can be interrupted, and the transcript is cut to the seconds that were played.

- **Interruptible conversation loop**: [`vocode/streaming/streaming_conversation.py:112`](../../ai-and-agents/voice-agents/vendored/vocode-core/vocode/streaming/streaming_conversation.py#L112) `StreamingConversation`. Its broadcast_interrupt drains every pending event under a lock, stops the output device and cancels the agent, synthesis and action workers together. Also asks if the caller is still there, then ends the call after a set number of tries.
- **Backchannel filter**: [`vocode/streaming/streaming_conversation.py:177`](../../ai-and-agents/voice-agents/vendored/vocode-core/vocode/streaming/streaming_conversation.py#L177) `is_transcription_backchannel`. While the bot speaks, phrases of three words or fewer and known fillers do not interrupt it, but are kept and added to the transcript later marked as backchannels. A setting turns this off.
- **Speech result that knows how much was spoken**: [`vocode/streaming/synthesizer/base_synthesizer.py:67`](../../ai-and-agents/voice-agents/vendored/vocode-core/vocode/streaming/synthesizer/base_synthesizer.py#L67) `SynthesisResult`. Pairs the audio stream with a function that maps seconds played to text, so an interrupted reply is stored as what was heard.
- Use it to: interrupt an AI voice while it speaks; ignore uh-huh while the bot is talking; record only what the caller heard; hang up after silence
- Copy with it: `vocode/streaming/models`
- Needs: python asyncio; sentry-sdk; nltk; loguru; speech and LLM provider SDKs
- Change: Use it to design your own loop; for new work start from pipecat or livekit. If you do fork it, add the upstream agent, transcriber, output_device and utils folders first, because the local files import them.
- Watch out: wait_for_filler_audio_to_finish calls Event.set() where it means is_set(), so it always returns early and marks the event as set. The spoken-text estimate divides bytes by sample rate, which counts 16-bit audio as twice its real length and cuts the text too short. The three-word rule means a caller saying 'stop' or 'no wait' is ignored at low sensitivity. Sentry calls are mixed into the core loop. Tests are upstream only.

### whobot-ai/awesome-voice-agents

**Reference only** · `CC0-1.0` · link only · [upstream](https://github.com/whobot-ai/awesome-voice-agents)

One long list in English and Chinese that links voice agent frameworks, speech models, turn detection and learning material. It has no code.

- **Categorised project list**: [`README.md`](https://github.com/whobot-ai/awesome-voice-agents/blob/601f36bb2c6cb8fec4b14dc90fe17e7e96f2f859/README.md) (upstream). Has separate sections for voice activity detection, turn detection, speech-to-text, text-to-speech and speech-to-speech models, which helps when you need one part rather than a whole framework.
- Use it to: find voice AI tools; compare turn detection and speech projects
- Change: Use it to find candidates, then check each project's code and licence.
- Watch out: Descriptions are the list author's words and were not checked here.

### vicidial/vicidial

**Skip** · `No licence file` · link only · [upstream](https://github.com/vicidial/vicidial)

A small web page repository: a short Chinese README, an index page and three stylesheets. There is no dialler code in it.

- Use it to: predictive dialler for Asterisk
- Watch out: Nothing to reuse: the whole repository is six files with no program code. For dialler pacing read rasonyang/ai-native-callcenter instead.
- README says otherwise: The README describes VICIDIAL as call centre software, but this repository does not contain it.

---
[← Real-Time Voice Agents](./README.md) · [All best parts](../../BEST-PARTS.md)
