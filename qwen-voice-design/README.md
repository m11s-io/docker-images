# Qwen3-TTS VoiceDesign on CPU

Generate a WAV from a voice description using Qwen3-TTS 1.7B VoiceDesign.
The image uses CPU-only PyTorch. The first run downloads the model into a
Docker volume. Later runs reuse the cached weights. Allow several gigabytes
of disk space for the model and start with a short sentence. The CLI defaults
to bfloat16 to reduce RAM use. Use `--dtype float32` if your CPU needs it
and has enough RAM.

From the repository root:

```sh
docker build -t qwen-voice-design:cpu qwen-voice-design
mkdir -p voice-output
docker run --rm \
  --mount type=volume,source=qwen-voice-design-models,target=/cache/huggingface \
  --mount type=bind,source="$PWD/voice-output",target=/output \
  qwen-voice-design:cpu \
  --language English \
  --description "A warm, slightly husky narrator with a relaxed pace." \
  --text "I found three oat milk options for you." \
  --output narrator.wav
```

The WAV is saved to `voice-output/narrator.wav`. To register it with a
Qwen3-TTS Base predictor, use the exact `--text` as its reference transcript.
