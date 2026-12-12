// "Uma ideia de saúde virando código", 30 s, in style 22 Stick figure.
// Built from StickFigure in src/styles/toon-and-paper/toon.tsx: white round-head figure with ink limbs,
// one hanging lamp, a lit wall falling into darkness, grain and vignette, motion stepped on twos.
// Timing: ./ideia-saude-30s-story.ts. Shapes: ./ideia-saude-shapes.ts.
import React from "react";
import { interpolate } from "remotion";
import { useCurrentFrame } from "remotion";
import { Stage, region } from "../kit";
import { H, W, rot } from "../story";
import { clamp, hash, ik } from "../styles/toon-and-paper/util";
import { CODE_TOTAL, CODE_VISIBLE, HEARTS, story30At } from "./ideia-saude-30s-story";
import { BULB, ECG, FILAMENT_WIRES, HEART, HEART_FILAMENT, MONITOR } from "./ideia-saude-shapes";

const SK = {
  ink: "#0b0c10", white: "#f5f3ec", wallLit: "#7b7360", wall: "#14171f", floor: "#22242b",
  amber: "#e8912a", scrubs: "#2a9d8f", screen: "#1b2029", mint: "#5be3b0", red: "#e8574e", water: "#5aa9e6", leaf: "#7cc46a",
};
const toSX = (x: number) => 0.8 * x - 120;
const toSY = (y: number) => 0.8 * y + 130;
const GRIP = { x: 112, y: -40 }; // the hand holds the bulb by its screw base

// Deterministic code lines for the build: indent and token widths in story units.
const CODE = Array.from({ length: CODE_TOTAL }, (_, i) => {
  const indent = [0, 30, 60, 60, 30][Math.floor(hash(i * 3.1) * 5)];
  const n = 1 + Math.floor(hash(i * 5.7) * 3);
  const tokens = Array.from({ length: n }, (_, k) => 30 + Math.floor(hash(i * 7.3 + k) * 9) * 10);
  return { indent: i === 0 ? 0 : indent, tokens };
});
const TOKEN_COLS = [SK.amber, SK.white, SK.mint, "#8fb8ff"];

const box = (r: { x: number; y: number; w: number; h: number }) => ({ x: r.x, y: r.y, width: r.w, height: r.h });
const heartAt = (x: number, y: number, s: number) => `translate(${x} ${y}) scale(${s})`;
const DROP = "M0,-1 C0.5,-0.3 0.75,0.1 0.75,0.4 A0.75,0.75 0 0 1 -0.75,0.4 C-0.75,0.1 -0.5,-0.3 0,-1 Z";
const LEAF = "M-0.8,0.8 C-0.9,-0.4 0,-0.9 0.9,-0.9 C0.9,0 0.4,0.9 -0.8,0.8 Z M-0.8,0.8 L0.4,-0.4";

export const IdeiaSaudeStickFigure: React.FC = () => {
  const f = useCurrentFrame();
  const sf = Math.floor(f / 2) * 2;
  const s = story30At(sf);
  const kx = toSX(s.kx) + ((s.kx - 796) / 560) * 400;
  const ky = toSY(s.ky) - s.hop;
  const g = rot(GRIP.x * 0.8, GRIP.y * 0.8, s.tilt);
  const hand = { x: kx + g.x, y: ky + g.y };
  const bx = kx + 300;
  const walking = s.kx > 800 && s.kx < 1350;
  const phase = s.kx * 0.021;
  const bob = walking ? Math.abs(Math.sin(phase)) * 10 : Math.sin(sf * 0.1) * 2;
  const floorY = 1212;
  const hipY = 716 - bob - s.hop;
  const shoulderY = 468 - bob - s.hop;
  const lean = interpolate(s.tilt, [-38, 0], [-22, 0], clamp);
  const hip = { x: bx, y: hipY };
  const sh = { x: bx + lean, y: shoulderY };
  const head = { x: sh.x + lean * 0.5, y: shoulderY - 112 };
  const footAx = bx - 50 + (walking ? Math.sin(phase) * 95 : 0);
  const footBx = bx + 66 - (walking ? Math.sin(phase) * 95 : 0);
  const liftA = (walking ? Math.max(0, Math.cos(phase)) * 54 : 0) + s.hop;
  const liftB = (walking ? Math.max(0, -Math.cos(phase)) * 54 : 0) + s.hop;
  const footA = { x: footAx, y: floorY - liftA };
  const footB = { x: footBx, y: floorY - liftB };
  const kneeA = ik(hip.x - 12, hip.y, footA.x, footA.y - 22, 262, 262, -1);
  const kneeB = ik(hip.x + 12, hip.y, footB.x, footB.y - 22, 262, 262, -1);
  const elbow = ik(sh.x - 22, sh.y + 8, hand.x, hand.y, 150, 150, -1);
  const swing = walking ? Math.sin(phase) * 60 : 0;
  // Free arm hangs (or swings while walking), and goes up to cheer in the finale
  const downHand = { x: sh.x + 62 + swing, y: sh.y + 262 };
  const upHand = { x: sh.x + 150, y: sh.y - 190 + Math.sin(sf * 0.35) * 14 };
  const freeHand = { x: downHand.x + (upHand.x - downHand.x) * s.cheer, y: downHand.y + (upHand.y - downHand.y) * s.cheer };
  const freeElbow = ik(sh.x + 24, sh.y + 8, freeHand.x, freeHand.y, 135, 135, s.cheer > 0.5 ? -1 : 1);
  const blink = sf % 58 < 4;
  const glad = s.glad;
  const stroke = { fill: "none", stroke: SK.ink, strokeWidth: 11, strokeLinecap: "round", strokeLinejoin: "round" } as const;
  const lampSwing = Math.sin(f * 0.05) * 7;

  const limb = (a: { x: number; y: number }, m: { x: number; y: number }, b: { x: number; y: number }) => `M${a.x},${a.y} L${m.x},${m.y} L${b.x},${b.y}`;

  const figure = (shadow?: boolean) => {
    const ink = shadow ? "#000" : SK.ink;
    return (
      <g>
        <path d={limb({ x: hip.x + 12, y: hip.y }, kneeB, { x: footB.x, y: footB.y - 22 })} {...stroke} stroke={ink} />
        <path d={limb({ x: sh.x + 24, y: sh.y + 8 }, freeElbow, freeHand)} {...stroke} stroke={ink} />
        <path d={limb({ x: hip.x - 12, y: hip.y }, kneeA, { x: footA.x, y: footA.y - 22 })} {...stroke} stroke={ink} />
        <path d={`M${sh.x - 44},${sh.y - 4} L${sh.x + 44},${sh.y - 4} L${hip.x + 30},${hip.y + 14} L${hip.x - 30},${hip.y + 14} Z`} fill={shadow ? "#000" : SK.scrubs} stroke={ink} strokeWidth={9} strokeLinejoin="round" />
        {shadow ? null : (
          <>
            <path d={`M${sh.x - 14},${sh.y - 4} L${sh.x},${sh.y + 26} L${sh.x + 14},${sh.y - 4}`} fill="none" stroke={SK.ink} strokeWidth={6} strokeLinejoin="round" />
            <path d={HEART} transform={heartAt(sh.x - 22, sh.y + 70, 13)} fill={SK.white} stroke={SK.ink} strokeWidth={0.35} />
          </>
        )}
        <path d={limb({ x: sh.x - 22, y: sh.y + 8 }, elbow, hand)} {...stroke} stroke={ink} />
        {[footA, footB].map((ft, i) => (
          <path key={i} d={`M${ft.x - 44},${ft.y} Q${ft.x - 44},${ft.y - 28} ${ft.x - 8},${ft.y - 30} L${ft.x + 26},${ft.y - 30} Q${ft.x + 30},${ft.y} ${ft.x + 30},${ft.y} Z`} fill={shadow ? "#000" : SK.white} stroke={ink} strokeWidth={9} strokeLinejoin="round" />
        ))}
        <circle cx={freeHand.x} cy={freeHand.y} r={19} fill={shadow ? "#000" : SK.white} stroke={ink} strokeWidth={8} />
        <circle cx={head.x} cy={head.y} r={84} fill={shadow ? "#000" : SK.white} stroke={ink} strokeWidth={10} />
        {shadow ? null : (
          <>
            {blink ? (
              <>
                <path d={`M${head.x - 54},${head.y - 6} h22`} {...stroke} strokeWidth={7} />
                <path d={`M${head.x - 8},${head.y - 6} h22`} {...stroke} strokeWidth={7} />
              </>
            ) : (
              <>
                <circle cx={head.x - 44} cy={head.y - 5 + (s.streaming ? 4 : 0)} r={9} fill={SK.ink} />
                <circle cx={head.x + 4} cy={head.y - 5 + (s.streaming ? 4 : 0)} r={9} fill={SK.ink} />
              </>
            )}
            <path d={`M${head.x - 62},${head.y - 32 - glad * 8} L${head.x - 30},${head.y - 32 - glad * 8}`} {...stroke} strokeWidth={6} />
            <path d={`M${head.x - 8},${head.y - 32 - glad * 8} L${head.x + 22},${head.y - 32 - glad * 8}`} {...stroke} strokeWidth={6} />
            <path d={`M${head.x - 42},${head.y + 34} Q${head.x - 20},${head.y + 34 + 6 + glad * 18} ${head.x + 2},${head.y + 34}`} {...stroke} strokeWidth={6} />
          </>
        )}
      </g>
    );
  };

  // Screen contents, in story coordinates (drawn inside the 0.8 table transform)
  const scr = MONITOR.screen;
  const typed = s.level * CODE_TOTAL;
  const first = Math.max(0, Math.ceil(typed) - CODE_VISIBLE);
  const codeLines = CODE.map((ln, i) => {
    const reveal = Math.min(1, typed - i);
    if (reveal <= 0 || i < first) return null;
    const y = scr.y + 34 + (i - first) * 26;
    const total = ln.tokens.reduce((a, b) => a + b + 14, 0);
    let x = scr.x + 26 + ln.indent;
    let left = total * reveal;
    const segs = ln.tokens.map((w, t) => {
      const ww = Math.min(w, left);
      left -= w + 14;
      const x0 = x;
      x += w + 14;
      return ww > 6 ? <path key={t} d={`M${x0},${y} h${ww - 6}`} stroke={TOKEN_COLS[(i + t) % TOKEN_COLS.length]} strokeWidth={11} strokeLinecap="round" /> : null;
    });
    const cursor = reveal < 1 && sf % 8 < 4 ? <rect x={scr.x + 26 + ln.indent + total * reveal} y={y - 9} width={8} height={18} fill={SK.white} /> : null;
    return <g key={i}>{segs}{cursor}</g>;
  });
  const cardX = [scr.x + 14, scr.x + 146, scr.x + 278];
  const cardIcons = [
    <path key="h" d={HEART} transform={heartAt(0, 0, 28)} fill={SK.red} stroke={SK.ink} strokeWidth={0.18} />,
    <path key="d" d={DROP} transform={heartAt(0, 2, 28)} fill={SK.water} stroke={SK.ink} strokeWidth={0.18} />,
    <path key="l" d={LEAF} transform={heartAt(0, 0, 28)} fill={SK.leaf} stroke={SK.ink} strokeWidth={0.18} strokeLinejoin="round" />,
  ];

  // Bulb glow and fills
  const lit = s.glow === 2;
  const glassFill = s.glow === 0 ? SK.white : s.glow === 1 ? "#fbe9b0" : "#fff3c4";
  const filament = s.glow === 0 ? SK.ink : lit ? SK.red : SK.amber;

  return (
    <Stage bg={SK.wall} defs={
      <>
        <radialGradient id="iss-wall" gradientUnits="userSpaceOnUse" cx={540} cy={560} r={720}>
          <stop offset="0%" stopColor="#a39877" /><stop offset="52%" stopColor={SK.wallLit} /><stop offset="100%" stopColor={SK.wall} />
        </radialGradient>
        <radialGradient id="iss-floor" gradientUnits="userSpaceOnUse" cx={540} cy={1230} r={620} gradientTransform="translate(0 860) scale(1 0.3)">
          <stop offset="0%" stopColor="#7c7158" /><stop offset="70%" stopColor="#3a3730" /><stop offset="100%" stopColor={SK.floor} />
        </radialGradient>
        <filter id="iss-shadow" {...region}><feGaussianBlur stdDeviation={15} /></filter>
        <filter id="iss-lamp" {...region}><feGaussianBlur stdDeviation={34} /></filter>
        <filter id="iss-glow" {...region}><feGaussianBlur stdDeviation={10} /></filter>
        <filter id="iss-grain" {...region}>
          <feTurbulence type="fractalNoise" baseFrequency={0.8} numOctaves={2} seed={sf + 1} />
          <feColorMatrix values="0 0 0 0 0.1  0 0 0 0 0.1  0 0 0 0 0.12  0 0 0 1.7 -0.72" />
        </filter>
        <radialGradient id="iss-v" cx="50%" cy="46%" r="72%">
          <stop offset="58%" stopColor="#000" stopOpacity={0} /><stop offset="100%" stopColor="#000" stopOpacity={0.82} />
        </radialGradient>
        <clipPath id="iss-screen"><rect x={scr.x} y={scr.y} width={scr.w} height={scr.h} rx={10} /></clipPath>
      </>
    }>
      <rect width={W} height={1160} fill="url(#iss-wall)" />
      <rect y={1140} width={W} height={H - 1140} fill="url(#iss-floor)" />
      <path d="M0,1142 H1080" stroke={SK.ink} strokeWidth={7} />
      <path d="M506,120 L-140,1210 H1220 L574,120 Z" fill="#ffe6ae" opacity={0.13} filter="url(#iss-lamp)" />
      {/* set dressing, barely lit: a window */}
      <path d="M70,250 H300 V600 H70 Z M185,250 V600 M70,424 H300" fill="none" stroke={SK.ink} strokeWidth={8} opacity={0.55} />
      <rect x={70} y={250} width={230} height={350} fill="#1b2330" opacity={0.6} />

      {/* cast shadow of figure and props on the wall */}
      <g filter="url(#iss-shadow)" opacity={0.42} transform="translate(82 42) scale(0.98)">
        {figure(true)}
      </g>
      <g filter="url(#iss-shadow)" opacity={0.4} transform="translate(54 34)">
        <rect x={100} y={984} width={500} height={24} fill="#000" />
        <rect x={130} y={690} width={370} height={240} fill="#000" />
      </g>

      {/* table */}
      <path d="M150,1212 L176,992 M566,1212 L540,992" stroke={SK.ink} strokeWidth={13} strokeLinecap="round" />
      <rect x={84} y={974} width={560} height={26} rx={6} fill={SK.white} stroke={SK.ink} strokeWidth={9} />

      {/* monitor, its screen and the stream, in story coordinates */}
      <g transform="translate(-120 130) scale(0.8)">
        <rect {...box(MONITOR.neck)} fill={SK.white} stroke={SK.ink} strokeWidth={12} />
        <rect {...box(MONITOR.base)} rx={12} fill={SK.white} stroke={SK.ink} strokeWidth={12} />
        <rect {...box(MONITOR.frame)} rx={22} fill={SK.white} stroke={SK.ink} strokeWidth={12} strokeLinejoin="round" />
        <path d={`M${MONITOR.frame.x + MONITOR.frame.w - 22},${MONITOR.frame.y + 30} V${MONITOR.frame.y + MONITOR.frame.h - 14}`} stroke="#b9b5a8" strokeWidth={22} strokeLinecap="round" />
        <rect x={scr.x} y={scr.y} width={scr.w} height={scr.h} rx={10} fill={SK.screen} stroke={SK.ink} strokeWidth={10} />
        {/* the screen lights up as the idea arrives */}
        <rect x={scr.x} y={scr.y} width={scr.w} height={scr.h} rx={10} fill="#ffe6ae" opacity={s.streaming ? 0.06 + 0.04 * Math.sin(sf * 0.6) : 0} />
        <g clipPath="url(#iss-screen)">
          <g opacity={s.codeFade}>
            {codeLines}
            {s.level > 0 ? (
              <>
                <rect x={scr.x + 24} y={scr.y + scr.h - 34} width={scr.w - 48} height={14} rx={7} fill="none" stroke="#4a5163" strokeWidth={4} />
                <rect x={scr.x + 24} y={scr.y + scr.h - 34} width={(scr.w - 48) * s.level} height={14} rx={7} fill={SK.mint} />
              </>
            ) : null}
          </g>
          {s.ecg > 0 ? (
            <g transform={s.cards[0] > 0 ? "translate(0 40)" : undefined}>
              <path d={ECG} pathLength={1} fill="none" stroke={SK.mint} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" strokeDasharray="1 1" strokeDashoffset={1 - s.ecg} />
              <path d={ECG} pathLength={1} fill="none" stroke={SK.mint} strokeWidth={26} strokeLinecap="round" strokeLinejoin="round" opacity={0.25} strokeDasharray="1 1" strokeDashoffset={1 - s.ecg} filter="url(#iss-glow)" />
            </g>
          ) : null}
          {s.bigHeart > 0 ? (
            <path d={HEART} transform={heartAt(scr.x + scr.w / 2, scr.y + 66, 46 * s.bigHeart * (1 + 0.14 * s.pulse))} fill={SK.red} stroke={SK.ink} strokeWidth={0.12} />
          ) : null}
          {s.cards.map((p, i) =>
            p > 0 ? (
              <g key={i} transform={`translate(${cardX[i] + 59} ${scr.y + 72}) scale(${p})`}>
                <rect x={-59} y={-56} width={118} height={112} rx={16} fill="#262c38" stroke={SK.white} strokeWidth={6} />
                <g transform={i === 0 ? `scale(${1 + 0.12 * s.pulse})` : undefined}>{cardIcons[i]}</g>
              </g>
            ) : null,
          )}
        </g>
        {s.streaming ? (
          <>
            <path d={s.stream} fill="none" stroke="#ffd36b" strokeWidth={34} strokeLinecap="round" opacity={0.45} filter="url(#iss-glow)" />
            <path d={s.stream} fill="none" stroke={SK.amber} strokeWidth={20} strokeLinecap="round" />
            <path d={s.stream} fill="none" stroke="#fff3c4" strokeWidth={7} strokeLinecap="round" strokeDasharray="6 34" strokeDashoffset={-sf * 7} />
          </>
        ) : null}
      </g>

      {/* the bulb in the hand */}
      <g transform={`translate(${kx} ${ky}) rotate(${s.tilt}) scale(0.8)`}>
        {s.glow > 0 ? (
          <circle cx={BULB.globe.cx} cy={BULB.globe.cy} r={lit ? 210 : 160} fill="#ffdf9a" opacity={lit ? 0.6 : 0.35} filter="url(#iss-lamp)" />
        ) : null}
        <path d={BULB.contact} fill={SK.white} stroke={SK.ink} strokeWidth={11} strokeLinejoin="round" />
        <path d={BULB.screw} fill={SK.white} stroke={SK.ink} strokeWidth={11} strokeLinejoin="round" />
        {BULB.threads.map((d, i) => <path key={i} d={d} stroke={SK.ink} strokeWidth={8} strokeLinecap="round" />)}
        <path d={BULB.collar} fill="#b9b5a8" stroke={SK.ink} strokeWidth={11} strokeLinejoin="round" />
        <path d={BULB.neck} fill={glassFill} stroke={SK.ink} strokeWidth={12} strokeLinejoin="round" />
        <circle cx={BULB.globe.cx} cy={BULB.globe.cy} r={BULB.globe.r} fill={glassFill} stroke={SK.ink} strokeWidth={12} />
        <path d={BULB.neck} fill={glassFill} transform="translate(-6 0) scale(0.92 0.86)" />
        {FILAMENT_WIRES.map((d, i) => <path key={i} d={d} stroke={SK.ink} strokeWidth={6} strokeLinecap="round" />)}
        <path d={HEART_FILAMENT} fill={lit ? "#ffb3a8" : "none"} stroke={filament} strokeWidth={9} strokeLinejoin="round" />
        <path d="M-210,-110 Q-236,-60 -228,-14" fill="none" stroke={SK.white} strokeWidth={12} strokeLinecap="round" opacity={0.9} />
      </g>

      {figure()}
      <circle cx={hand.x} cy={hand.y} r={21} fill={SK.white} stroke={SK.ink} strokeWidth={8} />

      {/* thinking dots */}
      {[0, 1, 2].map((i) =>
        s.thinking > i ? <circle key={i} cx={head.x + 60 + i * 34} cy={head.y - 120 - i * 26} r={10 + i * 3} fill={SK.white} stroke={SK.ink} strokeWidth={6} /> : null,
      )}

      {/* hearts rising from the monitor in the finale */}
      <g transform="translate(-120 130) scale(0.8)">
        {HEARTS.map((h, i) => {
          const p = s.hearts[i];
          if (p <= 0) return null;
          const x = h.x + Math.sin(p * Math.PI * 2.2 + h.ph) * 40;
          const y = 680 - 420 * p;
          return (
            <g key={i} opacity={Math.min(1, (1 - p) * 4)}>
              <path d={HEART} transform={heartAt(x, y, h.size * 1.8 * (1 + 0.12 * s.pulse))} fill={i % 2 ? SK.white : SK.red} stroke={SK.ink} strokeWidth={9 / (h.size * 1.8)} />
            </g>
          );
        })}
      </g>

      {/* the one light */}
      <g transform={`rotate(${lampSwing} 540 -40)`}>
        <path d="M540,-40 V72" stroke={SK.ink} strokeWidth={8} />
        <circle cx={540} cy={132} r={120} fill="#ffdf9a" opacity={0.42} filter="url(#iss-lamp)" />
        <path d="M478,124 Q540,20 602,124 Z" fill={SK.ink} />
        <path d="M512,124 A28,18 0 0 0 568,124 Z" fill="#fff0c2" />
      </g>
      {Array.from({ length: 22 }, (_, i) => {
        const t = (sf / 200 + hash(i * 2.2)) % 1;
        return <circle key={i} cx={hash(i * 4.4) * W + Math.sin(sf * 0.03 + i) * 26} cy={1180 - t * 1100} r={1.6 + hash(i * 6.6) * 2.4} fill="#fff1cb" opacity={0.5 * Math.sin(t * Math.PI)} />;
      })}
      <rect width={W} height={H} fill="url(#iss-v)" />
      <rect width={W} height={H} filter="url(#iss-grain)" opacity={0.3} />
    </Stage>
  );
};
