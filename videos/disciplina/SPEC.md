# SPEC: Disciplina (teste 01)

GOAL:    the viewer feels quiet, earned confidence: discipline builds in silence, and the results speak.
OUTPUT:  HyperFrames, 1080 x 1920 (9:16), 30 fps
TIME:    15 s x 30 = 450 frames. Music clock: its one big hit is at 6.70 s (frame 201); before it, near-silence (3.0-6.5 s); after it, a long decay to silence at 15 s.

LOOK:    medium = night photography on a 35 mm lens, ARRI-like teal shadows / amber sodium highlights.
         ground: the photographs themselves (no flat colour ground anywhere).
         ink: #F3EEE6 (warm white) for every word. accent: #E3A45C (sodium amber), ONLY on the word that is built:
         "construir." and "resultados". "mostrar." stays muted at #9C978F (what we do not do).
         type: Playfair Display 400. Small line 62 px, tracking 0. Hero word 136-150 px, tracking -2%. Left-aligned at x = 120.
         finish: grain 0.18 and vignette 0.35 on every photograph (media-treatment), wet-street rain streaks
         on two parallax layers (far 35%, near 45% opacity), a top scrim of 0.55 black behind the type.

OBJECTS: city at night: real skyscrapers, a wet avenue with traffic lights (generated photo, cidade.jpg).
         street: stone facades with lit lobbies and a rain-wet road (rua.jpg).
         car: a black grand-touring coupe in profile (carro.png), with turning wheels, its own reflection
         on the wet asphalt, a contact shadow, a headlight pool on the road and amber streetlight highlights
         sliding along the paint.

MOTION:  camera moves: power2.inOut / sine.inOut. Arrivals: expo.out / power4.out. Whip out: power3.in 0.35 s;
         whip in: power3.out 0.40 s, motion blur on (render-time). The car cruises at constant speed (ease none):
         constant speed is the point. Wheel rotation is linear and matched to the travel.
         Text: L1 per word, blur 6 -> 0, 0.13 s, 0.08 s apart. L2 whole line blur 10 -> 0 in 0.18 s on the hit.
         L3 small words grey -> ink 0.09 s apart; hero word per letter, 0.05 s apart, opacity 0.25 -> 1 with blur 4.

SHOTS:   01 cidade  f0-102 (0-3.4 s): rooftop view, slow push 1.00 -> 1.08 while tilting down to the avenue.
            L1 "Você não precisa / mostrar." in by 0.5 s, holds to 2.95 s, blurs out 0.2 s.
            The tilt accelerates into a downward whip (3.05-3.4 s): whoosh peaks on the cut.
         02 rua     f102-300 (3.4-10.0 s): street level. The whip lands; the car glides in from the left along the
            far lane, crosses at constant speed (centre of frame at ~6.5 s), exits right at 10.0 s.
            Camera drifts 110 px opposite (parallax). Pass-by engine sound peaks as it crosses.
            L2 "Você precisa / construir." lands ON the music hit at 6.70 s, holds to 9.6 s.
         03 detalhe f300-450 (10.0-15.0 s): the car, close, over the city's lights out of focus; a slow lateral
            dolly along the body from the taillight to the door while an amber highlight slides across the paint.
            L3 "Até que os / resultados / falem por você." from 10.6 s, holds to the end (>= 3.5 s), then a
            0.5 s dip to black with the music's tail.

BANNED:  dark-void ground with floating text; glow/bloom/lens flares; purple/blue gradients; glass cards;
         everything centred; every element fading and sliding up; titles that drift after they land;
         HUD/corner labels; logos or badges on the car; neon; a slow creeping scale on a landed title.

QA:      t=0.0 (thumbnail: city + first words), t=0.5 (L1 landed), t=3.3/3.5 (whip seam), t=6.8 (car centred + L2),
         t=9.9/10.1 (cut), t=12.5 (L3 + car detail), t=14.9 (dip). Text inside 120-888 x / 288-1248 y.
