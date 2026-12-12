// 30-second story for "uma ideia de saúde nascendo e virando código" (900 frames at 30 fps, 1080x1350).
// This file owns all timing; the style file owns all looks. Values are in story coordinates (like src/story.ts).
//
// | Frames  | Seconds | Beat                                                                    |
// |---------|---------|-------------------------------------------------------------------------|
// | 0-120   | 0-4     | the figure walks in carrying an unlit light bulb and stops at the desk  |
// | 120-150 | 4-5     | stops and thinks: three dots appear above the head                      |
// | 150-200 | 5-6.7   | the bulb flickers on: the heart-shaped filament glows                   |
// | 200-240 | 6.7-8   | tilts the bulb toward the monitor                                       |
// | 240-540 | 8-18    | light streams into the screen; code types in and scrolls; a bar fills   |
// | 540-580 | 18-19.3 | the stream stops and the bulb tilts back                                |
// | 580-660 | 19.3-22 | the code fades; a heartbeat line draws itself and a heart beats         |
// | 660-760 | 22-25.3 | three app cards pop in: heart, water drop, leaf                         |
// | 760-900 | 25.3-30 | the figure hops and celebrates; hearts rise from the monitor            |
import { Easing, interpolate } from "remotion";
import { KETTLE_REST, POUR_TILT, rot } from "../story";

export const DUR_30S = 900;

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const io = Easing.inOut(Easing.cubic);
const TIP = { x: -251, y: -62 };
const SCREEN_HIT = { x: 548, y: 830 };
export const CODE_TOTAL = 14; // lines typed in the 10-second build
export const CODE_VISIBLE = 7;

// The bulb's glow: 0 off, 1 waking, 2 lit. Flickers twice, then holds.
const glowAt = (f: number) => {
  if (f < 150) return 0;
  if (f < 158) return 1;
  if (f < 164) return 0;
  if (f < 172) return 1;
  if (f < 176) return 0;
  if (f < 184) return 2;
  if (f < 188) return 1;
  return 2;
};

// Rising hearts in the finale: start frame, x, sway phase and size.
export const HEARTS = [
  { start: 770, x: 430, ph: 0.0, size: 30 },
  { start: 790, x: 600, ph: 1.7, size: 24 },
  { start: 810, x: 510, ph: 3.1, size: 34 },
  { start: 830, x: 680, ph: 4.4, size: 22 },
  { start: 848, x: 380, ph: 5.6, size: 26 },
];

export const story30At = (f: number) => {
  const enter = interpolate(f, [0, 120], [1, 0], { ...clamp, easing: Easing.out(Easing.quad) });
  const tilt = interpolate(f, [200, 240, 540, 580], [0, POUR_TILT, POUR_TILT, 0], { ...clamp, easing: io });
  // Celebration hops: two hops, then a small bounce
  const hopT = f - 770;
  const hop = hopT >= 0 && hopT < 72 ? Math.abs(Math.sin((hopT / 24) * Math.PI)) * (hopT < 48 ? 70 : 30) : 0;
  const kx = KETTLE_REST.x + 560 * enter;
  const ky = KETTLE_REST.y;
  const r = rot(TIP.x, TIP.y, tilt);
  const tip = { x: kx + r.x, y: ky + r.y };

  const head = interpolate(f, [240, 250], [0, 1], clamp);
  const tail = interpolate(f, [536, 546], [0, 1], clamp);
  const streaming = f >= 240 && tail < 1;
  const x1 = tip.x + (SCREEN_HIT.x - tip.x) * tail;
  const y1 = tip.y + (SCREEN_HIT.y - tip.y) * tail;
  const x2 = tip.x + (SCREEN_HIT.x - tip.x) * head;
  const y2 = tip.y + (SCREEN_HIT.y - tip.y) * head;
  const stream = `M${x1.toFixed(1)},${y1.toFixed(1)} Q${(x1 - 10).toFixed(1)},${((y1 + y2) / 2).toFixed(1)} ${x2.toFixed(1)},${y2.toFixed(1)}`;

  const level = interpolate(f, [250, 530], [0, 1], clamp); // code build progress
  const codeFade = interpolate(f, [580, 600], [1, 0], clamp);
  const ecg = interpolate(f, [592, 650], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const bigHeart = interpolate(f, [600, 612, 650, 662], [0, 1, 1, 0], clamp);
  const cards = [660, 690, 720].map((s) => interpolate(f, [s, s + 14], [0, 1], { ...clamp, easing: Easing.out(Easing.back(2.2)) }));
  const beat = (f % 24) / 24; // 75 bpm
  const pulse = Math.max(0, Math.sin(Math.min(1, beat * 4) * Math.PI));
  const thinking = interpolate(f, [120, 150, 156], [0, 3, 0], clamp); // 0-3 dots, gone when the bulb wakes
  const glad = Math.max(interpolate(f, [176, 192], [0, 0.7], clamp), interpolate(f, [650, 680], [0, 1], clamp));
  const cheer = interpolate(f, [760, 776, 860, 880], [0, 1, 1, 0.4], clamp); // free arm up
  const hearts = HEARTS.map((h) => interpolate(f, [h.start, h.start + 70], [0, 1], { ...clamp, easing: Easing.out(Easing.quad) }));
  return {
    kx, ky, tilt, tip, hop, streaming, stream, level, codeFade, ecg, bigHeart, cards, pulse,
    thinking, glad, cheer, hearts, glow: glowAt(f),
  };
};
