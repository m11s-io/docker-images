# syntax=docker/dockerfile:1.29.0@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183
# droast global ignore=DF020 reason="Preserve upstream rclone user behavior; deployments select UID/GID for mounted data."

FROM rclone/rclone:1.75@sha256:2687085f718d3c628f7fdfb77c52a1d344332aed543110bb88088f2c70d43eb5
RUN apk add --no-cache inotify-tools
