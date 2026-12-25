# Speech Models (ASR, TTS, S2S)

> **Domain**: AI, Voice & Chatbots · **Path**: `ai-and-agents/speech-models/` · **Tags**: `asr`, `tts`, `vad`, `diarization`, `indic`

Speech recognition, synthesis and speech-to-speech, including Indian languages.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Fast Whisper on your own GPU | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) ([local](vendored/faster-whisper/)) | CTranslate2 |
| CPU or edge ASR | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) ([local](vendored/whisper.cpp/)) | Quantized C/C++ |
| Indian languages | [AI4Bharat/IndicConformerASR](https://github.com/AI4Bharat/IndicConformerASR) ([local](vendored/IndicConformerASR/)) | 22 official languages |
| Turn detection | [snakers4/silero-vad](https://github.com/snakers4/silero-vad) ([local](vendored/silero-vad/)) | Small and fast |
| Lightweight English TTS | [hexgrad/kokoro](https://github.com/hexgrad/kokoro) ([local](vendored/kokoro/)) | 82M parameters |

## How It Works

```mermaid
graph LR
  Mic --> VAD --> ASR --> LLM --> TTS --> Speaker
  VAD -->|barge-in| TTS
```

## Dependencies & Prerequisites

- Model weights are downloaded separately and can have their own licence
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls ai-and-agents/speech-models/vendored
cat ai-and-agents/speech-models/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

18 resources from the source collection, 13 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Speech recognition and Indian-language ASR

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [openai/whisper](https://github.com/openai/whisper) | Multilingual batch ASR, roughly 99 languages. | `MIT` | 115.5k | [`vendored/whisper`](vendored/whisper/) | **In this repo** |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | CTranslate2 implementation of Whisper. | `MIT` | 27.8k | [`vendored/faster-whisper`](vendored/faster-whisper/) | **In this repo** |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | C/C++ Whisper inference for CPU, Apple Silicon, and edge devices. | `MIT` | 56.4k | [`vendored/whisper.cpp`](vendored/whisper.cpp/) | **In this repo** |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | Whisper with word timestamps and speaker diarization. | `BSD-2-Clause` | 27.1k | [`vendored/whisperX`](vendored/whisperX/) | **In this repo** |
| [alphacep/vosk-api](https://github.com/alphacep/vosk-api) | Offline streaming ASR with many language models. | `Apache-2.0` | 15.3k | [`vendored/vosk-api`](vendored/vosk-api/) | **In this repo** |
| [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | Offline ASR, TTS, VAD, speaker ID, and diarization across platforms. | `Apache-2.0` | 16.9k | [`vendored/sherpa-onnx`](vendored/sherpa-onnx/) | **In this repo** |
| [snakers4/silero-vad](https://github.com/snakers4/silero-vad) | Voice activity detection. | `MIT` | 11.0k | [`vendored/silero-vad`](vendored/silero-vad/) | **In this repo** |
| [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) | Speaker diarization and segmentation. | `MIT` | 10.9k | [`vendored/pyannote-audio`](vendored/pyannote-audio/) | **In this repo** |
| [AI4Bharat/IndicConformerASR](https://github.com/AI4Bharat/IndicConformerASR) | ASR for all 22 official Indian languages. | `MIT` | 113 | [`vendored/IndicConformerASR`](vendored/IndicConformerASR/) | **In this repo** |
| [SraVaani](https://vaani.iisc.ac.in/models/sravaani) | ASR covering 65+ Indian languages and dialects. | - | - | - | Hosted service or external site |
| [IndicWhisper](https://ai4bharat.iitm.ac.in/areas/model/ASR/IndicWhisper/) | Whisper fine-tuned for Indian languages. | - | - | - | Hosted service or external site |

### Speech synthesis and speech-to-speech

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | Primarily English, with additional language packs. Small, natural voices. | `Apache-2.0` | 11.0k | [`vendored/kokoro`](vendored/kokoro/) | **In this repo** |
| [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | Around 50 languages with many voices. | `GPL-3.0` | 6.7k | - | Link only (licence) |
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | Multilingual TTS and voice cloning. | `MPL-2.0` | 46.4k | - | Link only (licence) |
| [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | Multilingual speech generation, cloning, and emotion control. | `Fish Audio Community licence` | 34.3k | - | Link only (licence) |
| [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | About 10 languages and few-second voice cloning. | `Apache-2.0` | 15.5k | [`vendored/Qwen3-TTS`](vendored/Qwen3-TTS/) | **In this repo** |
| [kyutai-labs/moshi](https://github.com/kyutai-labs/moshi) | Full-duplex speech-to-speech, primarily English and French. | `Apache-2.0` | 11.8k | [`vendored/moshi`](vendored/moshi/) | **In this repo** |
| [huggingface/speech-to-speech](https://github.com/huggingface/speech-to-speech) | Composable local VAD, STT, LLM, and TTS pipeline. | `Apache-2.0` | 14.0k | [`vendored/speech-to-speech`](vendored/speech-to-speech/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
