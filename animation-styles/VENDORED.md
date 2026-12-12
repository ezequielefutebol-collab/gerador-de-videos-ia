# Vendored copy

- Upstream: https://github.com/deenukhan/animation-styles (MIT, see `LICENSE`)
- Commit: `7f7afbd` ("SKILL.md: use [idea] and [style] placeholders in the description")
- Left out: `media/` (36 MB of preview videos and thumbnails; the README gallery links point there), `.git`, `node_modules/`.
- Local changes, for the cloud sandbox:
  - `remotion.config.ts`: uses the pre-installed Chromium headless shell when it exists (remotion.media is not reachable), launched through the wrapper below when `HTTPS_PROXY` is set. On a normal machine it falls back to Remotion's own Chrome download.
  - `scripts/chrome-via-proxy.sh` (new): removes Remotion's forced `--no-proxy-server` flags and points Chrome at `HTTPS_PROXY`, so Google Fonts load. TLS verification stays on.

Usage for this project: `.claude/skills/animation-styles/SKILL.md` at the repo root.
