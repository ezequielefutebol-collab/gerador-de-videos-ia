#!/usr/bin/env python3
"""Foco e rotina (formato video-bonecos). Rode `python3 build.py` para regenerar index.html e compositions/."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../tools"))
from bonecos import *  # noqa: E402,F403

V = Video(HERE, off=0.2, tail=2.3)
wt, L = V.wt, V.L
V.plan(["foco", "celular", "interrupcao", "construtor", "horas", "rotina", "final"], [11, 23, 34, 46, 59, 69])

CAPTIONS = [
    ((0, 6), (7, 10), "big", {10: GOLD}),
    ((11, 18), (19, 22), "big", {21: RED, 22: RED}),
    ((23, 29), (30, 33), "big", {28: RED, 29: RED}),
    ((34, 39), (40, 45), "big", {44: GOLD, 45: GOLD}),
    ((46, 51), (52, 58), "big", {53: GOLD, 54: GOLD, 55: GOLD, 56: GOLD}),
    ((59, 64), (65, 68), "big", {64: RED, 68: GOLD}),
    ((69, 74), (75, 76), "big", {75: GOLD}),
]

PHONE_CSS = """
    .phone { position:absolute; width:64px; height:110px; border:4px solid #EDEDEB; border-radius:14px; background:#0B0B0C; }
    .phone .screen { position:absolute; left:5px; top:9px; right:5px; bottom:9px; border-radius:6px; background:rgba(255,255,255,0.55); }
"""

# ---------------------------------------------------------------- 1 foco: tempo x foco
sid = "foco"
css = """
    #s1-beam { position:absolute; left:390px; top:0; width:520px; height:1330px; transform-origin:50% 0%;
      background: linear-gradient(180deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.13) 100%);
      clip-path: polygon(44% 0, 56% 0, 100% 100%, 0 100%); }
"""
body = f"""    <div class="stage" id="s1-stage">
      <div id="s1-beam"></div>
      <div id="s1-clock">{clock("s1c", 300, 880, 170)}</div>
      {pool(650, pid="s1-pool")}
      {fig("s1-h", 650, 1.0)}
      {pill("s1-pt", "TEMPO", "line", 300, 712)}
      {pill("s1-pf", "FOCO", "gold", 650, 850, True)}
    </div>"""
js = f"""      tl.set("#s1-h", {{ scale: 1 }}, 0); pose("s1-h", "stand", 0, 0);
      tl.fromTo("#s1c-mh", {{ rotation: 0 }}, {{ rotation: 900, duration: {V.dur[sid]}, ease: "none" }}, 0);
      tl.fromTo("#s1c-hh", {{ rotation: 60 }}, {{ rotation: 135, duration: {V.dur[sid]}, ease: "none" }}, 0);
      tl.fromTo("#s1-stage", {{ scale: 1 }}, {{ scale: 1.035, duration: {V.dur[sid]}, ease: "none", transformOrigin: "60% 80%" }}, 0);
      pop("#s1-pt", {L(sid, wt(6))});
      tl.to(["#s1-clock", "#s1-pt"], {{ opacity: 0.3, duration: 0.3 }}, {L(sid, wt(8))});
      tl.fromTo("#s1-beam", {{ opacity: 0, scaleX: 1.8 }}, {{ opacity: 1, scaleX: 1, duration: 0.5, ease: "expo.out" }}, {L(sid, wt(10)) - 0.1});
      tl.fromTo("#s1-pool", {{ opacity: 0.3 }}, {{ opacity: 1, duration: 0.5 }}, {L(sid, wt(10))});
      pose("s1-h", "akimbo", {L(sid, wt(10)) - 0.05}, 0.3);
      pop("#s1-pf", {L(sid, wt(10))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-tempo", "pop", wt(6), 0.12, 0.4, 0.6)
V.add_sfx("sfx-pop-foco", "pop", wt(10), 0.12, 0.55, 0.6)

# ---------------------------------------------------------------- 2 celular: perde uma hora
sid = "celular"
bubbles = [(430, 860, "1"), (660, 850, "3"), (380, 965, "9"), (705, 955, "12"), (470, 770, "27"), (615, 760, "99+")]
css = PHONE_CSS + f"""
    .bub {{ position:absolute; height:46px; min-width:46px; padding:0 10px; margin:-23px 0 0 -23px; border-radius:23px; background:{RED};
      color:#fff; font:700 24px/46px "Inter", sans-serif; text-align:center; box-shadow:0 0 18px rgba(229,72,77,0.35); }}
"""
body = f"""    <div class="stage" id="s2-stage">
      {clock("s2c", 220, 740, 150)}
      {pool(540)}
      {fig("s2-h", 540, 1.0)}
      <div class="phone" style="left:508px;top:985px"><div class="screen" id="s2-screen"></div></div>
      {"".join(f'<div class="bub" id="s2-b{i}" data-layout-ignore style="left:{x}px;top:{y}px">{n}</div>' for i, (x, y, n) in enumerate(bubbles))}
      {pill("s2-ph", "1 HORA", "neg", 220, 850)}
    </div>"""
js = f"""      enter("#s2-stage");
      tl.set("#s2-h", {{ scale: 1 }}, 0); pose("s2-h", "phone", 0, 0);
      {" ".join(f'pop("#s2-b{i}", {L(sid, wt(14)) + i * 0.32:.3f});' for i in range(len(bubbles)))}
      tl.fromTo("#s2c-mh", {{ rotation: 0 }}, {{ rotation: 360, duration: {wt(22) - wt(19):.2f}, ease: "power2.inOut" }}, {L(sid, wt(19))});
      tl.fromTo("#s2c-hh", {{ rotation: 300 }}, {{ rotation: 330, duration: {wt(22) - wt(19):.2f}, ease: "power2.inOut" }}, {L(sid, wt(19))});
      tl.fromTo("#s2-screen", {{ opacity: 0.55 }}, {{ opacity: 1, duration: 0.6, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }}, 0.2);
      pop("#s2-ph", {L(sid, wt(22))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-notif", "notification", wt(14), 0.229, 0.3, 2.4)
V.add_sfx("sfx-pop-hora", "pop", wt(22), 0.12, 0.5, 0.6)

# ---------------------------------------------------------------- 3 interrupção: a barra de foco cai e demora a voltar
sid = "interrupcao"
css = PHONE_CSS + f"""
    #s3-bar {{ position:absolute; left:330px; top:800px; width:420px; height:40px; border:4px solid #EDEDEB; border-radius:20px; overflow:hidden; }}
    #s3-fill {{ position:absolute; left:4px; top:4px; bottom:4px; right:4px; border-radius:14px; background:{GOLD}; transform-origin:0 50%; }}
    #s3-alert {{ position:absolute; left:742px; top:{F - 262}px; width:40px; height:40px; border-radius:50%; background:{RED};
      color:#fff; font:700 26px/40px "Inter", sans-serif; text-align:center; }}
"""
body = f"""    <div class="stage" id="s3-stage">
      {fig("s3-h", 540, 1.0)}
      <div class="obj" style="left:300px;top:{F - 170}px;width:480px;height:18px;border-radius:9px"></div>
      <div class="obj" style="left:330px;top:{F - 156}px;width:0;height:156px;border-width:0 0 0 5px;border-radius:0"></div>
      <div class="obj" style="left:745px;top:{F - 156}px;width:0;height:156px;border-width:0 0 0 5px;border-radius:0"></div>
      <div class="obj" style="left:440px;top:{F - 330}px;width:200px;height:150px;border-radius:10px;background:#0B0B0C"></div>
      <div class="obj" style="left:420px;top:{F - 186}px;width:240px;height:14px;border-radius:7px;background:#0B0B0C"></div>
      <div class="phone" id="s3-phone" style="left:700px;top:{F - 236}px;width:46px;height:66px;border-radius:10px"><div class="screen"></div></div>
      <div id="s3-alert" data-layout-ignore>!</div>
      {pill("s3-pl", "FOCO", "line", 380, 716)}
      <div id="s3-bar"><div id="s3-fill"></div></div>
      {pill("s3-pm", "+20 MIN", "neg", 700, 716)}
    </div>"""
js = f"""      enter("#s3-stage");
      tl.set("#s3-h", {{ scale: 1 }}, 0); pose("s3-h", "type", 0, 0);
      tl.set("#s3-fill", {{ scaleX: 1 }}, 0);
      pop("#s3-alert", {L(sid, wt(24))});
      tl.fromTo("#s3-phone", {{ x: 0 }}, {{ x: 5, duration: 0.05, yoyo: true, repeat: 7, ease: "none", immediateRender: false }}, {L(sid, wt(24))});
      pose("s3-h", "phone", {L(sid, wt(24)) + 0.1}, 0.3);
      tl.to("#s3-fill", {{ scaleX: 0.05, duration: 0.3, ease: "power3.out" }}, {L(sid, wt(24)) + 0.05});
      pop("#s3-pm", {L(sid, wt(29))});
      pose("s3-h", "type", {L(sid, wt(30))}, 0.35);
      tl.to("#s3-alert", {{ opacity: 0, duration: 0.2 }}, {L(sid, wt(30))});
      tl.to("#s3-fill", {{ scaleX: 1, duration: {V.dur[sid] - L(sid, wt(30)) - 0.1:.2f}, ease: "power1.inOut" }}, {L(sid, wt(30))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-ping", "ping", wt(24), 0.324, 0.55, 1.3)
V.add_sfx("sfx-pop-20", "pop", wt(29), 0.12, 0.5, 0.6)

# ---------------------------------------------------------------- 4 construtor: um tijolo por dia
sid = "construtor"
bricks, brick_js = [], []
n_b, t0, t1 = 20, 0.3, V.dur[sid] - 0.35
step = (t1 - t0) / n_b
for k in range(n_b):
    r, c = divmod(k, 5)
    x, y = 480 + c * 82, F - 40 * (r + 1)
    bricks.append(f'<div class="brick" id="s4-k{k}" style="left:{x}px;top:{y}px"></div>')
    t = t0 + k * step
    brick_js.append(f'tl.fromTo("#s4-k{k}", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power2.in" }}, {t:.3f});')
    brick_js.append(f'pose("s4-h", "{"reach" if k % 2 == 0 else "reach2"}", {t - 0.08:.3f}, 0.12);')
    V.add_sfx(f"sfx-tijolo-{k}", "key-press", V.start[sid] + t + 0.14, 0.076, 0.5, 0.35)
css = """
    .brick { position:absolute; width:78px; height:36px; border:4px solid #EDEDEB; border-radius:6px; background:#141416; }
"""
body = f"""    <div class="stage" id="s4-stage">
      {pool(330)}
      {fig("s4-h", 330, 0.9)}
      {"".join(bricks)}
      {pill("s4-pt", "MENOS TALENTO", "line", 330, 880)}
      {pill("s4-pd", "TODO DIA", "gold", 645, 1000)}
    </div>"""
js = f"""      enter("#s4-stage");
      tl.set("#s4-h", {{ scale: 0.9 }}, 0); pose("s4-h", "stand", 0, 0);
      pop("#s4-pt", {L(sid, wt(39))});
      {chr(10).join('      ' + l for l in brick_js).strip()}
      pop("#s4-pd", {L(sid, wt(44))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-talento", "pop", wt(39), 0.12, 0.4, 0.6)
V.add_sfx("sfx-pop-dia", "pop", wt(44), 0.12, 0.55, 0.6)

# ---------------------------------------------------------------- 5 horas: 2 h/dia = 730 h/ano
sid = "horas"
ticks = "".join(f'<div class="tickm" style="top:{720 + k * 100}px"></div>' for k in range(6))
css = f"""
    #s5-gauge {{ position:absolute; left:560px; top:700px; width:150px; height:{F - 700}px; border:5px solid #EDEDEB; border-radius:34px; overflow:hidden; }}
    #s5-fill {{ position:absolute; left:8px; right:8px; bottom:8px; top:8px; border-radius:24px; background:{GOLD}; transform-origin:50% 100%; }}
    .tickm {{ position:absolute; left:724px; width:26px; height:4px; border-radius:2px; background:#8C8C90; }}
    #s5-count {{ font-size:54px; padding:18px 34px 16px; }}
"""
body = f"""    <div class="stage" id="s5-stage">
      {pool(635, w=520, pid="s5-pool")}
      {pool(300)}
      {fig("s5-h", 300, 0.85)}
      <div id="s5-gauge"><div id="s5-fill"></div></div>
      {ticks}
      {pill("s5-pd", "2 H / DIA", "line", 300, 905)}
      {pill("s5-count", "0 HORAS", "gold", 635, 608)}
    </div>"""
js = f"""      enter("#s5-stage");
      tl.set("#s5-h", {{ scale: 0.85 }}, 0); pose("s5-h", "stand", 0, 0);
      tl.fromTo("#s5-fill", {{ scaleY: 0 }}, {{ scaleY: 0.04, duration: 0.6, ease: "power2.out" }}, {L(sid, wt(47))});
      pop("#s5-pd", {L(sid, wt(50))});
      pose("s5-h", "point", {L(sid, wt(51))}, 0.3);
      pop("#s5-count", {L(sid, wt(52))});
      tl.to("#s5-fill", {{ scaleY: 1, duration: {wt(58) - wt(52):.2f}, ease: "power2.out" }}, {L(sid, wt(52))});
      tl.fromTo("#s5-pool", {{ opacity: 0.15 }}, {{ opacity: 1, duration: {wt(58) - wt(52):.2f} }}, {L(sid, wt(52))});
      const c5 = {{ v: 0 }}; const el5 = document.querySelector("#s5-count");
      tl.fromTo(c5, {{ v: 0 }}, {{ v: 730, duration: {wt(58) - wt(52):.2f}, ease: "power2.out", onUpdate: () => {{ el5.textContent = Math.round(c5.v) + " HORAS"; }} }}, {L(sid, wt(52))});
      tl.fromTo("#s5-count", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {L(sid, wt(58))});
      tl.to("#s5-pd", {{ opacity: 0, duration: 0.15 }}, {L(sid, wt(58)) - 0.1});
      pose("s5-h", "victory", {L(sid, wt(58)) - 0.05}, 0.35);"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-2h", "pop", wt(50), 0.12, 0.45, 0.6)
V.add_sfx("sfx-pop-cnt", "pop", wt(52), 0.12, 0.5, 0.6)
V.add_sfx("sfx-impacto", "impact-bass-1", wt(58), 0.073, 0.3, 2.0)

# ---------------------------------------------------------------- 6 rotina chata x vantagem (pódio)
sid = "rotina"
css = """
    #s6-pod { position:absolute; left:540px; top:1200px; width:220px; height:130px; border:4px solid #EDEDEB; border-bottom:0; border-radius:12px 12px 0 0;
      background:#141416; transform-origin:50% 100%; }
"""
body = f"""    <div class="stage" id="s6-stage">
      {fig("s6-o1", 160, 0.82, "other")}
      {fig("s6-o2", 285, 0.86, "other")}
      <div id="s6-pod"></div>
      {pool(650, pid="s6-pool")}
      {fig("s6-h", 650, 0.95)}
      {pill("s6-pc", "CHATA", "neg", 222, 900)}
      {pill("s6-pv", "VANTAGEM", "gold", 650, 742, True)}
    </div>"""
js = f"""      enter("#s6-stage");
      tl.set("#s6-o1", {{ scale: 0.82 }}, 0); tl.set("#s6-o2", {{ scale: 0.86 }}, 0); tl.set("#s6-h", {{ scale: 0.95 }}, 0);
      pose("s6-o1", "crossed", 0, 0); pose("s6-o2", "crossed", 0, 0); pose("s6-h", "stand", 0, 0);
      pop("#s6-pc", {L(sid, wt(64))});
      tl.fromTo("#s6-pod", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.45, ease: "back.out(1.4)" }}, {L(sid, wt(65))});
      tl.to(["#s6-h", "#s6-pool"], {{ y: -130, duration: 0.45, ease: "back.out(1.4)" }}, {L(sid, wt(65))});
      pose("s6-h", "akimbo", {L(sid, wt(68)) - 0.1}, 0.3);
      pop("#s6-pv", {L(sid, wt(68))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-chata", "pop", wt(64), 0.12, 0.45, 0.6)
V.add_sfx("sfx-podio", "whoosh-short", wt(65) + 0.2, 0.162, 0.35, 0.55)
V.add_sfx("sfx-pop-vant", "pop", wt(68), 0.12, 0.55, 0.6)

# ---------------------------------------------------------------- 7 final: desliga, escolhe, repete
sid = "final"
css = PHONE_CSS + f"""
    #s7-card {{ position:absolute; left:290px; top:742px; width:500px; height:104px; border:4px solid #EDEDEB; border-radius:20px; background:rgba(10,10,11,0.85); }}
    #s7-box {{ position:absolute; left:26px; top:26px; width:44px; height:44px; border:4px solid #EDEDEB; border-radius:10px; }}
    #s7-check {{ position:absolute; inset:-4px; border-radius:10px; background:{GOLD}; }}
    #s7-check::after {{ content:""; position:absolute; left:15px; top:6px; width:10px; height:20px; border:solid #0B0B0C; border-width:0 5px 5px 0; transform:rotate(45deg); }}
    #s7-text {{ position:absolute; left:96px; top:30px; font:400 38px/1 "Archivo Black", sans-serif; color:{INK}; }}
    #s7-loop {{ position:absolute; left:{540 - 260}px; top:{F - 200 - 260}px; width:520px; height:520px; }}
"""
loop_svg = (f'<svg id="s7-loop" viewBox="0 0 520 520"><circle cx="260" cy="260" r="244" fill="none" stroke="{GOLD}" stroke-width="5" '
            f'stroke-linecap="round" stroke-dasharray="1380 154" transform="rotate(-80 260 260)"/>'
            f'<polygon points="236,0 276,16 236,36" fill="{GOLD}" transform="translate(-6 -2)"/></svg>')
body = f"""    <div class="stage" id="s7-stage">
      {loop_svg}
      {pool(540, w=560, pid="s7-pool")}
      {fig("s7-h", 540, 0.9)}
      <div class="phone" id="s7-phone" style="left:508px;top:1022px"><div class="screen" id="s7-screen"></div></div>
      <div id="s7-card"><div id="s7-box"><div id="s7-check"></div></div><div id="s7-text">UMA TAREFA</div></div>
    </div>"""
js = f"""      enter("#s7-stage");
      tl.set("#s7-h", {{ scale: 0.9 }}, 0); pose("s7-h", "phone", 0, 0);
      tl.to("#s7-screen", {{ opacity: 0, duration: 0.15, ease: "power2.in" }}, {L(sid, wt(69)) + 0.1});
      tl.to("#s7-phone", {{ y: 280, rotation: 28, opacity: 0, duration: 0.45, ease: "power2.in" }}, {L(sid, wt(71))});
      pose("s7-h", "stand", {L(sid, wt(71))}, 0.3);
      pop("#s7-card", {L(sid, wt(72))});
      tl.fromTo("#s7-check", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {L(sid, wt(74))});
      tl.fromTo("#s7-loop", {{ opacity: 0, rotation: -120, scale: 0.8 }}, {{ opacity: 1, rotation: 0, scale: 1, duration: 0.9, ease: "power3.out" }}, {L(sid, wt(75))});
      tl.fromTo("#s7-pool", {{ opacity: 0.35 }}, {{ opacity: 1, duration: 0.6 }}, {L(sid, wt(75))});
      pose("s7-h", "victory", {L(sid, wt(75)) - 0.05}, 0.4, "back.out(1.3)");"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-click", "click", wt(69) + 0.1, 0.073, 0.6, 0.37)
V.add_sfx("sfx-pop-card", "pop", wt(72), 0.12, 0.5, 0.6)
V.add_sfx("sfx-check", "pop", wt(74), 0.12, 0.5, 0.6)
V.add_sfx("sfx-brilho", "sparkle", wt(75), 0.027, 0.35, 1.8)

print(V.write(CAPTIONS, music_dur=33.0, narr_dur=30.8))
