# syntax=docker/dockerfile:1.29.0@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183
# droast global ignore=DF036 reason="The digest-pinned official Caddy base supplies the startup command."
#
# Caddy 2 with the caddy-dns/cloudflare DNS provider module built in, so
# Caddy can complete Let's Encrypt DNS-01 challenges against Cloudflare
# directly. Needed for certs on hostnames that aren't internet-reachable
# (e.g. *.internal.example.com), where HTTP-01 can't work.
#
# Upstream reference: github.com/caddy-dns/cloudflare

ARG CADDY_BASE_IMAGE=caddy:2.11.9-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0
FROM caddy:2.11.9-builder-alpine@sha256:86e132d1d6db8850352b2dbc15f82a4cb25363ac305ee41e11405873e5931f37 AS builder

ARG CADDY_BASE_IMAGE
# renovate: datasource=github-tags depName=caddy-dns/cloudflare
ARG CLOUDFLARE_VERSION=v0.2.4
RUN CADDY_RELEASE="${CADDY_BASE_IMAGE#caddy:}" \
    && CADDY_RELEASE="${CADDY_RELEASE%%-alpine*}" \
    && xcaddy build "v${CADDY_RELEASE}" \
    --with "github.com/caddy-dns/cloudflare@${CLOUDFLARE_VERSION}"

FROM ${CADDY_BASE_IMAGE}

COPY --from=builder /usr/bin/caddy /usr/bin/caddy

USER 10001:10001
