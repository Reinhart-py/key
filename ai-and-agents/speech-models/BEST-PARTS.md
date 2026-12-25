# Best Parts: Speech Models (ASR, TTS, S2S)

What to reuse from each project, found by reading its code. 16 projects: 7 reuse as is, 5 adapt, 3 reference only, 1 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Transcribe audio files in Python | **SYSTRAN/faster-whisper** [`faster_whisper/transcribe.py:110`](../../ai-and-agents/speech-models/vendored/faster-whisper/faster_whisper/transcribe.py#L110) | Same Whisper loop with built-in silence skipping and batching. | Use ggml-org/whisper.cpp when you cannot ship Python. |
| Transcript with speaker names and word times | **m-bain/whisperX** [`whisperx/diarize.py:196`](../../ai-and-agents/speech-models/vendored/whisperX/whisperx/diarize.py#L196) | Joins transcription, word alignment and speaker labels. | Use pyannote/pyannote-audio when you need only who spoke when. |
| Detect when a person starts and stops talking | **snakers4/silero-vad** [`src/silero_vad/utils_vad.py:421`](../../ai-and-agents/speech-models/vendored/silero-vad/src/silero_vad/utils_vad.py#L421) | Small model with both file and live modes. | Use k2-fsa/sherpa-onnx when you need it outside Python. |
| Live offline speech-to-text on a small device | **alphacep/vosk-api** [`src/recognizer.cc:368`](../../ai-and-agents/speech-models/vendored/vosk-api/src/recognizer.cc#L368) | True streaming, end-of-speech signal and phrase lists. | Use k2-fsa/sherpa-onnx for newer models or a desktop app with a microphone. |
| Read LLM answers aloud as they arrive | **hexgrad/kokoro** [`kokoro.js/src/splitter.js:109`](../../ai-and-agents/speech-models/vendored/kokoro/kokoro.js/src/splitter.js#L109) | The splitter turns streamed text into full sentences and has no dependencies. | Use QwenLM/Qwen3-TTS when you need a cloned voice. |
| Clone a voice from a short recording | **QwenLM/Qwen3-TTS** [`qwen_tts/inference/qwen3_tts_model.py:356`](../../ai-and-agents/speech-models/vendored/Qwen3-TTS/qwen_tts/inference/qwen3_tts_model.py#L356) | Lets you prepare a voice once and reuse it for many lines. | Use hexgrad/kokoro when a preset voice is enough and there is no GPU. |
| Voice assistant the user can interrupt | **huggingface/speech-to-speech** [`src/speech_to_speech/baseHandler.py:31`](../../ai-and-agents/speech-models/vendored/speech-to-speech/src/speech_to_speech/baseHandler.py#L31) | Separate stages, so you can change the speech or language model. | Use kyutai-labs/moshi when one model should listen and talk at once. |

## Every project

### alphacep/vosk-api

**Reuse as is** · `Apache-2.0` · [local copy](../../ai-and-agents/speech-models/vendored/vosk-api/) · [upstream](https://github.com/alphacep/vosk-api)

Offline streaming speech recognition built on Kaldi, with small models and a simple feed-audio, get-text interface for many languages.

- **Streaming recogniser**: [`src/recognizer.cc:368`](../../ai-and-agents/speech-models/vendored/vosk-api/src/recognizer.cc#L368) `Recognizer::AcceptWaveform`. Feeds audio in small steps and says when the speaker has finished, so partial and final text come from one loop.
- **Phrase list at run time**: [`src/recognizer.cc:322`](../../ai-and-agents/speech-models/vendored/vosk-api/src/recognizer.cc#L322) `Recognizer::UpdateGrammarFst`. Turns a JSON list of phrases into a small language graph, so only those phrases are recognised.
- **Python wrapper**: [`python/vosk/__init__.py:150`](../../ai-and-agents/speech-models/vendored/vosk-api/python/vosk/__init__.py#L150) `KaldiRecognizer`. Thin class over the C library, with partial results, word times and SRT output.
- **Batch file transcriber**: [`python/vosk/transcriber/transcriber.py:18`](../../ai-and-agents/speech-models/vendored/vosk-api/python/vosk/transcriber/transcriber.py#L18) `Transcriber`. Decodes any media file through ffmpeg and writes text, SRT or JSON using worker threads.
- Use it to: live offline speech-to-text; recognise only a list of phrases; subtitles on a low-power device; speaker fingerprint while transcribing
- Copy with it: `src/recognizer.h`; `src/model.cc`; `src/vosk_api.h`; `src/vosk_api.cc`
- Needs: Prebuilt vosk package, or Kaldi, OpenFST and OpenBLAS to build; A Vosk model for each language; ffmpeg for the transcriber; srt, requests, tqdm and cffi in Python
- Change: Use the published package and copy only the wrapper pattern. Ship the model yourself instead of letting Model download it.
- Watch out: Phrase lists work only with models that have lookahead graphs, and unknown words are dropped with just a warning. Python model download has no checksum or timeout. Go constructors return no error even when the C pointer is null. File names with a quote break the ffmpeg command.

### hexgrad/kokoro

**Reuse as is** · `Apache-2.0` · [local copy](../../ai-and-agents/speech-models/vendored/kokoro/) · [upstream](https://github.com/hexgrad/kokoro)

82M-parameter TTS. The Python pipeline turns text into phonemes with misaki or espeak, chunks to the 510-phoneme limit and returns 24 kHz audio. kokoro.js does the same in browsers and Node with ONNX.

- **Streaming sentence splitter**: [`kokoro.js/src/splitter.js:109`](../../ai-and-agents/speech-models/vendored/kokoro/kokoro.js/src/splitter.js#L109) `TextSplitterStream`. Push LLM tokens in, await whole sentences out. No dependencies. Handles abbreviations, initials, decimals, URLs, numbered lists, nested quotes and brackets, and waits for more text when a full stop is last in the buffer.
- **English chunking**: [`kokoro/pipeline.py:205`](../../ai-and-agents/speech-models/vendored/kokoro/kokoro/pipeline.py#L205) `en_tokenize`. Breaks at the last sentence end that fits, then at semicolons, then at commas, and keeps the closing quote with its sentence.
- **Word timings from durations**: [`kokoro/pipeline.py:295`](../../ai-and-agents/speech-models/vendored/kokoro/kokoro/pipeline.py#L295) `join_timestamps`. Turns the model's predicted durations into start and end seconds per word, splitting each space between its neighbours. Useful for captions.
- **Text normaliser for speech**: [`kokoro.js/src/phonemize.js:174`](../../ai-and-agents/speech-models/vendored/kokoro/kokoro.js/src/phonemize.js#L174) `phonemize`. Reads out years, clock times, money, decimals and titles before calling espeak, and keeps punctuation for intonation.
- Use it to: text to speech that runs on CPU; read long English text aloud; text to speech in the browser; split streaming LLM text into sentences; word timings from text to speech
- Copy with it: `kokoro/model.py`; `kokoro/modules.py`; `kokoro/istftnet.py`; `kokoro/custom_stft.py`; `kokoro/pipeline.py`; `kokoro.js/src/kokoro.js`; `kokoro.js/src/voices.js`
- Needs: torch; transformers; misaki; huggingface_hub; espeak-ng; @huggingface/transformers and phonemizer for JavaScript
- Change: splitter.js can be copied alone. Otherwise install kokoro or kokoro-js. For languages other than English, split text into short sentences yourself before calling the pipeline.
- Watch out: Outside English, chunking splits only on . ! ?, so Hindi danda or Chinese and Japanese full stops are not seen, and one long sentence is cut at 510 phonemes with only a warning. The JavaScript version is English only and also truncates long sentences. The splitter has no length limit: an unclosed quote or bracket holds text back until flush. Without espeak, unknown English words are skipped.

### m-bain/whisperX

**Reuse as is** · `BSD-2-Clause` · [local copy](../../ai-and-agents/speech-models/vendored/whisperX/) · [upstream](https://github.com/m-bain/whisperX)

Pipeline of VAD, batched faster-whisper, CTC forced alignment with a wav2vec2 model per language, then pyannote speaker labels merged onto words.

- **Forced aligner**: [`whisperx/alignment.py:152`](../../ai-and-agents/speech-models/vendored/whisperX/whisperx/alignment.py#L152) `align`. Aligns known text to audio. Characters missing from the model alphabet (digits, symbols) get a wildcard column instead of being dropped, segments too short for wav2vec2 are padded, unaligned words get interpolated times, and a failed segment keeps its original times.
- **Merge speakers onto words**: [`whisperx/diarize.py:196`](../../ai-and-agents/speech-models/vendored/whisperX/whisperx/diarize.py#L196) `assign_word_speakers`. Gives each segment and word the speaker with the most total overlap, not the first match; fill_nearest covers words that fall in a gap.
- **VAD with smart maximum length**: [`whisperx/vads/pyannote.py:51`](../../ai-and-agents/speech-models/vendored/whisperX/whisperx/vads/pyannote.py#L51) `Binarize`. When speech runs past max_duration it cuts at the lowest speech score in the second half of the region, so chunks rarely split a word.
- Use it to: accurate word timestamps for a transcript; label who said each word; align existing text to audio; split long speech at the quietest point; transcript with speakers from a meeting recording
- Copy with it: `whisperx/audio.py`; `whisperx/utils.py`; `whisperx/schema.py`; `whisperx/log_utils.py`; `whisperx/alignment.py`; `whisperx/diarize.py`
- Needs: torch 2.8; torchaudio 2.8; transformers; faster-whisper; pyannote-audio 4; pandas; nltk punkt_tab data; numba (optional, speeds up alignment); Hugging Face token for the diarization model
- Change: Install from pip. alignment.py works alone: pass segments with start, end and text plus audio from any recogniser. diarize.assign_word_speakers only needs a dataframe with start, end and speaker.
- Watch out: Pins torch 2.8 tightly, which clashes with newer pyannote releases. Alignment runs one segment at a time (a TODO in the code). Japanese and Chinese are the only languages treated as having no spaces, so Thai or Lao words will not split. nltk data is downloaded at run time on first use.
- README says otherwise: The docstring of assign_word_speakers claims an O(log n) interval tree; the code binary searches the end only and then scans every earlier interval. The 70x realtime claim was not checked.

### openai/whisper

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/speech-models/vendored/whisper/) · [upstream](https://github.com/openai/whisper)

Reference PyTorch Whisper. transcribe() slides a 30 second window over the mel spectrogram, decodes it with a list of temperatures, moves the window to the last predicted timestamp and optionally aligns words with dynamic time warping over cross-attention weights.

- **Long-audio transcription loop**: [`whisper/transcribe.py:38`](../../ai-and-agents/speech-models/vendored/whisper/whisper/transcribe.py#L38) `transcribe`. Re-decodes at a higher temperature when output is too repetitive (compression ratio) or unlikely (average log probability), except when the window is judged silent. Seeks to the last complete timestamp so words cut at 30s are re-read, and can drop anomalous segments surrounded by silence (hallucination_silence_threshold).
- **Word timestamps without a second model**: [`whisper/timing.py:163`](../../ai-and-agents/speech-models/vendored/whisper/whisper/timing.py#L163) `find_alignment`. Hooks cross-attention, keeps only the known alignment heads, normalises, median filters and runs DTW. Returns empty for end-token-only text, which otherwise crashes on float indexes.
- **Timestamp grammar for decoding**: [`whisper/decoding.py:441`](../../ai-and-agents/speech-models/vendored/whisper/whisper/decoding.py#L441) `ApplyTimestampRules`. Masks logits so timestamps come in pairs, never go backwards and never give a zero-length segment, which prevents an endless seek loop.
- **Subtitle line splitter**: [`whisper/utils.py:119`](../../ai-and-agents/speech-models/vendored/whisper/whisper/utils.py#L119) `SubtitlesWriter`. Turns word timings into cues with line width, line count or words-per-line limits; WriteSRT, WriteVTT and WriteTSV sit on top of it.
- Use it to: transcribe audio to text in Python; word timestamps from Whisper; write SRT or VTT subtitles from a transcript; skip hallucinated text in silence; normalise English text before scoring WER
- Copy with it: `whisper/audio.py`; `whisper/decoding.py`; `whisper/model.py`; `whisper/tokenizer.py`; `whisper/timing.py`; `whisper/utils.py`; `whisper/normalizers`
- Needs: torch; numpy; numba; tiktoken; tqdm; ffmpeg command on PATH
- Change: Install openai-whisper from pip instead of copying; the local folder lacks the mel filter and tokenizer files. Set hallucination_silence_threshold together with word_timestamps=True. For English only you can lift the normalizers folder alone to clean text before WER scoring.
- Watch out: load_audio reads the whole decoded file into memory through ffmpeg. Window by window only: no batching and no live streaming. If every temperature fails, the last attempt is kept, not the best one. Long words at pauses are shortened by rules the authors call a hack. Model downloads have a checksum but no timeout or resume.

### pyannote/pyannote-audio

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/speech-models/vendored/pyannote-audio/) · [upstream](https://github.com/pyannote/pyannote-audio)

PyTorch diarization toolkit. A segmentation model runs over overlapping windows, speaker embeddings are taken per window and speaker, clustered with VBx, and stitched back into one timeline.

- **Diarization pipeline**: [`src/pyannote/audio/pipelines/speaker_diarization.py:128`](../../ai-and-agents/speech-models/vendored/pyannote-audio/src/pyannote/audio/pipelines/speaker_diarization.py#L128) `SpeakerDiarization`. Returns normal output with overlaps, an exclusive version with one speaker at a time (easier to join with a transcript) and one embedding per speaker. Uses clean speech for embeddings when long enough, handles silence-only files and speaker count limits.
- **Clustering with speaker limits**: [`src/pyannote/audio/pipelines/clustering.py:551`](../../ai-and-agents/speech-models/vendored/pyannote-audio/src/pyannote/audio/pipelines/clustering.py#L551) `VBxClustering`. Starts from hierarchical clustering, refines with VBx, falls back to K-means only when the count breaks your min or max, and stops two speakers in one window from getting the same label.
- **Overlap-add of window scores**: [`src/pyannote/audio/core/inference.py:493`](../../ai-and-agents/speech-models/vendored/pyannote-audio/src/pyannote/audio/core/inference.py#L493) `aggregate`. Merges any sliding-window model output with optional Hamming weights, warm-up trimming and missing values.
- **Hysteresis thresholding**: [`src/pyannote/audio/utils/signal.py:204`](../../ai-and-agents/speech-models/vendored/pyannote-audio/src/pyannote/audio/utils/signal.py#L204) `Binarize`. Converts scores to regions with separate on and off thresholds, padding, gap filling and minimum length.
- Use it to: find who spoke when in a recording; speaker diarization in Python; count speakers in a meeting; speaker embeddings per person; merge overlapping window predictions
- Copy with it: `src/pyannote/audio/core`; `src/pyannote/audio/pipelines`; `src/pyannote/audio/utils`; `src/pyannote/audio/models`
- Needs: torch 2.11+; torchaudio; torchcodec; lightning; pyannote-core; pyannote-metrics; pyannote-pipeline; opentelemetry; Hugging Face token and accepted model terms; Python 3.11+
- Change: Use as a package. Set PYANNOTE_METRICS_ENABLED=0 before importing. Use exclusive_speaker_diarization when attaching speakers to words. Pass num_speakers when you know it, and raise the segmentation and embedding batch sizes on GPU (both default to 1).
- Watch out: Telemetry is on by default (config.yaml has metrics_enabled: true) and sends model origin, file duration and speaker counts to otel.pyannote.ai. Heavy dependency list. aggregate overwrites NaN values in the array you pass. Works on whole files, not live audio. Pretrained weights are gated on Hugging Face under their own terms.
- README says otherwise: The README calls telemetry optional but does not say it is already on; the shipped config enables it.

### snakers4/silero-vad

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/speech-models/vendored/silero-vad/) · [upstream](https://github.com/snakers4/silero-vad)

Small ONNX or TorchScript speech detector plus the state machine that turns per-frame probabilities (512 samples at 16 kHz) into start and end times, for files and live streams.

- **Probabilities to speech segments**: [`src/silero_vad/utils_vad.py:421`](../../ai-and-agents/speech-models/vendored/silero-vad/src/silero_vad/utils_vad.py#L421) `get_speech_timestamps_from_probs`. Works with any VAD's frame scores. Two thresholds stop flicker, short pauses are tolerated, over-long speech is cut at its longest pause, and padding is shared when two segments nearly touch.
- **Live start and end events**: [`src/silero_vad/utils_vad.py:594`](../../ai-and-agents/speech-models/vendored/silero-vad/src/silero_vad/utils_vad.py#L594) `VADIterator`. Feed one frame at a time and get start or end events; the start padding never reaches back into the previous segment.
- **ONNX call with rolling context**: [`src/silero_vad/utils_vad.py:62`](../../ai-and-agents/speech-models/vendored/silero-vad/src/silero_vad/utils_vad.py#L62) `OnnxWrapper`. The model needs the last 64 samples (32 at 8 kHz) prepended to each frame as well as its recurrent state. Home-made ports often forget this and get poor scores.
- **Batched inference for servers**: [`src/silero_vad/sequence_vad.py:81`](../../ai-and-agents/speech-models/vendored/silero-vad/src/silero_vad/sequence_vad.py#L81) `SileroVADSequence`. Runs up to 512 frames in one ONNX call so Python threads are not blocked per frame.
- Use it to: detect when someone is speaking; split audio on silence; detect end of turn in a live voice app; voice activity detection in Rust, C++, C# or Java; run VAD on many files in threads
- Copy with it: `src/silero_vad/utils_vad.py`; `src/silero_vad/model.py`; `src/silero_vad/sequence_vad.py`
- Needs: torch; onnxruntime (optional); torchaudio or torchcodec (only to read files)
- Change: pip install silero-vad. To avoid torch, copy sequence_vad.py and get_speech_timestamps_from_probs and drop the torch import. For other languages start from examples/rust-example, examples/cpp or examples/csharp, which keep the context samples. For live turns raise min_silence_duration_ms well above the 100 ms default.
- Watch out: Rates that are multiples of 16 kHz are reduced by taking every nth sample with no low-pass filter; resample properly first. Each live stream needs its own model object or state gets mixed. Importing model.py sets torch to one thread for the whole process. Only 8 and 16 kHz are supported and the sequence model is 16 kHz only.
- README says otherwise: sequence_vad.py says it is free of torch, but it imports utils_vad.py, which imports torch on its first line.

### SYSTRAN/faster-whisper

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/speech-models/vendored/faster-whisper/) · [upstream](https://github.com/SYSTRAN/faster-whisper)

Runs Whisper through CTranslate2 instead of PyTorch. Offers a sequential decoder close to OpenAI's and a batched pipeline that cuts audio at silences found by a bundled Silero VAD, decodes the chunks together and restores the original times.

- **Batched transcription**: [`faster_whisper/transcribe.py:110`](../../ai-and-agents/speech-models/vendored/faster-whisper/faster_whisper/transcribe.py#L110) `BatchedInferencePipeline`. Splits on speech, packs speech into chunks up to the model window, optionally picks a language per chunk (multilingual) and yields segments lazily with original timestamps.
- **Decode with quality fallback**: [`faster_whisper/transcribe.py:1437`](../../ai-and-agents/speech-models/vendored/faster-whisper/faster_whisper/transcribe.py#L1437) `generate_with_fallback`. Improves on OpenAI: when all temperatures fail it returns the most likely result among the non-repetitive ones instead of the last one. Also bounds prompt plus new tokens to the model length.
- **Time map after silence removal**: [`faster_whisper/vad.py:290`](../../ai-and-agents/speech-models/vendored/faster-whisper/faster_whisper/vad.py#L290) `SpeechTimestampsMap`. Keeps cumulative silence per chunk and bisects to convert a time in trimmed audio to the original; the is_end flag handles a word ending exactly on a chunk edge.
- **Audio decoder**: [`faster_whisper/audio.py:25`](../../ai-and-agents/speech-models/vendored/faster-whisper/faster_whisper/audio.py#L25) `decode_audio`. Uses PyAV, so no ffmpeg command is needed. Skips invalid frames, regroups frames, flushes the resampler, can return left and right channels separately (useful for two-party calls), and works around a resampler memory leak.
- Use it to: fast Whisper transcription on CPU or GPU; batch transcribe long audio; remove silence before speech to text; map trimmed audio times back to the original; decode any audio file to 16 kHz without ffmpeg installed
- Copy with it: `faster_whisper/vad.py`; `faster_whisper/audio.py`; `faster_whisper/utils.py`; `faster_whisper/tokenizer.py`; `faster_whisper/feature_extractor.py`
- Needs: ctranslate2 4.x; av; onnxruntime; tokenizers; huggingface_hub; tqdm
- Change: Install from pip. Segments come from a generator, so nothing runs until you iterate it. For VAD alone, copy vad.py plus the ONNX file and change get_assets_path.
- Watch out: The batched pipeline uses only the first temperature, turns off previous-text conditioning and hallucination skipping, so it has no quality retry. VAD defaults are tuned for transcription (2000 ms silence, 400 ms padding), too slow for live turn taking. collect_chunks raises if one speech chunk is longer than the window. The whole decoded file is held in memory.
- README says otherwise: The README calls the batched transcribe a drop-in replacement; the code ignores temperature fallback, condition_on_previous_text and hallucination_silence_threshold there. Speed claims were not checked.

### ggml-org/whisper.cpp

**Adapt** · `MIT` · [local copy](../../ai-and-agents/speech-models/vendored/whisper.cpp/) · [upstream](https://github.com/ggml-org/whisper.cpp)

C/C++ version of Whisper that runs on CPU and many GPU types with no Python. Includes silence removal, a small HTTP server and bindings.

- **Transcription loop with retries**: [`src/whisper.cpp:6974`](../../ai-and-agents/speech-models/vendored/whisper.cpp/src/whisper.cpp#L6974) `whisper_full_with_state`. Raises the temperature and decodes again when the text repeats itself or has low confidence.
- **Silence removal that keeps correct timestamps**: [`src/whisper.cpp:8139`](../../ai-and-agents/speech-models/vendored/whisper.cpp/src/whisper.cpp#L8139) `map_processed_to_original_time`. Audio is cut to speech only, then each time is mapped back to the original recording by binary search and interpolation.
- **Transcription HTTP server**: [`examples/server/server.cpp:1000`](../../ai-and-agents/speech-models/vendored/whisper.cpp/examples/server/server.cpp#L1000) `is_connection_closed`. Returns JSON, SRT, VTT or text, and stops work when the client disconnects.
- **Voice commands limited by a grammar**: [`examples/wchess/libwchess/WChess.cpp:41`](../../ai-and-agents/speech-models/vendored/whisper.cpp/examples/wchess/libwchess/WChess.cpp#L41) `WChess::run`. Only allowed phrases can be recognised, which is a good base for a fixed command list.
- Use it to: offline transcription without Python; speech-to-text inside a desktop or mobile app; small transcription HTTP server; voice commands from a fixed list
- Copy with it: `include/whisper.h`; `ggml`; `src/whisper-arch.h`
- Needs: CMake and a C++ compiler; ggml model file for Whisper; ggml Silero VAD model for silence removal
- Change: Fetch the core listed under missing, or link the published library. Keep one loaded context and one state per parallel job.
- Watch out: The server handles one request at a time, has no login and allows any web origin. whisper_full_parallel splits at fixed points, so words near a split can suffer. The Node addon example reloads the model on each call and exits the whole process on an unknown language.

### huggingface/speech-to-speech

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/speech-models/vendored/speech-to-speech/) · [upstream](https://github.com/huggingface/speech-to-speech)

Voice assistant pipeline that joins speech detection, speech-to-text, a language model and text-to-speech, with an OpenAI Realtime style server and a browser demo.

- **Pipeline stage base class**: [`src/speech_to_speech/baseHandler.py:31`](../../ai-and-agents/speech-models/vendored/speech-to-speech/src/speech_to_speech/baseHandler.py#L31) `BaseHandler`. Each stage is a thread with an input and output queue, clean shutdown, session reset and dropping of cancelled work.
- **Interrupt signal**: [`src/speech_to_speech/pipeline/cancel_scope.py:1`](../../ai-and-agents/speech-models/vendored/speech-to-speech/src/speech_to_speech/pipeline/cancel_scope.py#L1) `CancelScope`. A counter marks old replies as stale, so every stage can drop them without timing tricks.
- **Captions with fixed and changing text**: [`src/speech_to_speech/STT/smart_progressive_streaming.py:25`](../../ai-and-agents/speech-models/vendored/speech-to-speech/src/speech_to_speech/STT/smart_progressive_streaming.py#L25) `SmartProgressiveStreamingHandler`. Freezes finished sentences after 15 seconds and re-reads only the open part.
- **Daily time budget for live sessions**: [`demo/limiter.py:216`](../../ai-and-agents/speech-models/vendored/speech-to-speech/demo/limiter.py#L216) `heartbeat`. Reserves time in chunks, refunds unused time and closes sessions that went silent, using SQLite.
- Use it to: voice assistant from separate parts; let the user interrupt a talking bot; live captions that stop changing; daily free minutes for an AI demo
- Copy with it: `demo/worklets/audio-playback.js`; `src/speech_to_speech/pipeline/messages.py`; `src/speech_to_speech/pipeline/control.py`
- Needs: numpy; Model packages for the stages you choose; SQLite for the limiter
- Change: Copy CancelScope and a smaller BaseHandler; remove the message types you do not use. The caption class needs a model that returns sentence end times.
- Watch out: BaseHandler logs errors in process() and goes on, so a failed turn can be silent. CancelScope assumes one writer thread. The limiter uses a lock inside one process, so several server processes can miscount, and it falls back to a temporary folder when no data folder exists.

### k2-fsa/sherpa-onnx

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/speech-models/vendored/sherpa-onnx/) · [upstream](https://github.com/k2-fsa/sherpa-onnx)

One ONNX-based library for speech-to-text, text-to-speech, voice detection, speaker recognition and keywords, with bindings for many languages.

- **Microphone dictation app**: [`tauri-examples/non-streaming-speech-recognition-from-microphone/src-tauri/src/lib.rs:371`](../../ai-and-agents/speech-models/vendored/sherpa-onnx/tauri-examples/non-streaming-speech-recognition-from-microphone/src-tauri/src/lib.rs#L371) `run_recording`. Complete loop from microphone to resampling, speech detection, text, WAV and SRT export.
- **Boosting of names and keywords**: [`sherpa-onnx/csrc/context-graph.cc:70`](../../ai-and-agents/speech-models/vendored/sherpa-onnx/sherpa-onnx/csrc/context-graph.cc#L70) `ContextGraph::ForwardOneStep`. Aho-Corasick graph that raises scores for given phrases and takes the bonus back when a match fails.
- **Speech segment cutter**: [`sherpa-onnx/csrc/vad-stream-state.cc:117`](../../ai-and-agents/speech-models/vendored/sherpa-onnx/sherpa-onnx/csrc/vad-stream-state.cc#L117) `VadStreamState::ProcessLocked`. Keeps some audio before speech starts and gets stricter when a segment is too long, so it is split.
- **Speaker lookup**: [`sherpa-onnx/csrc/speaker-embedding-manager.cc:137`](../../ai-and-agents/speech-models/vendored/sherpa-onnx/sherpa-onnx/csrc/speaker-embedding-manager.cc#L137) `GetBestMatches`. Small in-memory list of voice fingerprints with add, remove, search and verify by cosine score.
- Use it to: offline dictation desktop app; speech features on phone or small board; wake word or keyword spotting; recognise a speaker by voice; one library for many speech models
- Copy with it: `tauri-examples/non-streaming-speech-recognition-from-microphone/src-tauri/src/model_registry.rs`
- Needs: sherpa-onnx library for your platform; onnxruntime; ONNX model files, each with its own licence
- Change: Use the prebuilt library and copy the Tauri recording loop. Change the fixed model name and type at the top of the file.
- Watch out: In the Tauri example the recogniser and voice detector are not put back after a microphone error, so recording needs an app restart. It keeps all audio in memory. The speaker list is not saved to disk. Some bad settings end the whole process.

### kyutai-labs/moshi

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/speech-models/vendored/moshi/) · [upstream](https://github.com/kyutai-labs/moshi)

Speech model that listens and talks at the same time, with its audio codec, a PyTorch server, an Apple MLX version and a web client.

- **Browser playback buffer**: [`client/src/audio-processor.ts:10`](../../ai-and-agents/speech-models/vendored/moshi/client/src/audio-processor.ts#L10) `MoshiProcessor`. Drops old audio when delay grows, waits a little longer after each gap, and fades at the edges to avoid clicks.
- **Streaming state for PyTorch modules**: [`moshi/moshi/modules/streaming.py:54`](../../ai-and-agents/speech-models/vendored/moshi/moshi/moshi/modules/streaming.py#L54) `StreamingModule`. One base class gives every layer a live state, with reset and pause for each item in a batch.
- **Streaming convolution**: [`moshi/moshi/modules/conv.py:172`](../../ai-and-agents/speech-models/vendored/moshi/moshi/moshi/modules/conv.py#L172) `StreamingConv1d`. Clear example of a layer that keeps the last samples, so chunked input continues smoothly.
- **WebSocket voice server**: [`moshi/moshi/server.py:40`](../../ai-and-agents/speech-models/vendored/moshi/moshi/moshi/server.py#L40) `ServerState`. Short example of Opus audio in, model step per frame, audio and text out.
- Use it to: play streamed speech in the browser without gaps; turn a PyTorch audio model into a live one; speech-to-speech model server
- Copy with it: `moshi/moshi/utils/compile.py`
- Needs: PyTorch and a CUDA GPU for the server; sphn for Opus; aiohttp; sentencepiece; Model weights, which have a separate CC-BY 4.0 licence
- Change: The playback processor can be taken alone: send Float32 frames at the AudioContext rate and remove the console logs. Buffer sizes assume 80 ms frames.
- Watch out: The Python server talks to one user at a time; others wait on a lock with no message. It runs the model inside the async loop, which blocks other requests, and has no login. StreamingConv1d needs input lengths that are a multiple of its stride.

### QwenLM/Qwen3-TTS

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/speech-models/vendored/Qwen3-TTS/) · [upstream](https://github.com/QwenLM/Qwen3-TTS)

Transformers-based TTS with three model types: base (voice cloning), custom voice (preset speakers) and voice design (described in words). Text goes in, speech codec codes are generated, and a decoder returns the full waveform.

- **Reusable voice prompt**: [`qwen_tts/inference/qwen3_tts_model.py:356`](../../ai-and-agents/speech-models/vendored/Qwen3-TTS/qwen_tts/inference/qwen3_tts_model.py#L356) `create_voice_clone_prompt`. Extracts reference codes and speaker embedding once so later calls skip that work. Supports embedding-only mode or reference-text mode, batches, and mixed sample rates.
- **Voice cloning call**: [`qwen_tts/inference/qwen3_tts_model.py:470`](../../ai-and-agents/speech-models/vendored/Qwen3-TTS/qwen_tts/inference/qwen3_tts_model.py#L470) `generate_voice_clone`. Prepends the reference codes before decoding and then cuts that part of the waveform off, so the new speech starts with the right acoustic context.
- **Decode long codes in chunks**: [`qwen_tts/core/tokenizer_12hz/modeling_qwen3_tts_tokenizer_v2.py:886`](../../ai-and-agents/speech-models/vendored/Qwen3-TTS/qwen_tts/core/tokenizer_12hz/modeling_qwen3_tts_tokenizer_v2.py#L886) `chunked_decode`. Decodes 300 frames at a time with 25 frames of left context that are trimmed afterwards. Limits memory and avoids clicks at joins.
- **Fine-tuning batch layout**: [`finetuning/dataset.py:33`](../../ai-and-agents/speech-models/vendored/Qwen3-TTS/finetuning/dataset.py#L33) `TTSDataset`. Shows exactly how text and codec channels, masks and labels line up, which is hard to guess from the model.
- Use it to: clone a voice from a short recording; text to speech in several languages; reuse one cloned voice for many lines; design a voice from a text description; fine-tune a TTS voice
- Copy with it: `qwen_tts/core`; `qwen_tts/inference`; `qwen_tts/__init__.py`
- Needs: transformers 4.57.3 (exact); accelerate 1.12.0 (exact); torch and torchaudio; librosa; soundfile; sox; onnxruntime; GPU recommended
- Change: Install as a package in its own environment because of the exact version pins. If users supply ref_audio strings, accept only uploaded files: the loader fetches any URL. Pass base64 with a data:audio prefix.
- Watch out: A stereo (array, rate) tuple crashes because the code assigns into a tuple. Raw base64 containing a slash is mistaken for a file path. URL loading has no timeout, size limit or host check. Fine-tuning needs reference clips of equal length in a batch. No tests, only example scripts. Add consent checks before cloning anyone's voice.
- README says otherwise: README advertises low-latency streaming generation. In this package the calls return complete waveforms, and the docstring says non_streaming_mode=False only simulates streaming text input.

### coqui-ai/TTS

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/coqui-ai/TTS)

Large text-to-speech toolkit with many models, including XTTS voice cloning, plus training code and a small demo server.

- **Streaming speech with smooth joins**: [`TTS/tts/models/xtts.py:611`](https://github.com/coqui-ai/TTS/blob/dbf1a08a0d4e47fdad6172e433eeb34bc6b13b4e/TTS/tts/models/xtts.py#L611) (upstream) `inference_stream`. Makes audio while tokens arrive and cross-fades each chunk with the end of the last one.
- **Text splitting by language**: [`TTS/tts/layers/xtts/tokenizer.py:35`](https://github.com/coqui-ai/TTS/blob/dbf1a08a0d4e47fdad6172e433eeb34bc6b13b4e/TTS/tts/layers/xtts/tokenizer.py#L35) (upstream) `split_sentence`. Packs whole sentences up to a limit and wraps only sentences that are too long.
- Use it to: stream cloned speech in chunks; split long text for text-to-speech
- Needs: PyTorch; transformers; spaCy; XTTS model files, which have their own licence
- Change: MPL-2.0: use it as an installed package and keep changes to its files public. Do not paste its code into your own files.
- Watch out: Streaming decodes all earlier audio again for every chunk, so long sentences get slower. The demo server handles one request at a time. Check the model licence before commercial use.

### fishaudio/fish-speech

**Reference only** · `Fish Audio Community licence` · link only · [upstream](https://github.com/fishaudio/fish-speech)

Text-to-speech with voice cloning and several speakers, with an inference engine and an API server.

- **Long script splitting**: [`fish_speech/models/text2semantic/fish_omni/chunking.py:146`](https://github.com/fishaudio/fish-speech/blob/0f8a12e8a651062fdee9c33a894bdccd3a8513f1/fish_speech/models/text2semantic/fish_omni/chunking.py#L146) (upstream) `split_drama3_text`. Cuts by sentence, then clause, then space, keeps tags whole and limits speakers in each chunk.
- **Saved voice store**: [`fish_speech/inference_engine/reference_loader.py:99`](https://github.com/fishaudio/fish-speech/blob/0f8a12e8a651062fdee9c33a894bdccd3a8513f1/fish_speech/inference_engine/reference_loader.py#L99) (upstream) `load_by_hash`. Caches encoded voice samples by audio hash but always takes the transcript from the current request.
- Use it to: split long multi-speaker scripts for speech; store and reuse cloned voices
- Needs: PyTorch and a GPU; torchaudio; Fish Audio model files
- Change: The Fish Audio licence limits use, so do not copy code. Read the licence first, then run it as a separate service or write the idea yourself.
- Watch out: Voice caches have no size limit. Loading an unknown voice ID creates an empty folder. Get consent before cloning a voice.

### OHF-Voice/piper1-gpl

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/OHF-Voice/piper1-gpl)

Small offline text-to-speech engine with many voices, a Python package, a C++ library and an HTTP server.

- **Splitting a voice model for streaming**: [`src/piper_tts/split_voice_for_streaming.py:55`](https://github.com/OHF-Voice/piper1-gpl/blob/ec21f8e6c97e10f9af46dbe707544554bae7e618/src/piper_tts/split_voice_for_streaming.py#L55) (upstream) `split_model`. Cuts one ONNX voice into two parts so the decoder can run in chunks and audio starts sooner.
- **Text-to-speech HTTP server**: [`src/piper_tts/http_server.py:304`](https://github.com/OHF-Voice/piper1-gpl/blob/ec21f8e6c97e10f9af46dbe707544554bae7e618/src/piper_tts/http_server.py#L304) (upstream) `app_synthesize`. Clear settings order: request first, then command line, then the voice file, with voice list and download routes.
- Use it to: offline text-to-speech on a small device; start audio before a sentence is finished
- Needs: piper-tts package; onnxruntime; Voice model and its JSON file; onnx for the split tool
- Change: GPL-3.0: do not copy code into a closed product. Run it as a separate program or server and send it text over HTTP.
- Watch out: Each voice has its own licence, so check it. The server's download route lets callers fetch voices, and I saw no login in the routes read, so keep it on a private network.

### AI4Bharat/IndicConformerASR

**Skip** · `MIT` · [local copy](../../ai-and-agents/speech-models/vendored/IndicConformerASR/) · [upstream](https://github.com/AI4Bharat/IndicConformerASR)

A README with download links: one 600M multilingual NeMo checkpoint and 22 single-language checkpoints. There is no code, here or upstream.

- Use it to: speech to text for Indian languages; Hindi speech recognition model
- Needs: AI4Bharat's NeMo fork, branch nemo-v2
- Change: Use it only as a list of model links. Running the .nemo files needs the AI4Bharat NeMo fork it names.
- Watch out: Nothing to copy: upstream holds only LICENSE and README.md. Checkpoints are hosted on an object store that was not checked, and the models depend on a fork rather than standard NeMo.
- README says otherwise: The README describes models for 22 languages; the repository has no inference code to confirm how they are loaded.

---
[← Speech Models (ASR, TTS, S2S)](./README.md) · [All best parts](../../BEST-PARTS.md)
