# syntax=docker/dockerfile:1.29.0@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183

FROM node:26.12.1-alpine@sha256:40cd011b55415bc894e45b02fdd5a5dfde056921b7d23a64c74f80497af48797
# renovate: datasource=npm depName=@m11s-io/s3-upload-proxy
ARG S3_UPLOAD_PROXY_VERSION=0.1.4
RUN npm install -g "@m11s-io/s3-upload-proxy@${S3_UPLOAD_PROXY_VERSION}"
USER node
EXPOSE 8082
CMD ["s3-upload-proxy"]
