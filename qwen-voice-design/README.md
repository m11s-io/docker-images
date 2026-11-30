# Qwen3-TTS VoiceDesign on CPU

Generate a WAV from a voice description using Qwen3-TTS 1.7B VoiceDesign.
The image uses CPU-only PyTorch. The first run downloads the model into a
Docker volume. Later runs reuse the cached weights. Allow several gigabytes
of disk space for the model and start with a short sentence. The CLI defaults
to bfloat16 to reduce RAM use. Use `--dtype float32` if your CPU needs it
and has enough RAM.

## Generate a catalog narrator

```sh
docker pull m11s/qwen-voice-design:0.1.1
mkdir -p voice-output
docker run --rm \
  --mount type=volume,source=qwen-voice-design-models,target=/cache/huggingface \
  --mount type=bind,source="$PWD/voice-output",target=/output \
  m11s/qwen-voice-design:0.1.1 \
  --language English \
  --description "A warm, conversational shop assistant with a relaxed pace. Pronounce brand names, quantities, and prices clearly. Pause briefly between options." \
  --text "I found three oat milk options. The cheapest is two euros for one liter." \
  --output narrator.wav
```

The WAV is saved to `voice-output/narrator.wav`. Keep the exact `--text` as the
reference transcript when registering the WAV with a Qwen3-TTS Base predictor.

For the Meilisearch PoC, register it as `catalog-narrator` and set
`TTS_VOICE=catalog-narrator` on the app server to use it for **Read aloud**.

## Build from source

From the repository root, run
`docker build -t qwen-voice-design:cpu qwen-voice-design`. Use that tag in place
of `m11s/qwen-voice-design:0.1.1` in the example.
