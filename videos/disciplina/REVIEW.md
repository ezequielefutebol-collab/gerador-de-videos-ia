# REVIEW: Disciplina (teste 01)

Render: `renders/disciplina.mp4`, 1080x1920, 30 fps, 15.0 s, H.264 + AAC.

## Creative calls
- Three shots: rooftop city (hook + L1) → downward whip to street level → the car crosses the wet street at constant
  speed (L2 lands on the music hit at 6.7 s) → close lateral dolly along the parked car (L3) → dip to black.
- Accent colour (sodium amber) only on what is *built*: "construir." and "resultados". "mostrar." stays muted grey.
- Storylines not built (no stops were asked for): a single continuous shot following the car; a cold-open on the result.

## Media and what was not available
- ElevenLabs (connected in this session), Free plan: 3 images (Seedream 5.5), 1 music bed (Music v2.5, 16 s), 1 car pass-by SFX.
- AI video generation (Seedance / Kling / Veo) needs a paid ElevenLabs plan → the car is a photographic cut-out animated in
  HyperFrames (constant-speed travel, turning wheels, wet-road reflection, contact shadow, headlight pool, light sweeps).
- A straight-on street plate and a rear 3/4 shot of the car were planned, but the Free plan's daily image limit was hit.
  The street plate's diagonal lane is matched by moving the car along it with a perspective scale (0.24 → 0.62) and 8° tilt.
- HeyGen (music catalog, generated video) not signed in; not used.
- Network: `elevenlabsusercontent.com` added to the environment to download the generations; GSAP vendored from npm
  (`assets/vendor/gsap.min.js`) because cdn.jsdelivr.net is blocked here.

## Measured vs looked at
- `check`: 0 errors, 0 warnings (3 info: intended overflow of camera/car layers).
- Looked at: snapshots at 0, 0.5, 3.3, 3.55, 5, 6.8, 8.5, 9.95, 10.1, 12.5, 14.75, 14.9 s and decoded render frames.
- Sound measured, not heard: whoosh peak on the cut (3.43 s), music hit 6.91 s, −17 LUFS integrated, true peak −1.1 dBTP, no clipping.

## Fixed in review
- P0 12.5 s: the amber sheen read as a flat rectangular slab → soft 105° streak masked to the upper body.
- P0 8.5 s: render motion blur turned the spinning wheel into a pale disc → wheels opted out of motion blur.
- P1 5–6.8 s: car rode on the far curb → path lowered 55 px into the lane.
- P1 10–12.5 s: red taillight spill read as a blob → 0.30 → 0.12.

## Weakest shot / next steps
- Shot 02: a profile cut-out moving along a perspective road is a compromise; a real generated clip (paid plan) or a
  straight-on plate would sell the pass better.
- Frame 0 shows the city but L1 completes at 0.4 s; set the TikTok/Reels cover at ~0.6 s.
- Loudness −17 LUFS is ~1–3 dB under the social target; raise it with a limiter if it plays quiet on the phone.
