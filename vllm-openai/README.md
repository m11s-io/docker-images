# vllm-openai

vLLM's official `vllm/vllm-openai` image with [`orjson`](https://github.com/ijl/orjson)
installed on top, for faster JSON serialization on endpoints like
`/v1/embeddings` and `/v1/chat/completions`.

## Tags and architecture

This image supports `linux/amd64` only. Public tags are `latest-orjson`, the upstream
release version with the flavor suffix (for example, `v0.34.0-orjson`), and a
source commit tag ending in `-orjson`. The upstream
base image uses an `-x86_64` suffix; our published tags omit it.

```sh
docker pull m11s/vllm-openai:latest-orjson
```

## Audio transcription

The audio variant installs the upstream vLLM audio extra at the exact vLLM
version already installed in the base image. It serves models such as
`Qwen/Qwen3-ASR-1.7B` or `openai/whisper-large-v3-turbo` through
`POST /v1/audio/transcriptions`.

The build workflow publishes versioned, source commit, and latest tags with
the `-audio` suffix. Select `vllm-openai-audio` to build this variant or
`vllm-openai-orjson` to build the JSON variant.

```sh
docker buildx build --platform linux/amd64 -f vllm-openai/Dockerfile.audio vllm-openai
```
