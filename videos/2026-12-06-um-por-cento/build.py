#!/usr/bin/env python3
"""1% melhor por dia (formato video-bonecos, voz grátis). `python3 build.py` regenera index.html e compositions/."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../tools"))
from bonecos import *  # noqa: E402,F403

V = Video(HERE, off=0.2, tail=2.3)
wt, L = V.wt, V.L
V.plan(["hoje", "nada", "melhor", "pior", "pequenos", "ignorar", "repete"], [14, 23, 41, 53, 61, 69])

CAPTIONS = [
    ((0, 6), (7, 13), "big", {13: GOLD}),
    ((14, 18), (19, 22), "big", {}),
    ((23, 32), (33, 40), "big", {36: GOLD, 37: GOLD, 38: GOLD, 39: GOLD}),
    ((41, 47), (48, 52), "big", {45: RED, 52: RED}),
    ((53, 57), (58, 60), "big", {60: GOLD}),
    ((61, 64), (65, 68), "big", {65: GOLD}),
    ((69, 75), (76, 77), "big", {77: GOLD}),
]

# ---------------------------------------------------------------- 1 hoje: amanhã x 1% hoje
sid = "hoje"
body = f"""    <div class="stage" id="s1-stage">
      {fig("s1-o", 300, 0.88, "other")}
      {pool(640, pid="s1-pool")}
      {fig("s1-h", 640, 1.0)}
      {pill("s1-pa", "AMANHÃ", "line", 300, 900, True)}
      {pill("s1-ph", "+1% HOJE", "gold", 640, 850, True)}
    </div>"""
js = f"""      tl.set("#s1-o", {{ scale: 0.88 }}, 0); tl.set("#s1-h", {{ scale: 1 }}, 0);
      pose("s1-o", "crossed", 0, 0); pose("s1-h", "stand", 0, 0);
      tl.fromTo("#s1-stage", {{ scale: 1 }}, {{ scale: 1.035, duration: {V.dur[sid]}, ease: "none", transformOrigin: "60% 80%" }}, 0);
      pop("#s1-pa", {L(sid, wt(6))});
      tl.to(["#s1-o", "#s1-pa"], {{ opacity: 0.35, duration: 0.3 }}, {L(sid, wt(7))});
      tl.fromTo("#s1-pool", {{ opacity: 0.3 }}, {{ opacity: 1, duration: 0.5 }}, {L(sid, wt(13))});
      pose("s1-h", "akimbo", {L(sid, wt(13)) - 0.1}, 0.3);
      pop("#s1-ph", {L(sid, wt(13))});"""
V.scene(sid, "", body, js)
V.add_sfx("sfx-pop-amanha", "pop", wt(6), 0.12, 0.4, 0.6)
V.add_sfx("sfx-pop-hoje", "pop", wt(13), 0.12, 0.55, 0.6)

# ---------------------------------------------------------------- 2 nada: um bloquinho que ninguém vê
sid = "nada"
css = f"""
    #s2-block {{ position:absolute; left:600px; top:{F - 22}px; width:64px; height:22px; border-radius:5px; background:{GOLD};
      box-shadow:0 0 20px rgba(242,181,60,0.35); transform-origin:50% 100%; }}
"""
body = f"""    <div class="stage" id="s2-stage">
      {fig("s2-o1", 170, 0.8, "other")}
      {fig("s2-o2", 290, 0.84, "other")}
      {fig("s2-o3", 880, 0.8, "other")}
      {pool(540)}
      {fig("s2-h", 520, 1.0)}
      <div id="s2-block"></div>
      {pill("s2-p1", "+1%", "gold", 632, 1176, True)}
      {pill("s2-p0", "0 APLAUSOS", "line", 300, 905)}
    </div>"""
js = f"""      enter("#s2-stage");
      ["#s2-o1", "#s2-o2", "#s2-o3"].forEach((s, i) => tl.set(s, {{ scale: [0.8, 0.84, 0.8][i] }}, 0));
      tl.set("#s2-h", {{ scale: 1 }}, 0);
      ["s2-o1", "s2-o2", "s2-o3"].forEach(id => pose(id, "crossed", 0, 0));
      pose("s2-h", "reach", 0, 0);
      tl.fromTo("#s2-block", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.3, ease: "back.out(2)" }}, 0.15);
      pop("#s2-p1", {L(sid, wt(16))});
      pose("s2-h", "stand", {L(sid, wt(18))}, 0.3);
      pop("#s2-p0", {L(sid, wt(22))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-1", "pop", wt(16), 0.12, 0.45, 0.6)
V.add_sfx("sfx-pop-0", "pop", wt(22), 0.12, 0.45, 0.6)

# ---------------------------------------------------------------- 3 melhor: a curva de 1,01^dias
sid = "melhor"
X0, X1, Y0, Y1 = 220, 860, 1250, 720
pts = []
for d in range(0, 366, 5):
    v = 1.01 ** d
    pts.append(f"{X0 + (X1 - X0) * d / 365:.1f},{Y0 - (Y0 - Y1) * (v - 1) / (1.01 ** 365 - 1):.1f}")
curve = " ".join(pts)
css = f"""
    #s3-chart {{ position:absolute; left:0; top:0; width:1080px; height:1330px; overflow:visible; }}
    #s3-count {{ font-size:58px; padding:18px 36px 16px; }}
"""
body = f"""    <div class="stage" id="s3-stage">
      <svg id="s3-chart" viewBox="0 0 1080 1330">
        <polyline points="{X0},{Y1 - 30} {X0},{Y0} {X1 + 30},{Y0}" fill="none" stroke="#8C8C90" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        <polyline id="s3-curve" points="{curve}" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
      {fig("s3-h", 130, 0.62)}
      {pill("s3-pd", "365 DIAS", "line", 660, 1172)}
      {pill("s3-count", "1,0x", "gold", 430, 760)}
    </div>"""
js = f"""      enter("#s3-stage");
      tl.set("#s3-h", {{ scale: 0.62 }}, 0); pose("s3-h", "stand", 0, 0);
      const cv = document.querySelector("#s3-curve"); const len = cv.getTotalLength();
      tl.fromTo(cv, {{ strokeDasharray: len, strokeDashoffset: len }}, {{ strokeDashoffset: 0, duration: {wt(33) - wt(24):.2f}, ease: "power1.in" }}, {L(sid, wt(24))});
      pop("#s3-pd", {L(sid, wt(31))});
      pose("s3-h", "point", {L(sid, wt(33))}, 0.3);
      pop("#s3-count", {L(sid, wt(33))});
      const c3 = {{ v: 1 }}; const el3 = document.querySelector("#s3-count");
      tl.fromTo(c3, {{ v: 1 }}, {{ v: 37.8, duration: {wt(40) - wt(34):.2f}, ease: "power2.in",
        onUpdate: () => {{ el3.textContent = c3.v.toFixed(1).replace(".", ",") + "x"; }} }}, {L(sid, wt(34))});
      tl.fromTo("#s3-count", {{ scale: 1 }}, {{ scale: 1.1, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {L(sid, wt(40))});
      pose("s3-h", "victory", {L(sid, wt(40)) - 0.05}, 0.35);"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-365", "pop", wt(31), 0.12, 0.4, 0.6)
V.add_sfx("sfx-pop-cnt", "pop", wt(33), 0.12, 0.5, 0.6)
V.add_sfx("sfx-impacto", "impact-bass-1", wt(40), 0.073, 0.3, 2.0)

# ---------------------------------------------------------------- 4 pior: a bateria que esvazia
sid = "pior"
css = f"""
    #s4-gauge {{ position:absolute; left:560px; top:760px; width:150px; height:{F - 760}px; border:5px solid #EDEDEB; border-radius:34px; overflow:hidden; }}
    #s4-fill {{ position:absolute; left:8px; right:8px; bottom:8px; top:8px; border-radius:24px; background:{RED}; transform-origin:50% 100%; }}
    #s4-count {{ font-size:46px; }}
"""
body = f"""    <div class="stage" id="s4-stage">
      {fig("s4-o", 330, 0.86, "other")}
      <div id="s4-gauge"><div id="s4-fill"></div></div>
      {pill("s4-count", "1,00x", "neg", 635, 680)}
    </div>"""
js = f"""      enter("#s4-stage");
      tl.set("#s4-o", {{ scale: 0.86 }}, 0); pose("s4-o", "stand", 0, 0);
      tl.set("#s4-fill", {{ scaleY: 1 }}, 0);
      pop("#s4-count", 0.1);
      tl.to("#s4-fill", {{ scaleY: 0.03, duration: {wt(52) - wt(45):.2f}, ease: "power2.out" }}, {L(sid, wt(45))});
      const c4 = {{ v: 1 }}; const el4 = document.querySelector("#s4-count");
      tl.fromTo(c4, {{ v: 1 }}, {{ v: 0.03, duration: {wt(52) - wt(45):.2f}, ease: "power2.out",
        onUpdate: () => {{ el4.textContent = c4.v.toFixed(2).replace(".", ",") + "x"; }} }}, {L(sid, wt(45))});
      pose("s4-o", "crouch", {L(sid, wt(50))}, 0.6, "power2.inOut");
      tl.to("#s4-o", {{ y: 30, duration: 0.6, ease: "power2.inOut" }}, {L(sid, wt(50))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-erro", "error", wt(52), 0.745, 0.25, 1.6)

# ---------------------------------------------------------------- 5 pequenos: página, flexão, real
sid = "pequenos"
css = f"""
    .card {{ position:absolute; left:300px; width:480px; height:96px; border:4px solid #EDEDEB; border-radius:20px; background:rgba(10,10,11,0.85); }}
    .card .t {{ position:absolute; left:120px; top:28px; font:400 36px/1 "Archivo Black", sans-serif; color:{INK}; }}
    .ico {{ position:absolute; left:26px; top:18px; width:66px; height:52px; }}
    .book::before, .book::after {{ content:""; position:absolute; top:4px; width:28px; height:44px; border:4px solid {GOLD}; border-radius:4px; }}
    .book::before {{ left:2px; }} .book::after {{ left:32px; }}
    .bell::before {{ content:""; position:absolute; left:8px; top:22px; width:50px; height:8px; border-radius:4px; background:{GOLD}; }}
    .bell::after {{ content:""; position:absolute; left:0; top:8px; width:58px; height:28px; border-left:12px solid {GOLD}; border-right:12px solid {GOLD}; border-radius:4px; box-sizing:border-box; }}
    .ico .coin {{ left:33px; top:16px; width:58px; height:22px; }}
"""
cards = [("s5-c1", 660, "book", "1 PÁGINA"), ("s5-c2", 778, "bell", "1 FLEXÃO"), ("s5-c3", 896, "", "R$ 1")]
body = f"""    <div class="stage" id="s5-stage">
      {"".join(f'<div class="card" id="{cid}" style="top:{y}px"><div class="ico {cls}">{"" if cls else '<div class="coin"></div>'}</div><div class="t">{t}</div></div>' for cid, y, cls, t in cards)}
      {pool(540, pid="s5-pool")}
      {fig("s5-h", 540, 0.72)}
    </div>"""
js = f"""      enter("#s5-stage");
      tl.set("#s5-h", {{ scale: 0.72 }}, 0); pose("s5-h", "stand", 0, 0);
      pop("#s5-c1", {L(sid, wt(53))});
      pop("#s5-c2", {L(sid, wt(56))});
      pose("s5-h", "crouch", {L(sid, wt(57))}, 0.18); pose("s5-h", "stand", {L(sid, wt(57)) + 0.22}, 0.2);
      pop("#s5-c3", {L(sid, wt(58))});
      pose("s5-h", "akimbo", {L(sid, wt(60))}, 0.3);"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-c1", "pop", wt(53), 0.12, 0.45, 0.6)
V.add_sfx("sfx-pop-c2", "pop", wt(56), 0.12, 0.45, 0.6)
V.add_sfx("sfx-pop-c3", "pop", wt(58), 0.12, 0.5, 0.6)

# ---------------------------------------------------------------- 6 ignorar: um degrau x uma escada
sid = "ignorar"
SX, SW, SH, N = 240, 60, 40, 10
pts = [(SX - 40, F)]
for k in range(N):
    x0, y0 = SX + k * SW, F - k * SH
    pts += [(x0, y0), (x0, y0 - SH), (x0 + SW, y0 - SH)]
poly = " ".join(f"{x},{y}" for x, y in pts)
css = f"""
    #s6-stairs {{ position:absolute; left:0; top:0; width:1080px; height:1330px; overflow:visible; }}
    #s6-one {{ position:absolute; left:{SX}px; top:{F - SH}px; width:{SW}px; height:{SH}px; border:5px solid {GOLD}; border-bottom:0; border-radius:6px 6px 0 0; }}
"""
top_x, top_y = SX + (N - 1) * SW + SW // 2, F - N * SH
body = f"""    <div class="stage" id="s6-stage">
      <div id="s6-one"></div>
      <svg id="s6-stairs" viewBox="0 0 1080 1330"><polyline points="{poly}" fill="none" stroke="#EDEDEB" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/></svg>
      {pool(150, pid="s6-pool")}
      {fig("s6-h", 150, 0.62)}
      {pill("s6-pp", "PEQUENO", "line", 270, 1150)}
      {pill("s6-pd", "365 DIAS", "gold", 760, top_y - 244 - 110, True)}
    </div>"""
js = f"""      enter("#s6-stage");
      tl.set("#s6-h", {{ scale: 0.62 }}, 0); pose("s6-h", "stand", 0, 0);
      tl.fromTo("#s6-one", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.3, ease: "back.out(2)", transformOrigin: "50% 100%" }}, 0.1);
      pop("#s6-pp", {L(sid, wt(61))});
      tl.fromTo("#s6-stairs", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.6, ease: "power2.out" }}, {L(sid, wt(65))});
      tl.to(["#s6-one", "#s6-pp"], {{ opacity: 0, duration: 0.2 }}, {L(sid, wt(65))});
      tl.to(["#s6-h", "#s6-pool"], {{ x: {top_x - 150}, duration: 0.9, ease: "power2.inOut" }}, {L(sid, wt(66))});
      tl.to(["#s6-h", "#s6-pool"], {{ y: {top_y - F}, duration: 0.9, ease: "power2.inOut" }}, {L(sid, wt(66))});
      pose("s6-h", "akimbo", {L(sid, wt(68)) - 0.1}, 0.3);
      pop("#s6-pd", {L(sid, wt(68))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-peq", "pop", wt(61), 0.12, 0.4, 0.6)
V.add_sfx("sfx-escada", "whoosh-short", wt(65) + 0.2, 0.162, 0.4, 0.55)
V.add_sfx("sfx-pop-365b", "pop", wt(68), 0.12, 0.5, 0.6)

# ---------------------------------------------------------------- 7 repete: hoje → amanhã
sid = "repete"
css = f"""
    #s7-card {{ position:absolute; left:340px; top:700px; width:400px; height:110px; border:4px solid #EDEDEB; border-radius:20px;
      background:rgba(10,10,11,0.85); transform-origin:50% 50%; }}
    .day {{ position:absolute; left:0; right:0; top:34px; text-align:center; font:400 40px/1 "Archivo Black", sans-serif; }}
    #s7-d1 {{ color:{INK}; }} #s7-d2 {{ color:{GOLD}; opacity:0; }}
    #s7-ring {{ position:absolute; left:{540 - 260}px; top:{F - 200 - 260}px; width:520px; height:520px; }}
"""
ring = (f'<svg id="s7-ring" viewBox="0 0 520 520"><circle cx="260" cy="260" r="244" fill="none" stroke="{GOLD}" stroke-width="5" '
        f'stroke-linecap="round" stroke-dasharray="1380 154" transform="rotate(-80 260 260)"/>'
        f'<polygon points="236,0 276,16 236,36" fill="{GOLD}" transform="translate(-6 -2)"/></svg>')
body = f"""    <div class="stage" id="s7-stage">
      {ring}
      {pool(540, w=560, pid="s7-pool")}
      {fig("s7-h", 540, 0.9)}
      <div id="s7-card"><div class="day" id="s7-d1">HOJE +1%</div><div class="day" id="s7-d2">AMANHÃ +1%</div></div>
    </div>"""
js = f"""      enter("#s7-stage");
      tl.set("#s7-h", {{ scale: 0.9 }}, 0); pose("s7-h", "stand", 0, 0);
      pop("#s7-card", {L(sid, wt(72))});
      pose("s7-h", "akimbo", {L(sid, wt(75)) - 0.1}, 0.3);
      tl.to("#s7-card", {{ scaleY: 0, duration: 0.12, ease: "power2.in" }}, {L(sid, wt(76))});
      tl.set("#s7-d1", {{ opacity: 0 }}, {L(sid, wt(76)) + 0.12}); tl.set("#s7-d2", {{ opacity: 1 }}, {L(sid, wt(76)) + 0.12});
      tl.to("#s7-card", {{ scaleY: 1, duration: 0.2, ease: "back.out(2)" }}, {L(sid, wt(76)) + 0.12});
      tl.fromTo("#s7-ring", {{ opacity: 0, rotation: -120, scale: 0.8 }}, {{ opacity: 1, rotation: 0, scale: 1, duration: 0.9, ease: "power3.out" }}, {L(sid, wt(77))});
      tl.fromTo("#s7-pool", {{ opacity: 0.35 }}, {{ opacity: 1, duration: 0.6 }}, {L(sid, wt(77))});
      pose("s7-h", "victory", {L(sid, wt(77)) - 0.05}, 0.4, "back.out(1.3)");"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-card", "pop", wt(72), 0.12, 0.45, 0.6)
V.add_sfx("sfx-virada", "whoosh-short", wt(76) + 0.1, 0.162, 0.35, 0.55)
V.add_sfx("sfx-brilho", "sparkle", wt(77), 0.027, 0.35, 1.8)

print(V.write(CAPTIONS, music_dur=31.0, narr_dur=28.4, narr_vol=0.85, music_vol=0.2))
