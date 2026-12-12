import { Config } from "@remotion/cli/config";
import { existsSync } from "node:fs";
import path from "node:path";

Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
Config.setMuted(true); // the films are silent

// Cloud sandbox support (Claude Code on the web / "Muse"):
// - remotion.media, where Remotion downloads its Chrome, is not reachable, so use the
//   Chromium headless shell that is pre-installed on the machine;
// - all outbound HTTPS must go through HTTPS_PROXY, but Remotion launches Chrome with
//   --no-proxy-server, so launch it through scripts/chrome-via-proxy.sh (fonts load again).
// REMOTION_BROWSER_EXECUTABLE overrides both. On a normal machine none of this applies and
// Remotion downloads its own Chrome as usual.
const sandboxShell = "/opt/pw-browsers/chromium_headless_shell";
const wrapper = path.join(process.cwd(), "scripts", "chrome-via-proxy.sh");
const browser =
  process.env.REMOTION_BROWSER_EXECUTABLE ??
  (existsSync(sandboxShell) ? (process.env.HTTPS_PROXY && existsSync(wrapper) ? wrapper : sandboxShell) : undefined);
if (browser) Config.setBrowserExecutable(browser);
