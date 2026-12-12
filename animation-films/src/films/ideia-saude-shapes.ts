// "Uma ideia de saúde nascendo e virando código": a health-app take on ideia-codigo.
// Reuses the bulb and monitor from ./ideia-codigo-shapes.ts and adds the health pieces.
// Same coordinates as src/story.ts (1080x1350). The 30-second timing and beat table live in
// ./ideia-saude-30s-story.ts.

export { BULB, MONITOR, CODE_LINES } from "./ideia-codigo-shapes";

// Heart-shaped filament inside the globe (bulb local coordinates), with two support wires to the neck.
export const HEART_FILAMENT = "M-140,-6 C-196,-44 -184,-100 -140,-76 C-96,-100 -84,-44 -140,-6 Z";
export const FILAMENT_WIRES = ["M-112,-52 L2,-62", "M-128,-22 L2,-14"];

// Heartbeat (ECG) trace across the monitor's screen, in story coordinates.
export const ECG = "M352,880 L470,880 L494,846 L516,906 L544,786 L572,900 L592,880 L742,880";

// A heart centred on (0, 0), about 2 units wide; scale it where it is used.
export const HEART = "M0,0.9 C-1.2,0.1 -1.1,-0.9 -0.5,-0.9 C-0.2,-0.9 0,-0.6 0,-0.45 C0,-0.6 0.2,-0.9 0.5,-0.9 C1.1,-0.9 1.2,0.1 0,0.9 Z";
