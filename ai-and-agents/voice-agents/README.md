# Real-Time Voice Agents

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/voice-agents/` · **Tags**: `voice-agents`, `livekit`, `pipecat`, `vocode`, `webrtc`, `stt`, `tts`, `turn-detection`

Real-time WebRTC/telephony voice agent examples from LiveKit Agents and Pipecat, plus Vocode and Rasa integration notes.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/livekit-agents-examples/`](./examples/livekit-agents-examples/) - LiveKit Agents real-time voice & telephony examples (`Apache-2.0`)
- [`examples/pipecat-quickstart/`](./examples/pipecat-quickstart/) - Pipecat voice & multimodal quickstart (`BSD-2-Clause`)

## When to Use What

| Framework | License | Best For |
| :--- | :--- | :--- |
| **LiveKit Agents** | Apache-2.0 | Production WebRTC & SIP telephony voice agents with turn detection |
| **Pipecat** | BSD-2-Clause | Composable real-time audio/video/STT/LLM/TTS pipelines |
| **Vocode** | MIT | Voice bot experimentation across Twilio & LLM backends |
| **Rasa** | Apache-2.0 | Structured NLU dialogue flows (see [Chatbots](../chatbots/README.md)) |

## How It Works (Architecture)

```mermaid
flowchart LR
  Caller["Phone / WebRTC Audio"] --> Transport["LiveKit / Daily / Twilio Stream"]
  Transport --> VAD["VAD & Turn Detection"]
  VAD --> STT["Streaming STT"] --> LLM["LLM"] --> TTS["Streaming TTS"] --> Transport
```

## Dependencies & Prerequisites

- Python 3.10+
- LiveKit / Deepgram / OpenAI / Cartesia API keys (or local Whisper + Piper)

## Setup & Quickstart

```bash
# Explore LiveKit Agents & Pipecat quickstart examples
ls ai-and-agents/voice-agents/examples/livekit-agents-examples/examples
ls ai-and-agents/voice-agents/examples/pipecat-quickstart/examples/quickstart
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [whobot-ai/awesome-voice-agents](https://github.com/whobot-ai/awesome-voice-agents) | `CC0-1.0` | - | 81 | A curated list of voice AI agent frameworks, tools, resources, and best practices |
| [livekit/agents](https://github.com/livekit/agents) | `Apache-2.0` | Python | 16.0k | **Vendored** at [`examples/livekit-agents-examples/`](./examples/livekit-agents-examples/) - A framework for building realtime voice AI agents 🤖🎙️📹 |
| [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | `BSD-2-Clause` | Python | 18.1k | **Vendored** at [`examples/pipecat-quickstart/`](./examples/pipecat-quickstart/) - Open Source framework for voice agents, multimodal apps, and realtime AI. Maintained by Daily and the ... |
| [vocodedev/vocode-core](https://github.com/vocodedev/vocode-core) | `MIT` | Python | 3.8k | 🤖 Build voice-based LLM agents. Modular + open source. |
<!-- collection:start -->
## Collected Resources

32 resources from the source collection, 9 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Complete voice-agent platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [livekit/agents](https://github.com/livekit/agents) | WebRTC, SIP, Twilio and Telnyx trunks through LiveKit SIP. | `Apache-2.0` | 16.0k | [`vendored/agents`](vendored/agents/) | **In this repo** |
| [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | Daily, WebRTC, Twilio, Telnyx, Plivo, and SIP-based transports. | `BSD-2-Clause` | 18.2k | [`vendored/pipecat`](vendored/pipecat/) | **In this repo** |
| [TEN-framework/ten-framework](https://github.com/TEN-framework/ten-framework) | WebRTC and WebSocket, with telephony extensions. | `Apache-2.0 + extra conditions` | 11.3k | - | Link only (licence) |
| [vocodedev/vocode-core](https://github.com/vocodedev/vocode-core) | Twilio and Vonage historically; SIP through custom adapters. | `MIT` | 3.8k | [`vendored/vocode-core`](vendored/vocode-core/) | **In this repo** |
| [bolna-ai/bolna](https://github.com/bolna-ai/bolna) | Twilio, Plivo, and Exotel-oriented telephony. | `MIT` | 866 | [`vendored/bolna`](vendored/bolna/) | **In this repo** |
| [dograh-hq/dograh](https://github.com/dograh-hq/dograh) | SIP and telephony integrations with a visual builder. | `BSD-2-Clause` | 6.5k | [`vendored/dograh`](vendored/dograh/) | **In this repo** |
| [rasonyang/ai-native-callcenter](https://github.com/rasonyang/ai-native-callcenter) | FreeSWITCH with your own SIP trunk. Inbound, outbound, transfer, and human takeover. | `Apache-2.0` | 1.0k | [`vendored/ai-native-callcenter`](vendored/ai-native-callcenter/) | **In this repo** |
| [ictinnovations/asterisk-ai-voice-agent](https://github.com/ictinnovations/asterisk-ai-voice-agent) | Asterisk AudioSocket; companion FreeSWITCH ESL support. | `MIT` | 35 | [`vendored/asterisk-ai-voice-agent`](vendored/asterisk-ai-voice-agent/) | **In this repo** |
| [3cx/agentic-call-control](https://github.com/3cx/agentic-call-control) | Official 3CX CallControl API and SDK. Agents join calls, stream audio, transfer, and hang up. | `No licence file` | 12 | - | Link only (licence) |
| [jambonz/jambonz-api-server](https://github.com/jambonz/jambonz-api-server) | Carrier-grade SIP, WebRTC, Twilio-style verbs, and programmable voice applications. | `MIT` | 24 | [`vendored/jambonz-api-server`](vendored/jambonz-api-server/) | **In this repo** |
| [signalwire/freeswitch](https://github.com/signalwire/freeswitch) | SIP, WebRTC, TDM gateways, IVR, conferencing, recording, and call routing. | `MPL-1.1` | 5.4k | - | Link only (licence) |
| [asterisk/asterisk](https://github.com/asterisk/asterisk) | SIP, ISDN, WebRTC, queues, IVR, recording, and conferencing. | `GPL-2.0` | 3.8k | - | Link only (licence) |

### Contact-center and telephony infrastructure

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [fusionpbx/fusionpbx](https://github.com/fusionpbx/fusionpbx) | Multi-tenant FreeSWITCH PBX with SIP trunks, queues, IVR, voicemail, and call recording. | `No licence file` | 1.1k | - | Link only (licence) |
| [vicidial/vicidial](https://github.com/vicidial/vicidial) | Predictive dialer, inbound queues, SIP, Asterisk, call recording, and agent screens. | `No licence file` | 1 | - | Link only (licence) |
| [kamailio/kamailio](https://github.com/kamailio/kamailio) | SIP proxy, registrar, load balancer, and routing engine. | `GPL-2.0` | 3.0k | - | Link only (licence) |
| [sipwise/rtpengine](https://github.com/sipwise/rtpengine) | RTP media relay, transcoding, recording, and WebRTC-to-SIP bridging. | `GPL-3.0` | 1.0k | - | Link only (licence) |
| [loreste/siprec](https://github.com/loreste/siprec) | RFC 7865/7866 SIPREC recording from SBCs and PBXs. | `GPL-3.0` | 36 | - | Link only (licence) |
| [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | Omnichannel support inbox: web chat, email, WhatsApp, and voice through integrations. | `MIT` | 41.9k | [`vendored/chatwoot`](vendored/chatwoot/) | **In this repo** |

### Commercial platforms and APIs

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [Twilio](https://www.twilio.com/voice) | Global SIP, phone numbers, Elastic SIP Trunking, Media Streams, ConversationRelay, and AI Assistants. | - | - | - | Hosted service or external site |
| [Telnyx](https://telnyx.com/products/voice-ai) | SIP trunks, numbers, WebRTC, call control, and AI assistants. | - | - | - | Hosted service or external site |
| [Exotel](https://exotel.com/) | India-focused cloud telephony, IVR, virtual numbers, outbound campaigns, and call recording. | - | - | - | Hosted service or external site |
| [Vapi](https://vapi.ai/) | Twilio, Telnyx, Vonage, and SIP-based BYO telephony. | - | - | - | Hosted service or external site |
| [Retell AI](https://www.retellai.com/) | Twilio, Telnyx, and SIP trunking; inbound and outbound campaigns. | - | - | - | Hosted service or external site |
| [Bland AI](https://www.bland.ai/) | Managed inbound and outbound phone calling at scale. | - | - | - | Hosted service or external site |
| [ElevenLabs Agents](https://elevenlabs.io/agents) | Telephony through Twilio, SIP, and WebRTC partners. | - | - | - | Hosted service or external site |
| [Deepgram](https://deepgram.com/) | Speech APIs plus Voice Agent API; telephony through Twilio and SIP partners. | - | - | - | Hosted service or external site |
| [Cartesia](https://cartesia.ai/) | TTS and STT APIs used through LiveKit, Pipecat, Twilio, and custom WebSocket pipelines. | - | - | - | Hosted service or external site |
| [AssemblyAI](https://www.assemblyai.com/) | Streaming and batch speech APIs; telephony audio through partner integrations. | - | - | - | Hosted service or external site |
| [LiveKit Cloud](https://livekit.io/cloud) | Managed WebRTC, SIP, recording, and agent deployment. | - | - | - | Hosted service or external site |
| [Pipecat Cloud](https://www.pipecat.ai/cloud) | Managed deployment for Pipecat agents with WebRTC and telephony transports. | - | - | - | Hosted service or external site |
| [OpenAI Realtime API](https://platform.openai.com/docs/guides/realtime) | WebRTC and WebSocket; telephony through Twilio, LiveKit, Pipecat, and SIP partners. | - | - | - | Hosted service or external site |
| [Gemini Live API](https://ai.google.dev/gemini-api/docs/live) | WebSocket and WebRTC; telephony through partner media servers. | - | - | - | Hosted service or external site |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
