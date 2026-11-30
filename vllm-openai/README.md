# vllm-openai audio

The image extends the official vLLM CUDA image with the audio extra at the
vLLM version installed in the base. It serves models such as
`Qwen/Qwen3-ASR-1.7B` and `openai/whisper-large-v3-turbo` through
`POST /v1/audio/transcriptions`.

The `vllm-openai-audio` build publishes `linux/amd64` tags such as
`v0.34.0-audio`, `latest-audio`, and a commit-specific tag ending in
`-audio`. Chat and embeddings can use the official image, which includes orjson.

```sh
docker buildx build --platform linux/amd64 -f vllm-openai/Dockerfile.audio vllm-openai
```
