# Qwen3-TTS VoiceDesign on CPU

Generate a WAV from a voice description using Qwen3-TTS 1.7B VoiceDesign.
The image uses CPU-only PyTorch. The first run downloads the model into a
Docker volume. Later runs reuse the cached weights. Allow several gigabytes
of disk space for the model and start with a short sentence. The CLI defaults
to bfloat16 to reduce RAM use. Use `--dtype float32` if your CPU needs it
and has enough RAM.

For GPU inference or an HTTP speech API, use the official
[vLLM-Omni](https://github.com/vllm-project/vllm-omni) images instead
(`vllm/vllm-omni` for CUDA, `vllm/vllm-omni-rocm` for ROCm), which serve
Qwen3-TTS VoiceDesign directly.

## Generate a voice

```sh
docker pull m11s/qwen-voice-design:0.1.1
mkdir -p voice-output
docker run --rm \
  --mount type=volume,source=qwen-voice-design-models,target=/cache/huggingface \
  --mount type=bind,source="$PWD/voice-output",target=/output \
  m11s/qwen-voice-design:0.1.1 \
  --language English \
  --description "A warm, conversational narrator with a relaxed pace and clear pronunciation." \
  --text "Welcome. This is a short sample of the designed voice." \
  --output narrator.wav
```

The WAV is saved to `voice-output/narrator.wav`. To clone this voice with a
Qwen3-TTS Base model, use the WAV as reference audio and the exact `--text` as
its reference transcript.

## Build from source

From the repository root, run
`docker build -t qwen-voice-design:cpu qwen-voice-design`. Use that tag in place
of `m11s/qwen-voice-design:0.1.1` in the example.
