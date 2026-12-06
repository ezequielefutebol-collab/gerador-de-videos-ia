#!/usr/bin/env python3
"""Formato "frase" (curto, sem narração), inspirado nos Reels que mais bombaram no perfil:
frase de virada + boneco "patrão" (óculos, corrente) com carro desenhado + pergunta para comentários.
Áudio: trilha da biblioteca (no app, troque pelo áudio em alta). `python3 build.py` regenera tudo."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../tools"))
from bonecos import *  # noqa: E402,F403

V = Video(HERE, off=0.0, tail=2.45)
wt, L = V.wt, V.L
V.plan(["duvida", "resposta", "madrugada", "comenta"], [4, 11, 19])

CAPTIONS = [
    (None, (0, 3), "big", {3: GOLD}),                       # gancho-pergunta (aceso no frame 0)
    ((4, 6), (7, 10), "big", {10: GOLD}),
    ((11, 14), (15, 18), "big", {18: GOLD}),
    ((19, 21), (22, 23), "big", {22: GOLD}),               # pergunta para comentários
]

HX, HS = 470, 1.0     # herói (fica parado: óculos e corrente são sobrepostos à cabeça e ao peito)
head_y = F - 364 * HS
PATRAO = (f'<div class="shades" style="left:{HX - 34}px;top:{head_y - 12}px"></div>'
          f'<div class="chain" style="left:{HX - 18}px;top:{F - 182 * HS - 134 * HS}px"></div>')
CAR = """<svg class="car" viewBox="0 0 540 210" style="left:330px;top:{top}px">
  <path d="M18,160 L34,126 Q120,112 176,104 Q238,62 306,60 Q378,60 428,102 Q490,108 516,126 L522,160 Z"
        fill="#121214" stroke="#EDEDEB" stroke-width="5" stroke-linejoin="round"/>
  <path d="M196,104 Q246,72 304,70 Q354,70 400,102 Z" fill="none" stroke="#8C8C90" stroke-width="4" stroke-linejoin="round"/>
  <line x1="300" y1="72" x2="296" y2="104" stroke="#8C8C90" stroke-width="4"/>
  <circle cx="122" cy="162" r="34" fill="#0A0A0B" stroke="#EDEDEB" stroke-width="5"/>
  <circle cx="420" cy="162" r="34" fill="#0A0A0B" stroke="#EDEDEB" stroke-width="5"/>
  <circle cx="122" cy="162" r="12" fill="#5C5C60"/><circle cx="420" cy="162" r="12" fill="#5C5C60"/>
  <ellipse class="lamp" cx="508" cy="130" rx="10" ry="6" fill="{gold}"/>
</svg>""".replace("{gold}", GOLD).replace("{top}", str(F - 276))
CSS = f"""
    .shades {{ position:absolute; width:68px; height:22px; }}
    .shades::before, .shades::after {{ content:""; position:absolute; top:0; width:29px; height:20px; border-radius:5px 5px 12px 12px;
      background:#0B0B0C; box-shadow: inset 0 3px 0 rgba(255,255,255,0.28); }}
    .shades::before {{ left:0; }} .shades::after {{ right:0; }}
    .chain {{ position:absolute; width:36px; height:30px; border:4px solid {GOLD}; border-top:0; border-radius:0 0 20px 20px;
      box-shadow:0 0 10px rgba(242,181,60,0.45); }}
    .car {{ position:absolute; width:760px; height:296px; overflow:visible; }}
"""

def hero_block(sid, pose_name="stand"):
    return f'{pool(HX, pid=sid + "-pool")}\n      {CAR}\n      {fig(sid + "-h", HX, HS)}\n      {PATRAO}', \
           f'tl.set("#{sid}-h", {{ scale: {HS} }}, 0); pose("{sid}-h", "{pose_name}", 0, 0);'

# ---------------------------------------------------------------- 1 dúvida: "pra você é fácil?"
sid = "duvida"
hb, hjs = hero_block("s1", "crossed")
body = f"""    <div class="stage" id="s1-stage">
      {fig("s1-o1", 120, 0.8, "other")}
      {fig("s1-o2", 240, 0.84, "other")}
      {hb}
    </div>"""
js = f"""      {hjs}
      ["#s1-o1", "#s1-o2"].forEach((s, i) => tl.set(s, {{ scale: [0.8, 0.84][i] }}, 0));
      pose("s1-o1", "point", 0, 0); pose("s1-o2", "point", 0, 0);
      tl.fromTo("#s1-stage", {{ scale: 1 }}, {{ scale: 1.04, duration: {V.dur[sid]}, ease: "none", transformOrigin: "50% 80%" }}, 0);"""
V.scene(sid, CSS, body, js)

# ---------------------------------------------------------------- 2 resposta: fácil é desistir
sid = "resposta"
hb, hjs = hero_block("s2")
css = CSS + f"""
    #s2-beam {{ position:absolute; left:1040px; top:{F - 150}px; width:420px; height:120px; margin-left:-30px;
      background: radial-gradient(ellipse at 8% 50%, rgba(242,181,60,0.45) 0%, rgba(242,181,60,0.12) 40%, rgba(242,181,60,0) 72%); }}
"""
body = f"""    <div class="stage" id="s2-stage">
      <div id="s2-beam"></div>
      {hb}
      {pill("s2-p", "DESISTIR? NÃO.", "neg", 300, 880)}
    </div>"""
js = f"""      enter("#s2-stage");
      {hjs}
      pop("#s2-p", {L(sid, wt(6))});
      pose("s2-h", "akimbo", {L(sid, wt(8))}, 0.3);
      tl.fromTo("#s2-beam", {{ opacity: 0, scaleX: 0.3 }}, {{ opacity: 1, scaleX: 1, duration: 0.4, ease: "expo.out", transformOrigin: "0% 50%" }}, {L(sid, wt(10))});
      tl.fromTo("#s2-pool", {{ opacity: 0.35 }}, {{ opacity: 1, duration: 0.4 }}, {L(sid, wt(10))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-desistir", "pop", wt(6), 0.12, 0.45, 0.6)
V.add_sfx("sfx-farol", "whoosh-short", wt(10), 0.162, 0.4, 0.55)

# ---------------------------------------------------------------- 3 madrugada: veem o carro, não veem as madrugadas
sid = "madrugada"
hb, hjs = hero_block("s3", "akimbo")
css = CSS + f"""
    #s3-moon {{ position:absolute; left:150px; top:640px; width:120px; height:120px; border-radius:50%;
      box-shadow: inset -26px 10px 0 0 #EDEDEB; transform:rotate(-20deg); }}
"""
body = f"""    <div class="stage" id="s3-stage">
      <div id="s3-moon-wrap"><div id="s3-moon"></div></div>
      {clock("s3c", 250, 920, 130)}
      {hb}
      {pill("s3-p", "05:00", "gold", 250, 1002)}
    </div>"""
js = f"""      enter("#s3-stage");
      {hjs}
      tl.fromTo("#s3-moon-wrap", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {L(sid, wt(15))});
      tl.fromTo("#s3c-mh", {{ rotation: 0 }}, {{ rotation: 720, duration: {L(sid, wt(18))}, ease: "power2.inOut" }}, 0);
      tl.fromTo("#s3c-hh", {{ rotation: 60 }}, {{ rotation: 150, duration: {L(sid, wt(18))}, ease: "power2.inOut" }}, 0);
      pop("#s3-p", {L(sid, wt(18))});
      tl.fromTo("#s3-pool", {{ opacity: 0.4 }}, {{ opacity: 1, duration: 0.5 }}, {L(sid, wt(18))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-5h", "pop", wt(18), 0.12, 0.5, 0.6)

# ---------------------------------------------------------------- 4 comenta: e aí, concorda?
sid = "comenta"
hb, hjs = hero_block("s4", "point")
body = f"""    <div class="stage" id="s4-stage">
      {comment("s4-c", "E aí, concorda?", 600, 720, 560)}
      {hb}
    </div>"""
js = f"""      enter("#s4-stage");
      {hjs}
      tl.fromTo("#s4-c", {{ scale: 0.5, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.7)" }}, {L(sid, wt(20))});
      tl.fromTo("#s4-c", {{ scale: 1 }}, {{ scale: 1.05, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {L(sid, wt(22))});"""
V.scene(sid, CSS, body, js)
V.add_sfx("sfx-comentario", "notification", wt(20), 0.229, 0.35, 2.4)

print(V.write(CAPTIONS, music_dur=13.0, narr_dur=None, music_vol=1.0, fade=False))
