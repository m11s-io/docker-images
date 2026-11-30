# syntax=docker/dockerfile:1.28.0@sha256:bb22d9815c728170f72750f4e5b0d672e06176142e1d602c7e66c050100b7e5b

ARG VLLM_BASE_IMAGE=vllm/vllm-openai:v0.34.0-x86_64@sha256:cf5b2fdd087eb4f6d261736967cc5cde974bd22ff4df50365f8fa419b6b4c484

FROM ${VLLM_BASE_IMAGE}

RUN python3 -m pip install --no-cache-dir orjson==3.13.0 \
    && python3 -c "import orjson; print(orjson.__version__)"
