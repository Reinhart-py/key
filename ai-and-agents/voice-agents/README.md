# Real-Time Voice Agents

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/voice-agents/` · **Tags**: `voice-agents`, `livekit`, `pipecat`, `vocode`, `webrtc`, `stt`, `tts`, `turn-detection`

Real-time WebRTC/telephony voice agent examples from LiveKit Agents and Pipecat, plus Vocode and Rasa integration notes.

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

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
