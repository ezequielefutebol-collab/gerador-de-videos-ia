// "Uma ideia nascendo e virando código" in style 64 Pixel art RPG.
// Built from src/styles/screens/pixel.tsx: same 108x135 framebuffer upscaled 10x, fixed palette
// (plus two greens for the code), stepped motion on threes, sprite sheet drawings and a dialogue box.
// Shapes and the beat table live in ./ideia-codigo-shapes.ts; timing comes from storyAt() unchanged.
import React from "react";
import { useCurrentFrame } from "remotion";
import { rot, steamPath, storyAt } from "../story";
import { Cv, hash, hexRgb, maskOf, parseStream, pathPts, qAt } from "../styles/screens/core";
import { BULB, CODE_LINES, MONITOR } from "./ideia-codigo-shapes";

const GW = 108;
const GH = 135;
const HEX = [
  "#15101f", "#2c2140", "#4b3763", "#6e5a8a", "#9a86ad",
  "#3e2421", "#6b3b2a", "#a05f35", "#d2924f", "#f5c96a",
  "#fff1c9", "#7d2f1e", "#b3532c", "#df8545", "#5a2d10",
  "#a8601f", "#e0a042", "#1f4a72", "#3f85ad", "#8fd6df",
  "#eafcff", "#d1382f", "#ffe27a", "#101b45",
  "#2f9e52", "#8cf07a",
];
const [K, D, V, S, L, W1, W2, W3, W4, Y, CR, C1, C2, C3, , , , B1, B2, B3, , R, YL, N, G1, G2] = HEX.map((_, i) => i);
const RGB = HEX.map(hexRgb);

type FB = Uint8Array;
const put = (fb: FB, x: number, y: number, c: number) => {
  if (x >= 0 && y >= 0 && x < GW && y < GH) fb[y * GW + x] = c;
};
const rect = (fb: FB, x: number, y: number, w: number, h: number, c: number) => {
  for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) put(fb, i, j, c);
};

const FONT: Record<string, string> = {
  A: "010101111101101", B: "110101110101110", C: "011100100100011", D: "110101101101110", E: "111100110100111",
  F: "111100110100100", G: "011100101101011", H: "101101111101101", I: "111010010010111", J: "001001001101010",
  K: "101101110101101", L: "100100100100111", M: "101111111101101", N: "110101101101101", O: "010101101101010",
  P: "110101110100100", Q: "010101101110011", R: "110101110101101", S: "011100010001110", T: "111010010010010",
  U: "101101101101111", V: "101101101101010", W: "101101111111101", X: "101101010101101", Y: "101101010010010",
  Z: "111001010100111", "!": "010010010000010", ".": "000000000000010", " ": "000000000000000",
};
const text = (fb: FB, s: string, x: number, y: number, c: number) => {
  for (let i = 0; i < s.length; i++) {
    const g = FONT[s[i]] ?? FONT[" "];
    for (let k = 0; k < 15; k++) if (g[k] === "1") put(fb, x + i * 4 + (k % 3), y + Math.floor(k / 3), c);
  }
};

// A coder's room at night: brick wall, window, bookshelf, floor and desk, painted once.
let bg: FB | null = null;
const BOOKS = [R, B2, YL, G1, C3, B3, V];
const buildBg = (): FB => {
  const fb = new Uint8Array(GW * GH);
  rect(fb, 0, 0, GW, 70, V);
  for (let row = 0; row * 8 < 70; row++) {
    const off = row % 2 ? 7 : 0;
    for (let b = -1; b * 14 < GW; b++) {
      const x = b * 14 + off;
      const n = hash(b, row);
      const base = n > 0.82 ? D : n > 0.3 ? S : V + 1;
      rect(fb, x + 1, row * 8 + 1, 13, 6, base === S ? D + 1 : D);
      rect(fb, x + 1, row * 8 + 1, 13, 1, base === D ? V : S);
      if (n > 0.55) rect(fb, x + 3, row * 8 + 3, 2, 1, V);
      if (n > 0.9) rect(fb, x + 8, row * 8 + 5, 3, 1, K);
    }
  }
  // Window with a night sky and a moon
  rect(fb, 7, 8, 24, 26, W1);
  rect(fb, 9, 10, 20, 22, N);
  rect(fb, 18, 10, 2, 22, W2);
  rect(fb, 9, 20, 20, 2, W2);
  rect(fb, 23, 12, 4, 4, CR);
  rect(fb, 22, 13, 1, 2, CR);
  rect(fb, 24, 12, 2, 2, N);
  for (let s = 0; s < 7; s++) put(fb, 10 + Math.floor(hash(s, 3) * 8), 11 + Math.floor(hash(s, 9) * 8), L);
  for (let s = 0; s < 6; s++) put(fb, 21 + Math.floor(hash(s, 5) * 7), 23 + Math.floor(hash(s, 2) * 8), L);
  // Shelf with books
  rect(fb, 5, 45, 30, 2, W3);
  rect(fb, 5, 47, 30, 1, W1);
  let bx = 7;
  BOOKS.forEach((c, i) => {
    const w = 2 + Math.floor(hash(i, 31) * 2);
    const h = 6 + Math.floor(hash(i, 32) * 3);
    rect(fb, bx, 45 - h, w, h, c);
    rect(fb, bx, 45 - h, w, 1, K);
    put(fb, bx, 43 - Math.floor(h / 2), CR);
    bx += w + 1;
  });
  // Floor planks
  rect(fb, 0, 70, GW, 19, W2);
  for (let j = 0; j < 4; j++) {
    rect(fb, 0, 70 + j * 5, GW, 1, W1);
    for (let i = 0; i < 7; i++) {
      const x = Math.floor(hash(i, j) * 12) + i * 16;
      rect(fb, x, 70 + j * 5, 1, 5, W1);
      rect(fb, x + 3, 72 + j * 5, 4, 1, W3);
    }
  }
  rect(fb, 0, 69, GW, 1, K);
  // Desk
  rect(fb, 0, 89, GW, 24, W3);
  rect(fb, 0, 89, GW, 1, W4);
  for (let j = 0; j < 3; j++) rect(fb, 0, 96 + j * 7, GW, 1, W2);
  for (let i = 0; i < 26; i++) {
    const x = Math.floor(hash(i, 44) * GW);
    const y = 91 + Math.floor(hash(i, 45) * 20);
    rect(fb, x, y, 3 + Math.floor(hash(i, 46) * 5), 1, hash(i, 47) > 0.5 ? W4 : W2);
  }
  rect(fb, 0, 113, GW, 5, W1);
  rect(fb, 0, 113, GW, 1, K);
  return fb;
};

// The developer, an original chibi sprite in a blue hoodie behind the desk.
const DEV = [
  "...oooooo...",
  "..obbbbbbo..",
  ".obbbbbbbbo.",
  ".obssssssbo.",
  ".osesssesso.",
  ".osesssesso.",
  ".ossssssso..",
  "..osrrsso...",
  "...oooooo...",
  "..ocwwwwco..",
  ".occwwwwcco.",
  ".oscwwwwcso.",
  ".oocwwwwcoo.",
  "..owwwwwwo..",
  "..owwwwwwo..",
  "..owwwwwwo..",
  "..owwwwwwo..",
  "..owwwwwwo..",
  "..owwwwwwo..",
  "..owwwwwwo..",
  "..owwwwwwo..",
  "..owwwwwwo..",
];
const DEVCOL: Record<string, number> = { o: K, b: W1, s: C3, e: K, r: C2, c: B1, w: B2 };

type Spr = Int16Array;
const SN = 64;
const toneOf = (t: number[], u: number, v: number, x: number, y: number) => {
  const q = u * 0.8 + v * 0.2;
  const d = (x + y) % 2;
  if (q < 0.2) return t[3];
  if (q < 0.24) return d ? t[3] : t[2];
  if (q < 0.5) return t[2];
  if (q < 0.54) return d ? t[2] : t[1];
  if (q < 0.76) return t[1];
  if (q < 0.8) return d ? t[1] : t[0];
  return t[0];
};
const paintMask = (spr: Spr, mask: Uint8Array, n: number, tones: number[]) => {
  let x0 = n, x1 = 0, y0 = n, y1 = 0;
  for (let y = 0; y < n; y++)
    for (let x = 0; x < n; x++)
      if (mask[y * n + x]) {
        x0 = Math.min(x0, x);
        x1 = Math.max(x1, x);
        y0 = Math.min(y0, y);
        y1 = Math.max(y1, y);
      }
  const out = new Int16Array(n * n).fill(-1);
  for (let y = 0; y < n; y++)
    for (let x = 0; x < n; x++) {
      if (!mask[y * n + x]) continue;
      const seam = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => {
        const i = (y + b) * n + x + a;
        return !mask[i] && spr[i] !== -1 && spr[i] !== K;
      });
      out[y * n + x] = seam ? K : toneOf(tones, (x - x0) / Math.max(1, x1 - x0), (y - y0) / Math.max(1, y1 - y0), x, y);
    }
  for (let i = 0; i < n * n; i++) if (out[i] !== -1) spr[i] = out[i];
};
const outline = (spr: Spr, n: number) => {
  const copy = spr.slice();
  for (let y = 1; y < n - 1; y++)
    for (let x = 1; x < n - 1; x++) {
      if (copy[y * n + x] !== -1) continue;
      if (copy[y * n + x + 1] !== -1 || copy[y * n + x - 1] !== -1 || copy[(y + 1) * n + x] !== -1 || copy[(y - 1) * n + x] !== -1)
        spr[y * n + x] = K;
    }
};

// The bulb as part masks, posed at a tilt, at 1/10 scale on an n x n grid (origin at the centre).
const bulbMasks = (tiltDeg: number, n: number) => {
  const pose = (c: CanvasRenderingContext2D) => {
    c.translate(n / 2, n / 2);
    c.rotate((tiltDeg * Math.PI) / 180);
    c.scale(0.1, 0.1);
    c.lineCap = "round";
  };
  const m = (paint: (c: CanvasRenderingContext2D) => void) => maskOf(n, n, (c) => { pose(c); paint(c); });
  const g = BULB.globe;
  return {
    glass: m((c) => {
      c.beginPath();
      c.arc(g.cx, g.cy, g.r, 0, Math.PI * 2);
      c.fill();
      c.fill(new Path2D(BULB.neck));
    }),
    collar: m((c) => c.fill(new Path2D(BULB.collar))),
    screw: m((c) => c.fill(new Path2D(BULB.screw))),
    threads: m((c) => {
      c.lineWidth = 9;
      BULB.threads.forEach((d) => c.stroke(new Path2D(d)));
    }),
    contact: m((c) => c.fill(new Path2D(BULB.contact))),
  };
};

// Glass tones for the three glow levels: off, waking, lit. Order: shadow, mid, light, highlight.
const GLASS = [
  [D, V, S, L],
  [W3, W4, Y, YL],
  [W4, Y, YL, CR],
];
const cache = new Map<string, Spr>();
const bulbSprite = (tilt: number, glow: number) => {
  const key = `${tilt}|${glow}`;
  const hit = cache.get(key);
  if (hit) return hit;
  const spr: Spr = new Int16Array(SN * SN).fill(-1);
  const p = bulbMasks(tilt, SN);
  paintMask(spr, p.glass, SN, GLASS[glow]);
  paintMask(spr, p.collar, SN, [W3, W4, Y, YL]);
  paintMask(spr, p.screw, SN, [V, S, L, CR]);
  paintMask(spr, p.threads, SN, [D, D, V, V]);
  paintMask(spr, p.contact, SN, [K, D, V, S]);
  outline(spr, SN);
  cache.set(key, spr);
  return spr;
};

const stamp = (fb: FB, spr: Spr, n: number, ox: number, oy: number) => {
  for (let y = 0; y < n; y++)
    for (let x = 0; x < n; x++) {
      const c = spr[y * n + x];
      if (c !== -1) put(fb, ox + x, oy + y, c);
    }
};

// The idea is born: the bulb enters dark, flickers twice as it tilts, then holds full glow. Stepped on twos.
const glowAt = (f: number) => {
  const q = Math.floor(f / 2) * 2;
  if (q < 24) return 0;
  if (q < 28) return 1;
  if (q < 30) return 0;
  if (q < 34) return 1;
  if (q < 36) return 2;
  if (q < 38) return 1;
  return 2;
};

// Monitor rectangles on the framebuffer (story coordinates / 10)
const r10 = (r: { x: number; y: number; w: number; h: number }) => [r.x / 10, r.y / 10, r.w / 10, r.h / 10] as const;
const [FX, FY, FW, FH] = r10(MONITOR.frame);
const [SX, SY, SW, SH] = r10(MONITOR.screen);
const TOKEN_COLS = [B3, YL, G2, C3, L];

const LINES: [number, string][] = [
  [0, "UMA IDEIA NASCE!"],
  [42, "VIRANDO CODIGO..."],
  [104, "COMPILOU! FUNCIONA!"],
];

export const IdeiaCodigoPixelArt: React.FC = () => {
  const f = useCurrentFrame();
  const sf = Math.floor(f / 3) * 3;
  const s = storyAt(sf);
  const draw = (c: CanvasRenderingContext2D) => {
    if (!bg) bg = buildBg();
    const fb = bg.slice();

    // Little server box on the wall, LEDs blinking on fours
    rect(fb, 92, 50, 12, 16, K);
    rect(fb, 93, 51, 10, 14, D);
    rect(fb, 93, 51, 10, 1, S);
    for (let k = 0; k < 3; k++) {
      const on = hash(k, Math.floor(f / 4)) > 0.35;
      rect(fb, 95, 54 + k * 4, 2, 2, on ? [G2, YL, R][k] : K);
      rect(fb, 98, 54 + k * 4, 3, 1, V);
    }

    // Developer bobs on a two-beat idle and hops when the code compiles
    const bob = Math.floor(f / 15) % 2;
    const hop = f > 106 && Math.floor(f / 6) % 2 === 0 ? -2 : 0;
    const blink = Math.floor(f / 3) % 22 === 0;
    const dx = 7;
    const dy = 72 + bob + hop;
    DEV.forEach((row, j) => {
      for (let i = 0; i < row.length; i++) {
        const ch = row[i];
        if (ch === ".") continue;
        if (dy + j >= 89) continue;
        put(fb, dx + i, dy + j, ch === "e" && blink ? C2 : DEVCOL[ch]);
      }
    });

    // Monitor: bezel, dark screen, stand
    rect(fb, FX, FY, FW, FH, K);
    rect(fb, FX + 1, FY + 1, FW - 2, FH - 2, S);
    rect(fb, FX + 1, FY + 1, FW - 2, 1, L);
    rect(fb, FX + 1, FY + FH - 2, FW - 2, 1, V);
    rect(fb, SX - 1, SY - 1, SW + 2, SH + 2, K);
    rect(fb, SX, SY, SW, SH, N);
    const [NX, NY, NW, NH] = r10(MONITOR.neck);
    const [BX, BY, BW, BH] = r10(MONITOR.base);
    rect(fb, NX - 1, NY, NW + 2, NH, K);
    rect(fb, NX, NY, NW, NH, V);
    rect(fb, NX + 1, NY, 2, NH, S);
    rect(fb, BX - 1, BY - 1, BW + 2, BH + 2, K);
    rect(fb, BX, BY, BW, BH, S);
    rect(fb, BX, BY, BW, 1, L);
    put(fb, FX + FW - 4, FY + FH - 2, s.level > 0 ? G2 : D);
    // Faint scanlines on the screen
    for (let y = SY + 1; y < SY + SH; y += 3) rect(fb, SX, y, SW, 1, K);

    // Code types itself in line by line as the level rises
    const typed = s.level * CODE_LINES.length;
    CODE_LINES.forEach((ln, k) => {
      const reveal = Math.min(1, typed - k);
      if (reveal <= 0) return;
      const y = SY + 2 + k * 3;
      const total = ln.tokens.reduce((a, b) => a + b + 1, 0);
      let x = SX + 2 + ln.indent;
      let left = Math.floor(total * reveal);
      ln.tokens.forEach((w, t) => {
        const ww = Math.min(w, left);
        if (ww > 0) rect(fb, x, y, ww, 1, TOKEN_COLS[(k * 2 + t) % TOKEN_COLS.length]);
        left -= w + 1;
        x += w + 1;
      });
      // Blinking block cursor at the end of the line being typed
      if (reveal < 1 || (k === CODE_LINES.length - 1 && f < 104)) {
        const cx = SX + 2 + ln.indent + Math.floor(total * reveal);
        if (Math.floor(f / 4) % 2 === 0) rect(fb, cx, y - 1, 1, 2, CR);
      }
    });
    // Compiled: a green check pops in on the screen's right
    if (f >= 104) {
      const cx = SX + SW - 10;
      const cy = SY + 8;
      rect(fb, cx - 1, cy - 1, 10, 9, N);
      const pop = f < 108 ? 1 : 0;
      [[0, 3], [1, 4], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1], [7, 0]].forEach(([i, j]) => {
        rect(fb, cx + i, cy + j + 1 - pop, 1, 2, i % 2 ? G2 : G1);
      });
    }

    // Bulb pose (four tilt drawings, like a hand-keyed sprite sheet) and glow
    const tiltQ = Math.round(s.tilt / -9.5) * -9.5;
    const glow = glowAt(f);
    const bx = Math.round(s.kx / 10);
    const by = Math.round(s.ky / 10);
    const gc = rot(BULB.globe.cx, BULB.globe.cy, tiltQ);
    const gx = bx + gc.x / 10;
    const gy = by + gc.y / 10;
    if (glow > 0) {
      // Dithered halo ring and blinking rays behind the bulb
      const r0 = glow === 2 ? 13 : 12.5;
      for (let y = Math.floor(gy - 20); y <= gy + 20; y++)
        for (let x = Math.floor(gx - 20); x <= gx + 20; x++) {
          const d = Math.hypot(x + 0.5 - gx, y + 0.5 - gy);
          if (d > r0 && d < r0 + 1.6 && (x + y + Math.floor(f / 3)) % 2 === 0) put(fb, x, y, glow === 2 ? YL : W4);
        }
      if (glow === 2) {
        const on = Math.floor(f / 4) % 2;
        for (let k = 0; k < 8; k++) {
          const a = (k / 8) * Math.PI * 2 + (on ? Math.PI / 8 : 0);
          for (let t = 16; t <= 18; t++) put(fb, Math.round(gx + Math.cos(a) * t), Math.round(gy + Math.sin(a) * t), t === 16 ? CR : YL);
        }
      }
    }

    // The stream of bits, from the glass into the screen
    if (s.streaming) {
      const q = parseStream(s.stream);
      const n = Math.ceil(Math.hypot(q.x2 - q.x1, q.y2 - q.y1) / 8);
      for (let i = 0; i <= n; i++) {
        const p = qAt(q, i / Math.max(1, n));
        const x = Math.round(p.x / 10);
        const y = Math.round(p.y / 10);
        const band = Math.floor((i - Math.floor(f / 2)) / 2);
        const bit = hash(band, 5) > 0.5;
        put(fb, x - 1, y, bit ? G1 : W4);
        put(fb, x, y, bit ? G2 : YL);
        put(fb, x + 1, y, (i + Math.floor(f / 2)) % 3 === 0 ? CR : bit ? G1 : W4);
      }
      for (let k = 0; k < 4; k++) {
        const a = hash(k, sf);
        put(fb, Math.round(q.x2 / 10 + (a - 0.5) * 14), Math.round(q.y2 / 10 - 1 - hash(k, sf, 2) * 3), hash(k, sf, 3) > 0.5 ? G2 : CR);
      }
    }

    // Bulb sprite, then its filament when lit
    const spr = bulbSprite(tiltQ === 0 ? 0 : tiltQ, glow);
    stamp(fb, spr, SN, bx - SN / 2, by - SN / 2);
    const fil = BULB.filament.map(([x, y]) => rot(x, y, tiltQ));
    for (let i = 0; i + 1 < fil.length; i++) {
      const a = fil[i];
      const b = fil[i + 1];
      const steps = Math.ceil(Math.hypot(b.x - a.x, b.y - a.y) / 8);
      for (let k = 0; k <= steps; k++) {
        const x = Math.round(bx + (a.x + (b.x - a.x) * (k / steps)) / 10);
        const y = Math.round(by + (a.y + (b.y - a.y) * (k / steps)) / 10);
        put(fb, x, y, glow === 0 ? V : glow === 1 ? CR : C3);
      }
    }

    // Bits rising from the monitor, dropping out in a stepped checker as they climb
    [0, 1, 2].forEach((i) => {
      if (s.steam[i] <= 0) return;
      const pts = pathPts(steamPath(i, s.steam[i], sf * 0.05));
      pts.forEach((p, k) => {
        if ((k + Math.floor(f / 4)) % 4 === 0) return;
        const x = Math.round(p.x / 10);
        const y = Math.round(p.y / 10) - 3;
        if (y >= FY) return;
        if (k > pts.length * 0.7 && (x + y) % 2) return;
        put(fb, x, y, (k + i) % 3 === 0 ? YL : G2);
        if (k % 3 === 0) put(fb, x + 1, y, G1);
      });
    });

    // Sparkles around the monitor once it compiles
    if (f > 104) {
      for (let k = 0; k < 6; k++) {
        const phase = Math.floor(f / 4 + k * 2) % 6;
        if (phase > 2) continue;
        const side = k % 2 ? FX + FW + 3 + Math.floor(hash(k, 77) * 8) : FX - 4 - Math.floor(hash(k, 77) * 8);
        const x = side;
        const y = FY + 2 + Math.floor(hash(k, 78) * 20);
        put(fb, x, y, CR);
        if (phase === 1) {
          put(fb, x - 1, y, YL);
          put(fb, x + 1, y, YL);
          put(fb, x, y - 1, YL);
          put(fb, x, y + 1, YL);
        }
      }
    }

    // Dialogue box
    rect(fb, 2, 118, 104, 16, K);
    rect(fb, 3, 119, 102, 14, CR);
    rect(fb, 4, 120, 100, 12, N);
    rect(fb, 5, 121, 98, 1, B1);
    let line = LINES[0];
    for (const l of LINES) if (f >= l[0]) line = l;
    const chars = Math.floor((f - line[0]) / 1.2) + 1;
    text(fb, line[1].slice(0, chars), 9, 124, CR);
    if (chars > line[1].length && Math.floor(f / 8) % 2) {
      rect(fb, 97, 127, 5, 1, YL);
      rect(fb, 98, 128, 3, 1, YL);
      put(fb, 99, 129, YL);
    }

    const img = c.createImageData(GW, GH);
    for (let i = 0; i < GW * GH; i++) {
      const col = RGB[fb[i]];
      img.data[i * 4] = col[0];
      img.data[i * 4 + 1] = col[1];
      img.data[i * 4 + 2] = col[2];
      img.data[i * 4 + 3] = 255;
    }
    c.putImageData(img, 0, 0);
  };
  return (
    <div style={{ position: "absolute", inset: 0, background: "#15101f" }}>
      <Cv w={GW} h={GH} draw={draw} pixel />
    </div>
  );
};
