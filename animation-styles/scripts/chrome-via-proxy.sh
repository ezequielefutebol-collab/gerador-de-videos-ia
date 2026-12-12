#!/usr/bin/env bash
# Chrome launcher for sandboxes where all outbound HTTPS must go through HTTPS_PROXY.
# Remotion always launches Chrome with --no-proxy-server, so Google Fonts fail there.
# This drops Remotion's proxy flags and points Chrome at HTTPS_PROXY instead
# (localhost stays direct, so Remotion's own bundle server still works). TLS is not weakened.
REAL="${REMOTION_REAL_BROWSER:-/opt/pw-browsers/chromium_headless_shell}"
PROXY="${HTTPS_PROXY:-$https_proxy}"
args=()
for a in "$@"; do
  case "$a" in
    --no-proxy-server|--proxy-server=*|--proxy-bypass-list=*) [ -n "$PROXY" ] || args+=("$a") ;;
    *) args+=("$a") ;;
  esac
done
[ -n "$PROXY" ] && args+=("--proxy-server=$PROXY" "--proxy-bypass-list=localhost;127.0.0.1;[::1]")
exec "$REAL" "${args[@]}"
