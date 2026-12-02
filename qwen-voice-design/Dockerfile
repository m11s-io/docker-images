# syntax=docker/dockerfile:1.29.0@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183

FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64

# renovate: datasource=pypi depName=qwen-tts
ARG QWEN_TTS_VERSION=0.1.1
ARG PYTORCH_VERSION=2.11.0

ENV HF_HOME=/cache/huggingface \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends sox libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

RUN python -m pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu \
        "torch==${PYTORCH_VERSION}+cpu" "torchaudio==${PYTORCH_VERSION}+cpu" \
    && python -m pip install --no-cache-dir "qwen-tts==${QWEN_TTS_VERSION}" \
    && python -m pip check

COPY generate.py /usr/local/bin/generate-voice.py

WORKDIR /output
ENTRYPOINT ["python", "/usr/local/bin/generate-voice.py"]
