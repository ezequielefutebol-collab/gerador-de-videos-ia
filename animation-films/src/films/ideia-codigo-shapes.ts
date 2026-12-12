// "Uma ideia nascendo e virando código": the shapes every style version of this idea uses.
// Same coordinates and timing as src/story.ts (1080x1350, 150 frames at 30 fps).
//
// | Frames  | Beat             | This film                                                    |
// |---------|------------------|--------------------------------------------------------------|
// | 0-24    | actor enters     | an unlit light bulb glides in from the right                 |
// | 24-42   | gets ready       | it flickers on (the idea is born) and tilts toward the screen |
// | 42-96   | main action      | a stream of glowing bits flows from the bulb into a monitor  |
// | 44-100  | result grows     | lines of code type themselves onto the screen (level 0 -> 1) |
// | 96-126  | finishes, leaves | the bulb tilts back and slides out                           |
// | 104-150 | aftermath        | a green check appears, bits rise, the developer celebrates   |
//
// The bulb lies on its side, glass pointing left, drawn around its own origin like the kettle
// (placed with translate(kx, ky) rotate(tilt)). The glass reaches the story's spout tip (-251, -62),
// so the stream leaves from the glass. The monitor stands where the cup stands (centre x 540).

export const BULB = {
  // Glass globe and its neck (local coordinates, origin = the kettle's origin)
  globe: { cx: -140, cy: -40, r: 115 },
  neck: "M-70,-112 L4,-86 L4,6 L-70,32 Z",
  collar: "M4,-88 L24,-88 L24,8 L4,8 Z",
  screw: "M24,-76 L100,-76 L100,-4 L24,-4 Z",
  threads: ["M44,-76 L40,-4", "M62,-76 L58,-4", "M80,-76 L76,-4"],
  contact: "M100,-56 L124,-56 L124,-24 L100,-24 Z",
  // Zigzag filament inside the glass, as points
  filament: [
    [-40, -58], [-80, -74], [-112, -18], [-144, -74], [-176, -18], [-206, -60],
  ] as [number, number][],
};

// The monitor, in story coordinates (the cup's place: centre x 540, sitting on the counter).
export const MONITOR = {
  frame: { x: 310, y: 690, w: 470, h: 310 },
  screen: { x: 340, y: 720, w: 410, h: 240 },
  neck: { x: 500, y: 990, w: 90, h: 40 },
  base: { x: 440, y: 1030, w: 210, h: 30 },
};

// Code lines that type in as `level` goes 0 -> 1: indent and token widths (screen pixels at 1/10 scale).
export const CODE_LINES: { indent: number; tokens: number[] }[] = [
  { indent: 0, tokens: [5, 8, 3] },
  { indent: 3, tokens: [4, 10] },
  { indent: 6, tokens: [6, 3, 9] },
  { indent: 6, tokens: [8, 5] },
  { indent: 3, tokens: [3, 7, 4] },
  { indent: 6, tokens: [5, 12] },
  { indent: 0, tokens: [2] },
];
